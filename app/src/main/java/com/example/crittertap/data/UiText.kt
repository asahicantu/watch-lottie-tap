package com.example.crittertap.data

/**
 * Every piece of on-screen wording, per language.
 *
 * These live in Kotlin rather than `strings.xml` because the language is chosen
 * inside the app rather than by the watch's system locale — the critter names
 * and descriptions have to switch with it, and keeping all of the text in one
 * place means a new language is one object, not a new resource folder plus a
 * parallel catalog.
 */
data class UiStrings(
    val settings: String,
    val volume: String,
    val language: String,
    val muted: String,
    val noVoice: String,
    val noAudio: String,
    val voiceMissing: String,
    val catalogSize: String,
    val order: String,
    val random: String,
    val sequential: String,
    val voiceDetail: String,
    val labelOnly: String,
    val fullDescription: String,
    val animals: String,
    val feelings: String,
    val things: String,
    val actions: String,
)

fun UiStrings.nameOf(category: Category): String = when (category) {
    Category.Animals -> animals
    Category.Feelings -> feelings
    Category.Things -> things
    Category.Actions -> actions
}

object UiText {

    private val english = UiStrings(
        settings = "Settings",
        volume = "Volume",
        language = "Language",
        muted = "Muted",
        noVoice = "no voice engine",
        noAudio = "no speaker/headset",
        voiceMissing = "This watch has no English voice installed.",
        catalogSize = "Catalog Size",
        order = "Order",
        random = "Random",
        sequential = "Sequential",
        voiceDetail = "Voice Detail",
        labelOnly = "Label",
        fullDescription = "Full",
        animals = "Animals",
        feelings = "Feelings",
        things = "Things",
        actions = "Actions",
    )

    private val spanish = UiStrings(
        settings = "Ajustes",
        volume = "Volumen",
        language = "Idioma",
        muted = "Silenciado",
        noVoice = "sin motor de voz",
        noAudio = "sin altavoz/auriculares",
        voiceMissing = "Este reloj no tiene voz en español instalada.",
        catalogSize = "Tamaño del catálogo",
        order = "Orden",
        random = "Aleatorio",
        sequential = "Secuencial",
        voiceDetail = "Detalle de voz",
        labelOnly = "Etiqueta",
        fullDescription = "Completo",
        animals = "Animales",
        feelings = "Emociones",
        things = "Cosas",
        actions = "Acciones",
    )

    private val norwegian = UiStrings(
        settings = "Innstillinger",
        volume = "Volum",
        language = "Språk",
        muted = "Dempet",
        noVoice = "ingen talemotor",
        noAudio = "ingen høyttaler/hodetelefoner",
        voiceMissing = "Denne klokken har ikke norsk stemme installert.",
        catalogSize = "Katalogstørrelse",
        order = "Rekkefølge",
        random = "Tilfeldig",
        sequential = "Sekvensiell",
        voiceDetail = "Taledetaljer",
        labelOnly = "Navn",
        fullDescription = "Full",
        animals = "Dyr",
        feelings = "Følelser",
        things = "Ting",
        actions = "Handlinger",
    )

    fun of(language: Language): UiStrings = when (language) {
        Language.ENGLISH -> english
        Language.SPANISH -> spanish
        Language.NORWEGIAN -> norwegian
    }
}
