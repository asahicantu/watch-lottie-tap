package com.example.crittertap.data

import androidx.annotation.RawRes
import androidx.compose.ui.graphics.Color
import com.example.crittertap.R
import java.text.Collator

/**
 * The items the play screen picks from, one list per [Category].
 *
 * To add one: drop `<id>.json` into `app/src/main/assets/animations/`, add a
 * line to its category here, and add the wording to [CritterTexts] for every
 * language. Outside animals the id carries the category (`feelings/happy`), so
 * the file is `animations/<id>.json`.
 */
object CritterCatalog {

    private val animals: List<Critter> = listOf(
        critter("cat", 0xFFF0A04B, soundRes = R.raw.cat),
        critter("dog", 0xFFC98A4B, soundRes = R.raw.dog),
        critter("cow", 0xFFF2AAB4, soundRes = R.raw.cow),
        critter("duck", 0xFFFFD93B, soundRes = R.raw.duck),
        critter("frog", 0xFF6CC24A, soundRes = R.raw.frog),
        critter("lion", 0xFFF4C07A, soundRes = R.raw.lion),
        critter("bee", 0xFFFFD21F),
        critter("sheep", 0xFFF2EEE6, soundRes = R.raw.sheep),
        critter("owl", 0xFFC9A273, soundRes = R.raw.owl),
        critter("pig", 0xFFF6A5B8, soundRes = R.raw.pig),
        critter("horse", 0xFFC17A3F, soundRes = R.raw.horse),
        critter("elephant", 0xFF98A2AD, soundRes = R.raw.elephant),
        critter("monkey", 0xFFDBA97C, soundRes = R.raw.monkey),
        critter("penguin", 0xFFF0912A),
        critter("tiger", 0xFFF0913C, soundRes = R.raw.tiger),
        critter("bear", 0xFFB98C63, soundRes = R.raw.bear),
        critter("rabbit", 0xFFECE7DF),
        critter("mouse", 0xFFA9A29B, soundRes = R.raw.mouse),
        critter("fox", 0xFFE8792B, soundRes = R.raw.fox),
        critter("wolf", 0xFF9BA5AE),
        critter("rooster", 0xFFD94F3D, soundRes = R.raw.rooster),
        critter("goat", 0xFFF2ECE1),
        critter("donkey", 0xFF9B9086, soundRes = R.raw.donkey),
        critter("panda", 0xFFF7F4EE, soundRes = R.raw.panda),
        critter("koala", 0xFF9AA0A6),
        critter("giraffe", 0xFFF0C169, soundRes = R.raw.giraffe),
        critter("hippo", 0xFFA98BB5),
        critter("crocodile", 0xFF5F9E56, soundRes = R.raw.crocodile),
        critter("snake", 0xFF6FBF4A),
        critter("parrot", 0xFF3FB56A, soundRes = R.raw.parrot),
        critter("whale", 0xFF1E88E5),
        critter("shark", 0xFF78909C),
        critter("dolphin", 0xFF4FC3F7),
        critter("octopus", 0xFFBA68C8),
        critter("turtle", 0xFF43A047),
        critter("crab", 0xFFE53935),
        critter("butterfly", 0xFFF06292),
        critter("squirrel", 0xFF8D6E63),
        critter("zebra", 0xFF424242),
        critter("kangaroo", 0xFFFB8C00),
        critter("camel", 0xFFC2B280),
        critter("deer", 0xFF8B4513),
        critter("eagle", 0xFFB8860B),
        critter("flamingo", 0xFFFF80AB),
        critter("hamster", 0xFFFFD180),
        critter("hedgehog", 0xFF6D4C41),
        critter("ladybug", 0xFFD32F2F),
        critter("llama", 0xFFE0E0E0),
        critter("lobster", 0xFFE64A19),
        critter("mole", 0xFF3E2723),
        critter("ostrich", 0xFFBDBDBD),
        critter("peacock", 0xFF0288D1),
        critter("rhino", 0xFF9E9E9E),
        critter("scorpion", 0xFF212121),
        critter("seahorse", 0xFFFFD54F),
        critter("seal", 0xFF78909C),
        critter("sloth", 0xFF795548),
        critter("spider", 0xFF000000),
        critter("toucan", 0xFFFFAB00),
        critter("walrus", 0xFF5D4037),
        critter("bat", 0xFF37474F),
        critter("beaver", 0xFF5D4037),
        critter("cheetah", 0xFFFBC02D),
        critter("dinosaur", 0xFF2E7D32),
        critter("gorilla", 0xFF212121),
        critter("jellyfish", 0xFFCE93D8),
        critter("lemur", 0xFF9E9E9E),
        critter("leopard", 0xFFFFA000),
        critter("otter", 0xFF795548),
        critter("pelican", 0xFFCFD8DC),
        critter("platypus", 0xFF4E342E),
        critter("polar_bear", 0xFFFFFFFF),
        critter("porcupine", 0xFF455A64),
        critter("raccoon", 0xFF616161),
        critter("red_panda", 0xFFD84315),
        critter("snail", 0xFF8D6E63),
        critter("squid", 0xFFEC407A),
        critter("starfish", 0xFFFF7043),
        critter("swan", 0xFFFAFAFA),
        critter("turkey", 0xFFBF360C),
        critter("ant", 0xFFB22222),
        critter("buffalo", 0xFF5D4037),
        critter("hen", 0xFFFFB74D),
        critter("dragon", 0xFF4CAF50),
        critter("goldfish", 0xFFFF9800),
        critter("hyena", 0xFFA1887F),
        critter("iguana", 0xFF8BC34A),
        critter("kiwi", 0xFF795548),
        critter("moose", 0xFF6D4C41),
        critter("narwhal", 0xFF90A4AE),
        critter("orca", 0xFF212121),
        critter("pigeon", 0xFF9E9E9E),
        critter("reindeer", 0xFFA1887F),
        critter("seagull", 0xFFECEFF1),
        critter("shrimp", 0xFFFFAB91),
        critter("skunk", 0xFF000000),
        critter("stingray", 0xFFB0BEC5),
        critter("vulture", 0xFF4E342E),
        critter("wasp", 0xFFFBC02D),
        critter("yak", 0xFF3E2723),
        critter("badger", 0xFF455A64),
        critter("caterpillar", 0xFF8BC34A),
        critter("chameleon", 0xFF4CAF50),
        critter("cockatoo", 0xFFECEFF1),
        critter("crayfish", 0xFFBF360C),
        critter("firefly", 0xFFFBC02D),
        critter("guinea_pig", 0xFFA1887F),
        critter("hummingbird", 0xFF00BCD4),
        critter("kookaburra", 0xFF795548),
        critter("locust", 0xFF9E9D24),
        critter("meerkat", 0xFFD7CCC8),
        critter("mosquito", 0xFF607D8B),
        critter("moth", 0xFF9E9E9E),
        critter("nightingale", 0xFF8D6E63),
        critter("puffin", 0xFF263238),
        critter("salamander", 0xFFFF9800),
        critter("swordfish", 0xFF546E7A),
        critter("woodpecker", 0xFFD32F2F),
        critter("hornet", 0xFFFF6F00),
        critter("okapi", 0xFF3E2723),
        critter("chick", 0xFFFFE066),
        critter("unicorn", 0xFFE1A8F0),
        critter("crow", 0xFF9FA8DA),
        critter("worm", 0xFFF4A6A0),
        critter("wild_boar", 0xFFB0896E),
        critter("stork", 0xFFFF8A75),
        critter("dragonfly", 0xFF4DD0C4),
        critter("clownfish", 0xFFFF8C42),
        critter("pufferfish", 0xFFE6D36A),
        critter("hermit_crab", 0xFFFFA07A),
        critter("armadillo", 0xFFD2B48C),
        critter("anteater", 0xFFBCAAA4),
        critter("axolotl", 0xFFFFAFCC),
        critter("orangutan", 0xFFE97B35),
        critter("capybara", 0xFFC99A6B),
        critter("lynx", 0xFFD9B382),
        critter("manatee", 0xFFA7B8C2),
        critter("pangolin", 0xFFC8A165),
        critter("tapir", 0xFFAFA4B8),
        critter("chipmunk", 0xFFDD9A55),
        critter("ferret", 0xFFE0C9A6),
        critter("wombat", 0xFFB59A8A),
        critter("tasmanian_devil", 0xFFE57373),
        critter("gecko", 0xFFFFB833),
        critter("cricket", 0xFFC8894F),
        critter("praying_mantis", 0xFF7ED957),
        critter("eel", 0xFF8ED3E8),
        critter("clam", 0xFFD7C4E8),
        critter("roadrunner", 0xFF7FB8D8),
        critter("sea_urchin", 0xFFB57BE8),
    )

    private val feelings: List<Critter> = listOf(
        critter("feelings/happy", 0xFFFFD54F),
        critter("feelings/sad", 0xFF64B5F6),
        critter("feelings/angry", 0xFFFF6B5E),
        critter("feelings/scared", 0xFFB39DDB),
        critter("feelings/surprised", 0xFFFFB74D),
        critter("feelings/shy", 0xFFF48FB1),
        critter("feelings/excited", 0xFFFFCA28),
        critter("feelings/proud", 0xFFFFD700),
        critter("feelings/embarrassed", 0xFFFF8A9A),
        critter("feelings/jealous", 0xFF9CCC65),
        critter("feelings/bored", 0xFFB0BEC5),
        critter("feelings/tired", 0xFF9FA8DA),
        critter("feelings/lonely", 0xFF90CAF9),
        critter("feelings/loved", 0xFFFF80AB),
        critter("feelings/calm", 0xFF80DEEA),
        critter("feelings/worried", 0xFFBCAAA4),
        critter("feelings/nervous", 0xFFCE93D8),
        critter("feelings/confused", 0xFFFFCC80),
        critter("feelings/curious", 0xFF4DD0E1),
        critter("feelings/disgusted", 0xFFAED581),
        critter("feelings/frustrated", 0xFFFF8A65),
        critter("feelings/grumpy", 0xFFE0A070),
        critter("feelings/disappointed", 0xFFA1B5C8),
        critter("feelings/guilty", 0xFFC5B4E3),
        critter("feelings/grateful", 0xFFFFB6A3),
        critter("feelings/hopeful", 0xFFFFF176),
    )
    private val things: List<Critter> = listOf(
        critter("things/ball", 0xFFFF5252),
        critter("things/car", 0xFF42A5F5),
        critter("things/chair", 0xFFD7A86E),
        critter("things/table", 0xFFC69C6D),
        critter("things/spoon", 0xFFCFD8DC),
        critter("things/cup", 0xFF4DD0E1),
        critter("things/bed", 0xFF9FA8DA),
        critter("things/book", 0xFFFF8A65),
        critter("things/shoe", 0xFFEF5350),
        critter("things/door", 0xFFBC8F6F),
        critter("things/apple", 0xFFFF6B6B),
        critter("things/banana", 0xFFFFE135),
        critter("things/bread", 0xFFE0B070),
        critter("things/milk", 0xFFF5F5F5),
        critter("things/hat", 0xFFD4B06A),
        critter("things/key", 0xFFFFC107),
        critter("things/clock", 0xFFFFCC80),
        critter("things/lamp", 0xFFFFE57F),
        critter("things/bus", 0xFFFFCA28),
        critter("things/train", 0xFFE57373),
        critter("things/airplane", 0xFF90CAF9),
        critter("things/bicycle", 0xFF66BB6A),
        critter("things/toothbrush", 0xFF40E0D0),
        critter("things/soap", 0xFFB2EBF2),
        critter("things/umbrella", 0xFFBA68C8),
        critter("things/sock", 0xFF81C784),
        critter("things/cookie", 0xFFD99A5B),
        critter("things/bathtub", 0xFF81D4FA),
        critter("things/boat", 0xFF4FC3F7),
        critter("things/cake", 0xFFF8A5C2),
        critter("things/egg", 0xFFFFF3D6),
        critter("things/window", 0xFFA7D8F0),
        critter("things/orange", 0xFFFFA726),
        critter("things/truck", 0xFFFF7043),
        critter("things/television", 0xFF9FA8DA),
        critter("things/towel", 0xFF4DB6AC),
        critter("things/tractor", 0xFF8BC34A),
        critter("things/rocket", 0xFFFF7961),
        critter("things/ambulance", 0xFFFF8A80),
        critter("things/glasses", 0xFF90CAF9),
        critter("things/fire_truck", 0xFFFF5A4F),
        critter("things/boot", 0xFFFFD740),
        critter("things/shirt", 0xFF64B5F6),
        critter("things/pants", 0xFF7E9CD8),
        critter("things/dress", 0xFFF06292),
    )
    private val actions: List<Critter> = listOf(
        critter("actions/run", 0xFFFF8A65),
        critter("actions/walk", 0xFF81C784),
        critter("actions/jump", 0xFFFFD54F),
        critter("actions/sit", 0xFFA1887F),
        critter("actions/stand", 0xFF90A4AE),
        critter("actions/lie_down", 0xFF9FA8DA),
        critter("actions/sleep", 0xFF7986CB),
        critter("actions/wake_up", 0xFFFFCA28),
        critter("actions/cry", 0xFF4FC3F7),
        critter("actions/smile", 0xFFAED581),
    )

    // Below the four lists: an object initialises top to bottom.

    /** Every item of every category. */
    val all: List<Critter> = animals + feelings + things + actions

    /** The categories that have something to show, in menu order. */
    val available: List<Category> = Category.entries.filter { of(it).isNotEmpty() }

    private val byId = all.associateBy { it.id }

    fun of(category: Category): List<Critter> = when (category) {
        Category.Animals -> animals
        Category.Feelings -> feelings
        Category.Things -> things
        Category.Actions -> actions
    }

    /** The first [count] of [items]. Things then run A to Z by their name in [language]. */
    fun deck(
        category: Category,
        count: Int,
        language: Language,
        items: List<Critter> = of(category),
    ): List<Critter> {
        val kept = items.take(count)
        if (category != Category.Things) return kept
        val collator = Collator.getInstance(language.locale).apply { strength = Collator.PRIMARY }
        return kept.sortedWith(compareBy(collator) { CritterTexts.of(it.id, language).label })
    }

    operator fun get(id: String): Critter = byId.getValue(id)

    private fun critter(id: String, accent: Long, @RawRes soundRes: Int? = null) =
        Critter(id = id, assetPath = "animations/$id.json", accent = Color(accent),
                soundRes = soundRes)
}
