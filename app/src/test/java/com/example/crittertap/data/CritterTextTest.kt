package com.example.crittertap.data

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotEquals
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * The translations are the easiest thing to get quietly out of step with the
 * catalog, so they are checked rather than trusted.
 */
class CritterTextTest {

    @Test
    fun `no wording is left blank`() {
        Language.entries.forEach { language ->
            allItems.forEach { item ->
                val id = item.id
                val text = item.text(language)
                assertTrue("$id/$language label", text.label.isNotBlank())
                assertTrue("$id/$language description", text.description.isNotBlank())
            }
            category("animals").items.forEach {
                val noise = it.text(language).noise
                assertTrue("${it.id}/$language noise", noise.isNotBlank())
            }
        }
    }

    @Test
    fun `spanish is actually translated, not a copy of english`() {
        val identical = allItems.filter { item ->
            item.text(Language.SPANISH).description ==
                item.text(Language.ENGLISH).description
        }
        assertEquals(emptyList<Critter>(), identical)
    }

    @Test
    fun `norwegian is actually translated, not a copy of english`() {
        val identical = allItems.filter { item ->
            item.text(Language.NORWEGIAN).description ==
                item.text(Language.ENGLISH).description
        }
        assertEquals(emptyList<Critter>(), identical)
    }

    @Test
    fun `labels are unique within a category`() {
        Language.entries.forEach { language ->
            catalog.forEach { category ->
                val labels = category.items.map { it.text(language).label }
                assertEquals("duplicate labels in ${language.tag} $category", labels.size, labels.toSet().size)
            }
        }
    }

    @Test
    fun `the description leads with the animal and the noise is separate`() {
        Language.entries.forEach { language ->
            allItems.forEach { item ->
                val id = item.id
                val text = item.text(language)
                assertNotEquals("$id/$language", text.description, text.noise)
                assertTrue(
                    "$id/$language description should be a sentence",
                    text.description.trimEnd().endsWith("."),
                )
            }
        }
    }

    @Test
    fun `ui strings exist for every language`() {
        Language.entries.forEach { language ->
            val strings = UiText.of(language)
            listOf(
                strings.settings, strings.volume, strings.language, strings.muted,
                strings.noVoice, strings.noAudio, strings.voiceMissing,
                *catalog.map { it.names.getValue(language) }.toTypedArray(),
            ).forEach { assertTrue("blank string for ${language.tag}", it.isNotBlank()) }
        }
    }
}
