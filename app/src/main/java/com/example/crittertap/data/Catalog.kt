package com.example.crittertap.data

import android.content.Context
import androidx.compose.ui.graphics.Color
import org.json.JSONArray
import org.json.JSONObject

/** Everything the app shows and says, in menu order. The file is described in the README. */
fun loadCatalog(context: Context): List<Category> =
    parseCatalog(context.assets.open("catalog.json").bufferedReader().use { it.readText() })

/** Throws on a mistake; the build's `checkCatalog` finds those first and names the item. */
fun parseCatalog(json: String): List<Category> =
    JSONObject(json).getJSONArray("categories").objects().map { category ->
        val id = category.getString("id")
        // Animals only turn and slide. Other art jumps on whole frames, and comes apart in between.
        val smooth = category.optBoolean("smoothMotion")
        Category(
            id = id,
            color = category.color(),
            icon = category.getString("icon"),
            names = category.getJSONObject("names").let { names ->
                Language.entries.associateWith { names.getString(it.key) }
            },
            sortByName = category.optBoolean("sortByName"),
            items = category.getJSONArray("items").objects().map { item ->
                val texts = item.getJSONObject("texts")
                Critter(
                    id = "$id/${item.getString("id")}",
                    assetPath = item.getString("animation"),
                    accent = item.color(),
                    texts = Language.entries.associateWith {
                        val text = texts.getJSONObject(it.key)
                        CritterText(text.getString("name"), text.getString("description"), text.getString("noise"))
                    },
                    sound = if (item.has("sound")) item.getString("sound") else null,
                    smooth = smooth,
                )
            },
        )
    }

/** The language's section in the catalog, such as `english`. */
private val Language.key get() = name.lowercase()

private fun JSONArray.objects(): List<JSONObject> = List(length()) { getJSONObject(it) }

/** `#RRGGBB` */
private fun JSONObject.color() = Color(getString("color").removePrefix("#").toLong(16) or 0xFF000000)
