package com.example.crittertap.settings

import android.content.Context
import android.content.SharedPreferences
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import com.example.crittertap.data.Category
import com.example.crittertap.data.Language

enum class ShufflingMode { Sequential, Random }

/**
 * Repository managing user settings for the CritterTap application.
 *
 * The two things the user can configure, kept in shared preferences so they
 * survive the watch killing the app.
 *
 * Backed by Compose state, so a screen reading [language] or [volume]
 * recomposes as soon as the settings screen changes it.
 */
class SettingsRepository(
    private val prefs: SharedPreferences,
    categories: List<Category>,
) {

    constructor(context: Context, categories: List<Category>) : this(
        context.applicationContext.getSharedPreferences(FILE, Context.MODE_PRIVATE), categories
    )

    // Above the properties, because itemCounts reads what this writes.
    init {
        carryOverOldCount()
    }

    var language by mutableStateOf(Language.fromTag(prefs.getString(KEY_LANGUAGE, null)))
        private set

    /** 0f is muted, 1f is the engine's own full volume. */
    var volume by mutableFloatStateOf(prefs.getFloat(KEY_VOLUME, DEFAULT_VOLUME))
        private set

    /** How many items each category plays, in menu order. */
    var itemCounts by mutableStateOf(categories.associateWith(::readItemCount))
        private set

    var shufflingMode by mutableStateOf(
        ShufflingMode.valueOf(prefs.getString(KEY_SHUFFLING_MODE, ShufflingMode.Random.name)!!)
    )
        private set

    var speakLabelOnly by mutableStateOf(prefs.getBoolean(KEY_SPEAK_LABEL_ONLY, false))
        private set

    fun updateLanguage(value: Language) {
        language = value
        prefs.edit().putString(KEY_LANGUAGE, value.tag).apply()
    }

    fun updateVolume(value: Float) {
        val clamped = value.coerceIn(0f, 1f)
        volume = clamped
        prefs.edit().putFloat(KEY_VOLUME, clamped).apply()
    }

    fun updateItemCount(category: Category, value: Int) {
        val available = category.items.size
        val clamped = clampCount(value, available)
        itemCounts = itemCounts + (category to clamped)
        // Everything is saved as no number, so items added later play too.
        if (clamped == available) prefs.edit().remove(keyFor(category)).apply()
        else prefs.edit().putInt(keyFor(category), clamped).apply()
    }

    fun updateShufflingMode(value: ShufflingMode) {
        shufflingMode = value
        prefs.edit().putString(KEY_SHUFFLING_MODE, value.name).apply()
    }

    fun updateSpeakLabelOnly(value: Boolean) {
        speakLabelOnly = value
        prefs.edit().putBoolean(KEY_SPEAK_LABEL_ONLY, value).apply()
    }

    fun nudgeVolume(delta: Float) = updateVolume(volume + delta)

    private fun readItemCount(category: Category): Int {
        val available = category.items.size
        return clampCount(prefs.getInt(keyFor(category), available), available)
    }

    /** Moves the number saved before categories to Animals, once. */
    private fun carryOverOldCount() {
        val old = prefs.getInt(KEY_CATALOG_SIZE, -1)
        if (old == -1) return
        val edit = prefs.edit().remove(KEY_CATALOG_SIZE)
        // Everything was saved as a number then; now it is no number, so animals added since play too.
        if (old < OLD_CATALOG_SIZE) edit.putInt("${KEY_CATALOG_SIZE}_animals", old)
        edit.apply()
    }

    private fun keyFor(category: Category) = "${KEY_CATALOG_SIZE}_${category.id}"

    companion object {
        const val VOLUME_STEP = 0.1f
        const val MIN_CATALOG_SIZE = 10

        /** At least [MIN_CATALOG_SIZE], or everything when a category has fewer. */
        fun clampCount(value: Int, available: Int): Int =
            value.coerceIn(minOf(MIN_CATALOG_SIZE, available), available)

        private const val FILE = "critter_settings"
        private const val KEY_LANGUAGE = "language"
        private const val KEY_VOLUME = "volume"
        private const val KEY_CATALOG_SIZE = "catalog_size"

        /** How many animals there were when [KEY_CATALOG_SIZE] was last written without a category. */
        private const val OLD_CATALOG_SIZE = 120
        private const val KEY_SHUFFLING_MODE = "shuffling_mode"
        private const val KEY_SPEAK_LABEL_ONLY = "speak_label_only"
        private const val DEFAULT_VOLUME = 0.9f
    }
}
