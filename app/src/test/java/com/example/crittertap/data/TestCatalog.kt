package com.example.crittertap.data

import java.io.File

/** The catalog the app ships with. */
val catalog = parseCatalog(File("src/main/assets/catalog.json").readText())
val allItems = catalog.flatMap { it.items }

fun category(id: String) = catalog.single { it.id == id }
fun item(id: String) = allItems.single { it.id == id }
fun Critter.text(language: Language) = texts.getValue(language)
