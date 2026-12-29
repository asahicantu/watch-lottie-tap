package com.example.crittertap.data

import androidx.compose.ui.graphics.Color
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.File
import kotlin.random.Random

class CatalogTest {

    @Test
    fun `ids and animations are unique`() {
        assertEquals(allItems.size, allItems.map { it.id }.toSet().size)
        assertEquals(allItems.size, allItems.map { it.assetPath }.toSet().size)
    }

    @Test
    fun `the catalog hands out a working deck`() {
        val items = category("animals").deck(Int.MAX_VALUE, Language.ENGLISH)
        val shuffler = CritterShuffler(items.size, Random(4))
        val round = items.indices.map { items[shuffler.next()] }
        assertEquals(items.toSet(), round.toSet())
    }

    @Test
    fun `every animation is in the folder of its category, under 300 kB`() {
        catalog.forEach { category ->
            category.items.forEach { item ->
                assertTrue(item.assetPath, item.assetPath.startsWith("animations/${category.id}/"))
                val file = File("src/main/assets/${item.assetPath}")
                assertTrue("missing $file", file.isFile)
                assertTrue("$file is ${file.length()} bytes", file.length() <= 300_000)
            }
        }
    }

    @Test
    fun `an entry is read as written`() {
        val cat = item("animals/cat")
        assertEquals("animations/animals/cat.json", cat.assetPath)
        assertEquals("sounds/animals/cat.ogg", cat.sound)
        assertEquals(Color(0xFFF0A04B), cat.accent)
        assertEquals("¡Miau! ¡Miau!", cat.text(Language.SPANISH).noise)
        assertEquals(null, item("animals/bee").sound)
        assertEquals("Følelser", category("feelings").names[Language.NORWEGIAN])
    }

    @Test
    fun `only animals are drawn between whole frames`() {
        assertEquals(category("animals").items, allItems.filter { it.smooth })
    }

    private val sample = listOf("zebra", "squirrel", "eagle", "ant", "spider").map { item("animals/$it") }

    /** The [sample] as a category of its own. */
    private fun sampleIds(sortByName: Boolean, count: Int, language: Language) =
        Category("sample", Color.Red, "", emptyMap(), sortByName, sample)
            .deck(count, language).map { it.id.substringAfter('/') }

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

    /** Objects as maps, lists as lists, everything else as text. */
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
        assertEquals(listOf("things"), catalog.filter { it.sortByName }.map { it.id })
        // Águila, Araña, Ardilla, Cebra, Hormiga
        assertEquals(listOf("eagle", "spider", "squirrel", "zebra", "ant"), sampleIds(true, 5, Language.SPANISH))
        assertEquals(listOf("ant", "eagle", "spider", "squirrel", "zebra"), sampleIds(true, 5, Language.ENGLISH))
    }

    @Test
    fun `a smaller number keeps the first items, then sorts`() {
        assertEquals(listOf("eagle", "squirrel", "zebra"), sampleIds(true, 3, Language.SPANISH))
        assertEquals("other categories keep catalog order",
            listOf("zebra", "squirrel", "eagle"), sampleIds(false, 3, Language.SPANISH))
    }
}
