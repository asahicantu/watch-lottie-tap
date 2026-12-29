package com.example.crittertap.data

import androidx.compose.ui.graphics.Color
import java.text.Collator

/**
 * One button of the menu and the items it plays, from `assets/catalog.json`.
 *
 * Not a data class: there is one of each, and it is a map key, so comparing or
 * hashing it must not walk through all of its [items].
 *
 * @param icon        the menu picture, inside `src/main/assets`
 * @param sortByName  play the items A to Z instead of in catalog order
 */
class Category(
    val id: String,
    val color: Color,
    val icon: String,
    val names: Map<Language, String>,
    val sortByName: Boolean,
    val items: List<Critter>,
) {
    /** The first [count] items, in the order they play in [language]. */
    fun deck(count: Int, language: Language): List<Critter> {
        val kept = items.take(count)
        if (!sortByName) return kept
        val collator = Collator.getInstance(language.locale).apply { strength = Collator.PRIMARY }
        return kept.sortedWith(compareBy(collator) { it.texts.getValue(language).label })
    }

    override fun toString() = id
}
