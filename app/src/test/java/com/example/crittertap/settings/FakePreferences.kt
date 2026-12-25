package com.example.crittertap.settings

import android.content.SharedPreferences

/** In-memory preferences; only what the repository uses is implemented. */
class FakePreferences(initial: Map<String, Any> = emptyMap()) :
    SharedPreferences, SharedPreferences.Editor {

    val values: MutableMap<String, Any> = initial.toMutableMap()

    override fun getString(key: String, defValue: String?) = values[key] as String? ?: defValue
    override fun getInt(key: String, defValue: Int) = values[key] as Int? ?: defValue
    override fun getFloat(key: String, defValue: Float) = values[key] as Float? ?: defValue
    override fun getBoolean(key: String, defValue: Boolean) = values[key] as Boolean? ?: defValue
    override fun edit(): SharedPreferences.Editor = this

    override fun putString(key: String, value: String?) = apply {
        if (value == null) values.remove(key) else values[key] = value
    }
    override fun putInt(key: String, value: Int) = apply { values[key] = value }
    override fun putFloat(key: String, value: Float) = apply { values[key] = value }
    override fun putBoolean(key: String, value: Boolean) = apply { values[key] = value }
    override fun apply() = Unit

    override fun getAll(): MutableMap<String, *> = unused()
    override fun getStringSet(key: String, defValues: MutableSet<String>?): MutableSet<String> = unused()
    override fun getLong(key: String, defValue: Long): Long = unused()
    override fun contains(key: String): Boolean = unused()
    override fun registerOnSharedPreferenceChangeListener(
        listener: SharedPreferences.OnSharedPreferenceChangeListener,
    ): Unit = unused()
    override fun unregisterOnSharedPreferenceChangeListener(
        listener: SharedPreferences.OnSharedPreferenceChangeListener,
    ): Unit = unused()
    override fun putStringSet(key: String, values: MutableSet<String>?): SharedPreferences.Editor = unused()
    override fun putLong(key: String, value: Long): SharedPreferences.Editor = unused()
    override fun remove(key: String): SharedPreferences.Editor = unused()
    override fun clear(): SharedPreferences.Editor = unused()
    override fun commit(): Boolean = unused()

    private fun unused(): Nothing = throw UnsupportedOperationException()
}
