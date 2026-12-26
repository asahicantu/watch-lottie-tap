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
        settings.updateItemCount(Category.Animals, 30)
        assertEquals(30, prefs.values["catalog_size"])
        assertEquals(30, settings.itemCounts[Category.Animals])
    }

    // These categories hold fewer than the minimum, so they always play everything
    // and a number is never kept: which key is removed shows which key is used.
    @Test
    fun `each new category has its own key`() {
        val prefs = FakePreferences(mapOf("catalog_size" to 40))
        val settings = SettingsRepository(prefs)
        (Category.entries - Category.Animals).forEach { category ->
            prefs.values["catalog_size_${category.name.lowercase()}"] = 1
            settings.updateItemCount(category, 10)
            assertEquals("$category", mapOf<String, Any>("catalog_size" to 40), prefs.values)
        }
    }

    @Test
    fun `choosing everything saves no number, so items added later play too`() {
        val prefs = FakePreferences(mapOf("catalog_size" to 40))
        val settings = SettingsRepository(prefs)
        settings.updateItemCount(Category.Animals, 120)
        assertEquals(120, settings.itemCounts[Category.Animals])
        assertTrue(prefs.values.isEmpty())
    }

    @Test
    fun `everything saved as a number by an older version is forgotten too`() {
        val prefs = FakePreferences(mapOf("catalog_size" to 120))
        assertEquals(120, SettingsRepository(prefs).itemCounts[Category.Animals])
        assertTrue(prefs.values.isEmpty())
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
