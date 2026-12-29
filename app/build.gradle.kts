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

    // Android allows no subfolders in res/raw, so the sounds are a resource folder of their own.
    sourceSets.getByName("main").res.directories.add("src/main/sounds/animals")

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
tasks.named("preBuild") { dependsOn(fixLottieOrder) }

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

    androidTestImplementation(libs.androidx.junit)
    androidTestImplementation(platform(libs.androidx.compose.bom))
    androidTestImplementation(libs.androidx.compose.ui.test.junit4)
    debugImplementation(libs.androidx.compose.ui.test.manifest)
}
