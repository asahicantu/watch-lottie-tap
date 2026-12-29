package com.example.crittertap.data

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotEquals
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.File
import kotlin.random.Random

class CritterCatalogTest {

    @Test
    fun `every critter points at a distinct animation asset`() {
        val assets = CritterCatalog.all.map { it.assetPath }
        assertEquals(assets.size, assets.toSet().size)
        Category.entries.forEach { category ->
            val folder = "animations/${category.name.lowercase()}/"
            assertTrue(CritterCatalog.of(category).all {
                it.assetPath.startsWith(folder) && it.assetPath.endsWith(".json")
            })
        }
    }

    @Test
    fun `ids are unique`() {
        val ids = CritterCatalog.all.map { it.id }
        assertEquals(ids.size, ids.toSet().size)
    }

    @Test
    fun `the catalog hands out a working deck`() {
        val items = CritterCatalog.deck(
            Category.Animals, CritterCatalog.of(Category.Animals).size, Language.ENGLISH,
        )
        val shuffler = CritterShuffler(items.size, Random(4))
        val round = items.indices.map { items[shuffler.next()] }
        assertEquals(items.toSet(), round.toSet())
    }

    private val sample = listOf("zebra", "squirrel", "eagle", "ant", "spider").map { CritterCatalog[it] }

    @Test
    fun `every item belongs to exactly one category`() {
        assertEquals(CritterCatalog.all, Category.entries.flatMap { CritterCatalog.of(it) })
        assertTrue("the first 120 animals stay", CritterCatalog.of(Category.Animals).size >= 120)
    }

    @Test
    fun `ids outside animals carry their category`() {
        (Category.entries - Category.Animals).forEach { category ->
            val prefix = "${category.name.lowercase()}/"
            assertTrue(CritterCatalog.of(category).all { it.id.startsWith(prefix) })
        }
    }

    @Test
    fun `only categories with items are available`() {
        assertTrue(Category.Animals in CritterCatalog.available)
        Category.entries.forEach {
            assertEquals("$it", CritterCatalog.of(it).isNotEmpty(), it in CritterCatalog.available)
        }
    }

    @Test
    fun `every item has its animation file, under 300 kB`() {
        CritterCatalog.all.forEach { item ->
            val file = File("src/main/assets/${item.assetPath}")
            assertTrue("missing $file", file.isFile)
            assertTrue("$file is ${file.length()} bytes", file.length() <= 300_000)
        }
    }

    /** All animations on disk, so the menu's pictures too; manifest.json only lists names. */
    private val files = File("src/main/assets/animations").walk()
        .filter { it.extension == "json" && it.name != "manifest.json" }.toList()

    @Test
    fun `animations name each shape's type first, or the watch draws nothing`() {
        files.forEach { file ->
            // Shape types are strings; layer types are numbers and may sit anywhere. Only "d" may come before.
            val late = Regex("""(?<!\{"d":\d),\s*"ty"\s*:\s*"""").findAll(file.readText())
            assertEquals("shapes in $file with a late type", 0, late.count())
        }
    }

    @Test
    fun `a last keyframe after a hold is a hold too, or the watch never shows it`() {
        val dropped = files.flatMap { file ->
            val animation = readJson(file.readText()) as Map<*, *>
            listOf("layers", "assets").flatMap { animation[it] as List<*> }.flatMap { part ->
                val name = (part as Map<*, *>).let { it["nm"] ?: it["id"] }
                droppedKeyframes(part).map { "$file, layer or asset $name, property $it" }
            }
        }
        assertEquals("last keyframes the watch drops:\n${dropped.joinToString("\n")}\n", 0, dropped.size)
    }

    /** Objects as maps, lists as lists, everything else as text: the unit tests have no JSON library. */
    private fun readJson(text: String): Any {
        val tokens = Regex("""[\[\]{}]|"(?:[^"\\]|\\.)*"|[^\s\[\]{}:,"]+""").findAll(text).map { it.value }.iterator()
        fun read(token: String): Any = when (token) {
            "{" -> generateSequence { tokens.next().takeIf { it != "}" } }
                .associate { it.trim('"') to read(tokens.next()) }
            "[" -> generateSequence { tokens.next().takeIf { it != "]" } }.map { read(it) }.toList()
            else -> token.trim('"')
        }
        return read(tokens.next())
    }

    /** The path and frame of each last keyframe that follows a hold without being one. */
    private fun droppedKeyframes(node: Any?, path: String = ""): List<String> = when (node) {
        is Map<*, *> -> node.flatMap { (key, value) -> droppedKeyframes(value, "$path/$key") }
        is List<*> -> {
            val hold = node.getOrNull(node.size - 2) as? Map<*, *>
            val last = node.lastOrNull() as? Map<*, *>
            val found = hold?.get("h") == "1" && last != null && "t" in last && last["h"] != "1"
            node.flatMapIndexed { i, value -> droppedKeyframes(value, "$path[$i]") } +
                if (found) listOf("$path at frame ${last["t"]}") else emptyList()
        }
        else -> emptyList()
    }

    @Test
    fun `things run A to Z by the name in the chosen language, ignoring accents`() {
        fun ids(language: Language) =
            CritterCatalog.deck(Category.Things, 5, language, sample).map { it.id }
        // Águila, Araña, Ardilla, Cebra, Hormiga
        assertEquals(listOf("eagle", "spider", "squirrel", "zebra", "ant"), ids(Language.SPANISH))
        assertEquals(listOf("ant", "eagle", "spider", "squirrel", "zebra"), ids(Language.ENGLISH))
    }

    @Test
    fun `a smaller number keeps the first items, then sorts things`() {
        fun ids(category: Category) =
            CritterCatalog.deck(category, 3, Language.SPANISH, sample).map { it.id }
        assertEquals(listOf("eagle", "squirrel", "zebra"), ids(Category.Things))
        assertEquals("other categories keep catalog order",
            listOf("zebra", "squirrel", "eagle"), ids(Category.Animals))
    }
}
