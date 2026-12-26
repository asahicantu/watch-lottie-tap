package com.example.crittertap.settings

import com.example.crittertap.data.Category
import com.example.crittertap.data.CritterCatalog
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class SettingsRepositoryTest {

    @Test
    fun `the number saved before categories carries over to animals`() {
        val settings = SettingsRepository(FakePreferences(mapOf("catalog_size" to 40)))
        assertEquals(40, settings.itemCounts[Category.Animals])
    }

    @Test
    fun `every category starts at everything and saves nothing by itself`() {
        val prefs = FakePreferences()
        val settings = SettingsRepository(prefs)
        Category.entries.forEach {
            assertEquals("$it", CritterCatalog.of(it).size, settings.itemCounts[it])
        }
        assertTrue(prefs.values.isEmpty())
    }

    @Test
    fun `changing one category leaves the others alone`() {
        val prefs = FakePreferences(mapOf("catalog_size" to 40))
        val settings = SettingsRepository(prefs)
        settings.updateItemCount(Category.Feelings, 10)
        assertEquals(40, prefs.values["catalog_size"])
        assertTrue("catalog_size_feelings" in prefs.values)
        settings.updateItemCount(Category.Animals, 30)
        assertEquals(30, prefs.values["catalog_size"])
        assertEquals(30, settings.itemCounts[Category.Animals])
    }

    // These categories hold fewer than the minimum, so only one number is possible
    // and reading it back cannot show which key was used: check the stored name too.
    @Test
    fun `each new category is saved under its own name and read back`() {
        val prefs = FakePreferences()
        (Category.entries - Category.Animals).forEach { category ->
            SettingsRepository(prefs).updateItemCount(category, 10)
            val size = CritterCatalog.of(category).size
            assertEquals(size, prefs.values["catalog_size_${category.name.lowercase()}"])
            assertEquals("$category", size, SettingsRepository(prefs).itemCounts[category])
        }
        assertTrue("catalog_size" !in prefs.values)
    }

    @Test
    fun `a saved number above what exists is brought down`() {
        val settings = SettingsRepository(FakePreferences(mapOf("catalog_size" to 999)))
        assertEquals(120, settings.itemCounts[Category.Animals])
    }

    @Test
    fun `the minimum is 10, or the category size when it has fewer`() {
        assertEquals(10, SettingsRepository.clampCount(5, available = 120))
        assertEquals(20, SettingsRepository.clampCount(20, available = 36))
        assertEquals(36, SettingsRepository.clampCount(46, available = 36))
        assertEquals(6, SettingsRepository.clampCount(-4, available = 6))
        assertEquals(6, SettingsRepository.clampCount(16, available = 6))
        assertEquals(0, SettingsRepository.clampCount(10, available = 0))
    }
}
