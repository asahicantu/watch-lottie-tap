package com.example.crittertap.data

/**
 * The wording of the settings and messages, per language. What the items and
 * categories are called and say is in `assets/catalog.json`.
 *
 * Neither is in `strings.xml`, because the language is chosen inside the app
 * rather than by the watch's system locale.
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
)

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
    )

    private val norwegian = UiStrings(
        settings = "Innstillinger",
        volume = "Volum",
        language = "Språk",
        muted = "Dempet",
        noVoice = "ingen talemotor",
        noAudio = "ingen høyttaler/headset",
        voiceMissing = "Denne klokken har ikke norsk stemme installert.",
        catalogSize = "Antall",
        order = "Rekkefølge",
        random = "Tilfeldig",
        sequential = "Etter tur",
        voiceDetail = "Hva som sies",
        labelOnly = "Navn",
        fullDescription = "Alt",
    )

    fun of(language: Language): UiStrings = when (language) {
        Language.ENGLISH -> english
        Language.SPANISH -> spanish
        Language.NORWEGIAN -> norwegian
    }
}
