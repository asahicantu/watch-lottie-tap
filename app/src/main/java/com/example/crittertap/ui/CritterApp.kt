package com.example.crittertap.ui

import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.remember
import androidx.compose.ui.platform.LocalContext
import androidx.lifecycle.viewmodel.compose.viewModel
import androidx.navigation.NavController
import androidx.wear.compose.navigation.SwipeDismissableNavHost
import androidx.wear.compose.navigation.composable
import androidx.wear.compose.navigation.rememberSwipeDismissableNavController
import com.example.crittertap.audio.AndroidSoundPlayer
import com.example.crittertap.audio.AndroidSpeechEngine
import com.example.crittertap.audio.CritterVoice
import com.example.crittertap.data.Category
import com.example.crittertap.data.CritterCatalog
import com.example.crittertap.data.UiText
import com.example.crittertap.settings.SettingsRepository

object Routes {
    const val MENU = "menu"
    const val PLAY = "play/{category}"
    const val SETTINGS = "settings"

    /** The address of [PLAY] for one category. */
    fun play(category: Category): String = "play/${category.name}"
}

/**
 * The root Composable for the CritterTap application.
 *
 * It manages the app's navigation, central settings, and voice engine lifecycle.
 */
@Composable
fun CritterApp() {
    val context = LocalContext.current
    val settings = remember { SettingsRepository(context) }
    val voice = remember {
        CritterVoice(AndroidSpeechEngine(context), AndroidSoundPlayer(context))
    }
    val navController = rememberSwipeDismissableNavController()

    DisposableEffect(voice) {
        onDispose { voice.shutdown() }
    }
    LaunchedEffect(settings.language) { voice.setLanguage(settings.language) }
    LaunchedEffect(settings.volume) { voice.setVolume(settings.volume) }
    LaunchedEffect(settings.speakLabelOnly) { voice.setSpeakLabelOnly(settings.speakLabelOnly) }

    // Nothing should keep talking once the play screen is left.
    DisposableEffect(navController, voice) {
        val listener = NavController.OnDestinationChangedListener { _, destination, _ ->
            if (destination.route != Routes.PLAY) voice.stop()
        }
        navController.addOnDestinationChangedListener(listener)
        onDispose { navController.removeOnDestinationChangedListener(listener) }
    }

    SwipeDismissableNavHost(
        navController = navController,
        startDestination = Routes.MENU,
    ) {
        composable(Routes.MENU) {
            MenuScreen(
                strings = UiText.of(settings.language),
                categories = CritterCatalog.available,
                onPlay = {
                    // Two fingers can press two buttons before the menu is gone.
                    if (navController.currentDestination?.route == Routes.MENU) {
                        navController.navigate(Routes.play(it))
                    }
                },
                onSettings = { navController.navigate(Routes.SETTINGS) },
            )
        }
        composable(Routes.PLAY) { entry ->
            val category = Category.valueOf(entry.arguments?.getString("category")!!)
            val playViewModel: PlayViewModel = viewModel(
                factory = PlayViewModel.factory(
                    CritterCatalog.deck(
                        category,
                        settings.itemCounts.getValue(category),
                        settings.language,
                    ),
                    settings.shufflingMode,
                )
            )
            PlayScreen(
                language = settings.language,
                strings = UiText.of(settings.language),
                voiceStatus = voice.status,
                onCritterShown = voice::say,
                onCritterPoked = voice::replay,
                viewModel = playViewModel
            )
        }
        composable(Routes.SETTINGS) {
            SettingsScreen(
                strings = UiText.of(settings.language),
                language = settings.language,
                volume = settings.volume,
                itemCounts = settings.itemCounts,
                shufflingMode = settings.shufflingMode,
                speakLabelOnly = settings.speakLabelOnly,
                missingVoiceFor = voice.missingVoiceFor,
                onLanguage = settings::updateLanguage,
                onVolume = settings::updateVolume,
                onItemCount = settings::updateItemCount,
                onShufflingMode = settings::updateShufflingMode,
                onSpeakLabelOnly = settings::updateSpeakLabelOnly,
            )
        }
    }
}
