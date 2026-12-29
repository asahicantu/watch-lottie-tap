import groovy.json.JsonGenerator
import groovy.json.JsonSlurper
import java.util.Properties

plugins {
    alias(libs.plugins.android.application)
    alias(libs.plugins.kotlin.compose)
}

android {
    // Private, not in Git: storeFile, storePassword, keyAlias, keyPassword. Builds work without it.
    val keystoreFile = rootProject.file("keystore.properties")
    if (keystoreFile.exists()) {
        val keystore = Properties().apply { keystoreFile.inputStream().use { load(it) } }
        signingConfigs {
            create("release") {
                storeFile = file(keystore.getProperty("storeFile"))
                storePassword = keystore.getProperty("storePassword")
                keyAlias = keystore.getProperty("keyAlias")
                keyPassword = keystore.getProperty("keyPassword")
            }
        }
    }
    namespace = "com.example.crittertap"
    compileSdk = 36

    defaultConfig {
        applicationId = "com.asahicantu.crittertap"
        // Wear OS 3 (Galaxy Watch 4) and newer.
        minSdk = 30
        targetSdk = 36
        versionCode = 202609101
        versionName = "2.0"

        testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
    }

    buildTypes {
        release {
            isMinifyEnabled = true
            isShrinkResources = true
            proguardFiles(
                getDefaultProguardFile("proguard-android-optimize.txt"),
                "proguard-rules.pro"
            )
            signingConfig = signingConfigs.getByName("debug")
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    // Recordings can only be opened when stored as they are. Android does so for .ogg and .mp3.
    androidResources { noCompress += listOf("oga", "flac") }

    buildFeatures {
        compose = true
    }

    packaging {
        resources {
            excludes += "/META-INF/{AL2.0,LGPL2.1}"
        }
    }
}

// The watch's Lottie player skips every key before a shape's "ty", and AniCraft writes "ty" last.
// It also drops a last keyframe that is not a hold: after a hold, that one's value would never show.
val fixLottieOrder = tasks.register("fixLottieOrder") {
    description =
        "Puts each shape's \"ty\" key first and keeps the last keyframe after a hold, in AniCraft exports."
    val animations = fileTree("src/main/assets/animations") { include("**/*.json") }
    doLast {
        fun keepLast(list: List<*>): List<*> {
            val hold = list.getOrNull(list.size - 2) as? Map<*, *>
            val last = list.lastOrNull() as? Map<*, *>
            if (hold?.get("h") != 1 || last == null || "t" !in last) return list
            return list.dropLast(1) + (last + ("h" to 1))
        }

        fun fix(node: Any?): Any? = when (node) {
            is Map<*, *> -> {
                val type = node["ty"]
                // The player does read a "d" before the type; the generated animals have it there.
                val late = type is String && node.keys.takeWhile { it != "ty" }.any { it != "d" }
                val first = if (late) mapOf("ty" to type) else emptyMap()
                (first + node).mapValues { fix(it.value) }
            }
            is List<*> -> keepLast(node).map { fix(it) }
            else -> node
        }

        val json = JsonGenerator.Options().disableUnicodeEscaping().build()
        animations.forEach { file ->
            val before = file.readText()
            val parsed = try {
                JsonSlurper().parseText(before)
            } catch (e: Exception) {
                throw GradleException("Cannot read $file as JSON: ${e.message}", e)
            }
            // Compared as data, so a file with nothing to repair is not even reformatted.
            val after = json.toJson(fix(parsed))
            if (after != json.toJson(parsed)) file.writeText(after)
        }
    }
}

// The catalog is written by hand: say what is wrong with it here, not by a crash on the watch.
val checkCatalog = tasks.register("checkCatalog") {
    description = "Checks assets/catalog.json and lists every mistake in it."
    val assets = file("src/main/assets")
    doLast {
        // The names in data/Language.kt, in small letters.
        val languages = setOf("english", "spanish", "norwegian")
        val mistakes = mutableListOf<String>()

        fun Map<*, *>.keysAre(where: String, needed: Set<String>, allowed: Set<String> = emptySet()) {
            (needed - keys).forEach { mistakes += "$where: \"$it\" is missing" }
            (keys - needed - allowed).forEach { mistakes += "$where: \"$it\" is not a known field" }
        }
        fun Map<*, *>.text(where: String, key: String, mayBeEmpty: Boolean = false) {
            val value = this[key] ?: return
            if (value !is String) mistakes += "$where: \"$key\" must be text in quotes"
            else if (value.isBlank() && !mayBeEmpty) mistakes += "$where: \"$key\" is empty"
        }
        fun Map<*, *>.file(where: String, key: String) {
            val path = this[key] ?: return
            // Compared with the folder's own list: Windows ignores capitals, the watch does not.
            val file = File(assets, "$path")
            if (file.parentFile.list()?.contains(file.name) != true) mistakes += "$where: there is no file $path"
        }
        fun Map<*, *>.common(where: String) {
            text(where, "id")
            val id = this["id"]
            if (id is String && !Regex("[a-z0-9_]+").matches(id)) mistakes += "$where: an id has only a-z, 0-9 and _"
            val color = this["color"] ?: return
            if (!Regex("#[0-9A-Fa-f]{6}").matches("$color")) mistakes += "$where: \"color\" must look like #F0A04B"
        }
        fun Map<*, *>.part(where: String, key: String) = when (val part = this[key]) {
            null -> emptyMap<Any, Any>()
            is Map<*, *> -> part.also { it.keysAre("$where, $key", languages) }
            else -> emptyMap<Any, Any>().also { mistakes += "$where: \"$key\" must be a { } block" }
        }
        /** The blocks in the list [key], each with its name for messages; names must be unique. */
        fun Map<*, *>.blocks(where: String, key: String): List<Pair<String, Map<*, *>>> {
            val list = this[key] as? List<*>
            if (list.isNullOrEmpty()) mistakes += "$where: \"$key\" must be a list with something in it"
            val blocks = list.orEmpty().mapIndexedNotNull { i, block ->
                if (block !is Map<*, *>) mistakes += "$where: number ${i + 1} in \"$key\" is not a { } block"
                (block as? Map<*, *>)?.let { "$where / ${it["id"] ?: "number ${i + 1}"}" to it }
            }
            blocks.groupBy { it.first }.filter { it.value.size > 1 }.keys.forEach { mistakes += "$it: this id is used twice" }
            return blocks
        }

        val text = File(assets, "catalog.json").readText()
        // This parser forgives a comma after the last entry; the one on the watch crashes on it.
        val bare = Regex("\"(?:[^\"\\\\]|\\\\.)*\"").replace(text, "\"\"")
        Regex(",\\s*[}\\]]").findAll(bare).forEach {
            val line = bare.substring(0, it.range.first).count { c -> c == '\n' } + 1
            mistakes += "line $line: remove the comma at the end, nothing follows it"
        }
        val root = try {
            JsonSlurper().parseText(text) as? Map<*, *>
        } catch (e: Exception) {
            throw GradleException("catalog.json is not valid JSON: ${e.message}", e)
        } ?: throw GradleException("catalog.json must start with {")

        root.keysAre("catalog.json", setOf("categories"))
        root.blocks("catalog.json", "categories").forEach { (inCategory, category) ->
            category.keysAre(inCategory, setOf("id", "color", "icon", "names", "items"), setOf("smoothMotion", "sortByName"))
            category.common(inCategory)
            category.file(inCategory, "icon")
            listOf("smoothMotion", "sortByName").forEach {
                if (it in category && category[it] !is Boolean) mistakes += "$inCategory: \"$it\" must be true or false"
            }
            category.part(inCategory, "names").let { names -> languages.forEach { names.text("$inCategory, names", it) } }
            category.blocks(inCategory, "items").forEach { (inItem, item) ->
                item.keysAre(inItem, setOf("id", "animation", "color", "texts"), setOf("sound"))
                item.common(inItem)
                item.file(inItem, "animation")
                item.file(inItem, "sound")
                item.part(inItem, "texts").forEach { (language, words) ->
                    val where = "$inItem, $language"
                    if (words !is Map<*, *>) mistakes += "$where: must be a { } block"
                    else {
                        words.keysAre(where, setOf("name", "description", "noise"))
                        words.text(where, "name")
                        words.text(where, "description")
                        words.text(where, "noise", mayBeEmpty = true)
                    }
                }
            }
        }
        if (mistakes.isNotEmpty()) throw GradleException(
            mistakes.joinToString("\n  ", "catalog.json has ${mistakes.size} mistake(s):\n  ")
        )
    }
}
tasks.named("preBuild") { dependsOn(fixLottieOrder, checkCatalog) }

// The tests read the animation files directly, so a new export alone must run them again.
tasks.withType<Test>().configureEach {
    inputs.dir("src/main/assets").withPathSensitivity(PathSensitivity.RELATIVE)
}

dependencies {
    implementation(libs.androidx.core.ktx)
    implementation(libs.androidx.activity.compose)
    implementation(libs.androidx.lifecycle.runtime.compose)
    implementation(libs.androidx.lifecycle.viewmodel.compose)

    implementation(platform(libs.androidx.compose.bom))
    implementation(libs.androidx.compose.ui)
    implementation(libs.androidx.compose.ui.graphics)
    implementation(libs.androidx.compose.ui.tooling.preview)
    debugImplementation(libs.androidx.compose.ui.tooling)

    implementation(libs.androidx.wear.compose.material3)
    implementation(libs.androidx.wear.compose.foundation)
    implementation(libs.androidx.wear.compose.navigation)
    implementation(libs.androidx.wear.tooling.preview)

    implementation(libs.lottie.compose)

    testImplementation(libs.junit)
    // The same classes are part of Android, but only as empty shells in unit tests.
    testImplementation(libs.json)

    androidTestImplementation(libs.androidx.junit)
    androidTestImplementation(platform(libs.androidx.compose.bom))
    androidTestImplementation(libs.androidx.compose.ui.test.junit4)
    debugImplementation(libs.androidx.compose.ui.test.manifest)
}
