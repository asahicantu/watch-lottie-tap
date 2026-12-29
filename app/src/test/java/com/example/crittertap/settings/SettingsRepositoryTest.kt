package com.example.crittertap.settings

import com.example.crittertap.data.catalog
import com.example.crittertap.data.category
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class SettingsRepositoryTest {

    private val animals = category("animals")
    private val allAnimals = animals.items.size

    @Test
    fun `the number saved before categories carries over to animals, once`() {
        val prefs = FakePreferences(mapOf("catalog_size" to 40))
        repeat(2) {
            assertEquals(40, SettingsRepository(prefs, catalog).itemCounts[animals])
            assertEquals(mapOf<String, Any>("catalog_size_animals" to 40), prefs.values)
        }
    }

    @Test
    fun `all 120 animals of an older version become everything there is now`() {
        val prefs = FakePreferences(mapOf("catalog_size" to 120))
        repeat(2) {
            assertEquals(allAnimals, SettingsRepository(prefs, catalog).itemCounts[animals])
            assertTrue(prefs.values.isEmpty())
        }
    }

    @Test
    fun `a new choice of 120 animals survives a restart`() {
        val prefs = FakePreferences(mapOf("catalog_size" to 120))
        SettingsRepository(prefs, catalog).updateItemCount(animals, 120)
        assertEquals(120, SettingsRepository(prefs, catalog).itemCounts[animals])
        assertEquals(mapOf<String, Any>("catalog_size_animals" to 120), prefs.values)
    }

    @Test
    fun `every category starts at everything and saves nothing by itself`() {
        val prefs = FakePreferences()
        val settings = SettingsRepository(prefs, catalog)
        catalog.forEach {
            assertEquals("$it", it.items.size, settings.itemCounts[it])
        }
        assertTrue(prefs.values.isEmpty())
    }

    @Test
    fun `changing one category leaves the others alone`() {
        val prefs = FakePreferences(mapOf("catalog_size_animals" to 40))
        val settings = SettingsRepository(prefs, catalog)
        settings.updateItemCount(category("feelings"), 10)
        assertEquals(40, prefs.values["catalog_size_animals"])
        settings.updateItemCount(animals, 30)
        assertEquals(30, prefs.values["catalog_size_animals"])
        assertEquals(30, settings.itemCounts[animals])
    }

    @Test
    fun `each category has its own key`() {
        catalog.forEach { category ->
            val key = "catalog_size_${category.id}"
            val prefs = FakePreferences(mapOf(key to 1))
            SettingsRepository(prefs, catalog).updateItemCount(category, 10)
            // With 10 items or fewer that is everything, which is saved as no number.
            val expected = if (category.items.size > 10) mapOf<String, Any>(key to 10) else emptyMap()
            assertEquals("$category", expected, prefs.values)
        }
    }

    @Test
    fun `choosing everything saves no number, so items added later play too`() {
        val prefs = FakePreferences(mapOf("catalog_size_animals" to 40))
        val settings = SettingsRepository(prefs, catalog)
        settings.updateItemCount(animals, allAnimals)
        assertEquals(allAnimals, settings.itemCounts[animals])
        assertTrue(prefs.values.isEmpty())
    }

    @Test
    fun `a saved number above what exists is brought down`() {
        val settings = SettingsRepository(FakePreferences(mapOf("catalog_size_animals" to 999)), catalog)
        assertEquals(allAnimals, settings.itemCounts[animals])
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
