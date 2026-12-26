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
        assertTrue(assets.all { it.startsWith("animations/") && it.endsWith(".json") })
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
        assertEquals(120, CritterCatalog.of(Category.Animals).size)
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
    fun `every item has its animation file and new ones stay under 300 kB`() {
        CritterCatalog.all.forEach { item ->
            val file = File("src/main/assets/${item.assetPath}")
            assertTrue("missing $file", file.isFile)
            if ('/' in item.id) assertTrue("$file is ${file.length()} bytes", file.length() <= 300_000)
        }
    }

    @Test
    fun `new animations name each shape's type first, or the watch draws nothing`() {
        CritterCatalog.all.filter { '/' in it.id }.forEach { item ->
            // Shape types are strings; layer types are numbers and may sit anywhere.
            val late = Regex(""",\s*"ty"\s*:\s*"""").findAll(File("src/main/assets/${item.assetPath}").readText())
            assertEquals("shapes in ${item.id} with a late type", 0, late.count())
        }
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
