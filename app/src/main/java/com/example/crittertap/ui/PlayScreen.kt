package com.example.crittertap.ui

import android.content.Intent
import android.provider.Settings
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.Spring
import androidx.compose.animation.core.spring
import androidx.compose.ui.draw.scale
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.focusable
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.key
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.ExperimentalComposeUiApi
import androidx.compose.ui.Modifier
import androidx.compose.ui.focus.FocusRequester
import androidx.compose.ui.focus.focusRequester
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.input.rotary.onRotaryScrollEvent
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.tooling.preview.Preview
import androidx.compose.ui.unit.dp
import androidx.wear.compose.material3.MaterialTheme
import androidx.wear.compose.material3.Text
import androidx.wear.tooling.preview.devices.WearDevices
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.lifecycle.SavedStateHandle
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewmodel.compose.viewModel
import com.airbnb.lottie.compose.LottieAnimation
import com.airbnb.lottie.compose.LottieCompositionSpec
import com.airbnb.lottie.compose.LottieConstants
import com.airbnb.lottie.compose.animateLottieCompositionAsState
import com.airbnb.lottie.compose.rememberLottieComposition
import com.example.crittertap.audio.CritterVoice
import com.example.crittertap.data.Critter
import com.example.crittertap.data.CritterCatalog
import com.example.crittertap.data.CritterText
import com.example.crittertap.data.CritterTexts
import com.example.crittertap.data.Language
import com.example.crittertap.data.UiStrings
import com.example.crittertap.data.UiText
import com.example.crittertap.settings.ShufflingMode
import com.example.crittertap.ui.theme.CritterTapTheme
import kotlin.math.floor
import kotlin.math.roundToInt

private const val ROTARY_STEP_PIXELS = 90f

/**
 * Width of the animation as a fraction of the screen. Sized so that, centred, it
 * still clears the name underneath on the smallest round Wear screen (396 px)
 * as well as the 454 px one.
 */
private const val ANIMATION_FRACTION = 0.82f
private val HINT_LINE_HEIGHT = 22.dp

/**
 * The main play screen of the toy.
 *
 * Interactions:
 * * **Tap** — the first time a critter appears, says its description, then
 *   the noise it makes; tapping it again says its name, then its noise.
 * * **Double tap** — brings on the next critter (and introduces it).
 * * **Rotating bezel / crown** — steps through the catalog in order.
 *
 * @param language The current [Language] selected in settings.
 * @param strings The localized UI strings.
 * @param onCritterShown Callback when a critter is first presented to the user (usually for voice).
 * @param onCritterPoked Callback when an already-shown critter is tapped again (usually for voice).
 * @param modifier Modifier for the root container.
 * @param voiceStatus The availability status of the text-to-speech engine.
 * @param viewModel The ViewModel managing play state.
 */
@OptIn(ExperimentalComposeUiApi::class)
@Composable
fun PlayScreen(
    language: Language,
    strings: UiStrings,
    onCritterShown: (Critter, CritterText) -> Unit,
    onCritterPoked: (Critter, CritterText) -> Unit,
    modifier: Modifier = Modifier,
    voiceStatus: CritterVoice.Status = CritterVoice.Status.Ready,
    viewModel: PlayViewModel
) {
    val uiState by viewModel.uiState.collectAsStateWithLifecycle()

    // Introduce whatever is on screen when the player arrives, and again if the
    // language changes underneath them.
    LaunchedEffect(language) {
        viewModel.onLanguageChanged(language)
        val currentState = viewModel.uiState.value
        onCritterShown(currentState.critter, currentState.text)
    }

    PlayScreen(
        uiState = uiState,
        strings = strings,
        onSpeak = { viewModel.onSpeakTriggered(onCritterPoked) },
        onNext = { viewModel.onNextCritterTriggered(onCritterShown) },
        onRotaryScroll = { steps -> viewModel.onRotaryScroll(steps, onCritterShown) },
        modifier = modifier,
        voiceStatus = voiceStatus,
    )
}

@OptIn(ExperimentalComposeUiApi::class)
@Composable
fun PlayScreen(
    uiState: PlayUiState,
    strings: UiStrings,
    onSpeak: () -> Unit,
    onNext: () -> Unit,
    onRotaryScroll: (Int) -> Unit,
    modifier: Modifier = Modifier,
    voiceStatus: CritterVoice.Status = CritterVoice.Status.Ready,
) {
    val context = LocalContext.current
    val haptics = remember(context) { CritterHaptics(context) }
    val focusRequester = remember { FocusRequester() }
    var rotaryAccumulator by remember { mutableFloatStateOf(0f) }

    LaunchedEffect(Unit) {
        runCatching { focusRequester.requestFocus() }
    }

    fun openAudioSettings() {
        val intent = when (voiceStatus) {
            CritterVoice.Status.NoAudioOutput -> Intent(Settings.ACTION_BLUETOOTH_SETTINGS)
            CritterVoice.Status.NoEngine -> Intent("com.android.settings.TTS_SETTINGS")
            else -> null
        }
        intent?.let {
            it.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            context.startActivity(it)
        }
    }

    fun speak() {
        haptics.poke()
        onSpeak()
    }

    fun next() {
        haptics.arrive()
        onNext()
    }

    Box(
        modifier = modifier
            .fillMaxSize()
            .background(Color.Black)
            .onRotaryScrollEvent { event ->
                rotaryAccumulator += event.verticalScrollPixels
                val steps = (rotaryAccumulator / ROTARY_STEP_PIXELS).roundToInt()
                if (steps != 0) {
                    rotaryAccumulator -= steps * ROTARY_STEP_PIXELS
                    haptics.arrive()
                    onRotaryScroll(steps)
                }
                true
            }
            .focusRequester(focusRequester)
            .focusable()
            .pointerInput(Unit) {
                detectTapGestures(
                    onTap = { speak() },
                    onDoubleTap = { next() },
                )
            },
        contentAlignment = Alignment.Center,
    ) {
        CritterStage(
            critter = uiState.critter,
            text = uiState.text,
            reaction = uiState.interactions,
            hint = when (uiState.interactions) {
                0 -> strings.tapHint
                1 -> strings.doubleTapHint
                else -> null
            },
        )

        // A watch with no text-to-speech engine or audio output would otherwise
        // just be mysteriously silent, so say so instead.
        AnimatedVisibility(
            visible = voiceStatus != CritterVoice.Status.Ready && voiceStatus != CritterVoice.Status.Starting,
            enter = fadeIn(tween(400)),
            exit = fadeOut(tween(200)),
            modifier = Modifier
                .align(Alignment.TopCenter)
                .padding(top = 8.dp)
                .clickable(enabled = voiceStatus != CritterVoice.Status.Starting) {
                    openAudioSettings()
                },
        ) {
            Text(
                text = when (voiceStatus) {
                    CritterVoice.Status.NoEngine -> strings.noVoice
                    CritterVoice.Status.NoAudioOutput -> strings.noAudio
                    else -> ""
                },
                style = MaterialTheme.typography.labelSmall,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
                textAlign = TextAlign.Center,
            )
        }

    }
}

/**
 * The stage where the critter animation and its label are displayed.
 *
 * The animation sits dead centre of the watch face; the name and the gesture
 * hint hang off the bottom.
 */
@Composable
private fun CritterStage(
    critter: Critter,
    text: CritterText,
    hint: String?,
    reaction: Int,
) {
    val composition by rememberLottieComposition(
        LottieCompositionSpec.Asset(critter.assetPath),
    )
    // Lottie starts a new composition where the last one was: a new state starts at frame 0.
    val progress by key(critter.id) {
        animateLottieCompositionAsState(
            composition = composition,
            iterations = LottieConstants.IterateForever,
            restartOnPlay = true,
            // Watches often run with system animator scale turned down or off.
            ignoreSystemAnimatorScale = true,
        )
    }
    val labelAlpha by animateFloatAsState(
        targetValue = if (composition == null) 0f else 1f,
        animationSpec = tween(250),
        label = "labelAlpha",
    )

    // Presses in, then springs back past its resting size: the critter reacts
    // to being poked rather than looping on regardless.
    val squash = remember { Animatable(1f) }
    LaunchedEffect(reaction) {
        if (reaction <= 0) return@LaunchedEffect
        squash.snapTo(0.86f)
        squash.animateTo(
            targetValue = 1f,
            animationSpec = spring(
                dampingRatio = Spring.DampingRatioMediumBouncy,
                stiffness = Spring.StiffnessLow,
            ),
        )
    }

    val contentDescription = "${text.label}: ${text.description}"

    Box(modifier = Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
        Box(
            modifier = Modifier
                .align(Alignment.TopCenter)
                .fillMaxWidth()
                .padding(start = 26.dp, end = 26.dp, top = 16.dp),
            contentAlignment = Alignment.Center,
        ) {
            HintLine(hint)
        }

        LottieAnimation(
            composition = composition,
            progress = {
                val frames = composition?.durationFrames
                if (frames != null && '/' in critter.id) wholeFrame(progress, frames) else progress
            },
            modifier = Modifier
                .fillMaxWidth(ANIMATION_FRACTION)
                .aspectRatio(1f)
                .scale(squash.value)
                .semantics { this.contentDescription = contentDescription },
        )
        SparkleBurst(
            trigger = reaction,
            color = critter.accent,
            modifier = Modifier
                .fillMaxWidth((ANIMATION_FRACTION * 1.3f).coerceAtMost(1f))
                .aspectRatio(1f),
        )
        Box(
            modifier = Modifier
                .align(Alignment.BottomCenter)
                .fillMaxWidth()
                .padding(start = 26.dp, end = 26.dp, bottom = 12.dp),
            contentAlignment = Alignment.Center,
        ) {
            Text(
                text = text.label,
                style = MaterialTheme.typography.titleMedium,
                fontWeight = FontWeight.SemiBold,
                color = critter.accent.copy(alpha = labelAlpha),
                textAlign = TextAlign.Center,
                maxLines = 1,
            )
        }
    }
}

/**
 * [progress] moved back to just after the start of the frame it is in. Children mix
 * parts that jump on whole frames with parts that turn smoothly, so in between
 * frames their arms come apart.
 */
internal fun wholeFrame(progress: Float, durationFrames: Float): Float =
    // The 0.01 keeps rounding from landing just before the frame.
    ((floor(progress * durationFrames) + 0.01f) / durationFrames).coerceAtMost(1f)

/** One reserved line that fades its text in and out without changing height. */
@Composable
private fun HintLine(hint: String?) {
    var lastShown by remember { mutableStateOf("") }
    if (hint != null) lastShown = hint
    val alpha by animateFloatAsState(
        targetValue = if (hint != null) 1f else 0f,
        animationSpec = tween(if (hint != null) 500 else 250),
        label = "hintAlpha",
    )
    Box(modifier = Modifier.height(HINT_LINE_HEIGHT), contentAlignment = Alignment.Center) {
        Text(
            text = lastShown,
            style = MaterialTheme.typography.labelSmall,
            color = MaterialTheme.colorScheme.outline.copy(alpha = alpha),
            textAlign = TextAlign.Center,
            maxLines = 1,
        )
    }
}

@Preview(device = WearDevices.LARGE_ROUND, showSystemUi = true)
@Composable
private fun PlayScreenPreview() {
    val sampleCritter = CritterCatalog.all.first()
    val sampleText = CritterTexts.of(sampleCritter.id, Language.ENGLISH)
    CritterTapTheme {
        PlayScreen(
            uiState = PlayUiState(
                critter = sampleCritter,
                text = sampleText,
                interactions = 0,
                index = 0,
            ),
            strings = UiText.of(Language.ENGLISH),
            onSpeak = {},
            onNext = {},
            onRotaryScroll = {},
        )
    }
}
