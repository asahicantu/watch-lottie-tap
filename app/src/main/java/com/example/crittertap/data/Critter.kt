package com.example.crittertap.data

import androidx.compose.ui.graphics.Color

/**
 * One tappable item of `assets/catalog.json`.
 *
 * @param id         `<category>/<id>`, because two categories may share a word (`comb`)
 * @param assetPath  the animation, inside `src/main/assets`
 * @param accent     colour used for the name on screen
 * @param sound      optional recording, inside `src/main/assets`; when set it is
 *                   played in place of speaking the noise
 * @param smooth     may be drawn between whole frames; other art comes apart there
 */
data class Critter(
    val id: String,
    val assetPath: String,
    val accent: Color,
    val texts: Map<Language, CritterText>,
    val sound: String? = null,
    val smooth: Boolean = false,
)

/**
 * What the watch shows and says for one critter.
 *
 * A single tap speaks [description] and then [noise] — first the words that
 * describe the animal, then the sound the animal makes.
 * An empty [noise] means nothing follows the words.
 */
data class CritterText(
    val label: String,
    val description: String,
    val noise: String,
)
