package com.example.crittertap.ui

import android.content.Intent
import android.provider.Settings
import android.view.ViewConfiguration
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
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.key
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.ExperimentalComposeUiApi
import androidx.compose.ui.Modifier
import androidx.compose.ui.focus.FocusRequester
import androidx.compose.ui.focus.focusRequester
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.input.rotary.onRotaryScrollEvent
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.tooling.preview.Preview
import androidx.compose.ui.unit.dp
import androidx.wear.compose.material3.MaterialTheme
import androidx.wear.tooling.preview.devices.WearDevices
import androidx.compose.ui.semantics.Role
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
import com.example.crittertap.ui.theme.CritterColors
import com.example.crittertap.ui.theme.CritterTapTheme
import kotlin.math.floor
import kotlin.math.roundToInt
import kotlin.math.sqrt

private val NAME_BOTTOM = 12.dp
private val NAME_GAP = 2.dp
private val NOTICE_TOP = 16.dp

/** Where drawings may reach on their 300 unit canvas, measured from its centre. */
internal const val DRAWING_TOP = 138f
internal const val DRAWING_BOTTOM = 131f
internal const val DRAWING_EDGE = 175f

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
    // One click of a bezel scrolls by exactly this much; it differs with the screen's density.
    val rotarySteps = remember(context) {
        RotarySteps(ViewConfiguration.get(context).scaledVerticalScrollFactor)
    }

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
            // Not every watch has these settings screens.
            runCatching { context.startActivity(it) }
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
                val steps = rotarySteps.add(event.verticalScrollPixels)
                if (steps != 0) {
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
        )

        // A watch with no text-to-speech engine or audio output would otherwise
        // just be mysteriously silent, so say so instead.
        AnimatedVisibility(
            visible = voiceStatus != CritterVoice.Status.Ready && voiceStatus != CritterVoice.Status.Starting,
            enter = fadeIn(tween(400)),
            exit = fadeOut(tween(200)),
            modifier = Modifier.align(Alignment.TopCenter),
        ) {
            val radius = LocalConfiguration.current.screenWidthDp / 2f
            // The place to tap is taller than the notice, which hides as little as it can.
            Box(
                modifier = Modifier
                    .heightIn(min = 60.dp)
                    .clickable(
                        enabled = voiceStatus != CritterVoice.Status.Starting,
                        role = Role.Button,
                    ) { openAudioSettings() },
                contentAlignment = Alignment.TopCenter,
            ) {
                // It lies over the animation, so it brings its own background and stays on one line.
                FittedText(
                    text = when (voiceStatus) {
                        CritterVoice.Status.NoEngine -> strings.noVoice
                        CritterVoice.Status.NoAudioOutput -> strings.noAudio
                        else -> ""
                    },
                    style = MaterialTheme.typography.labelSmall.copy(
                        color = CritterColors.UnselectedContent,
                        textAlign = TextAlign.Center,
                    ),
                    modifier = Modifier
                        .padding(top = NOTICE_TOP)
                        // Its rounded corners stay inside the screen 4 dp below its top edge.
                        .widthIn(max = chord(radius, radius - NOTICE_TOP.value - 4).dp)
                        .background(CritterColors.Container, RoundedCornerShape(12.dp))
                        .padding(horizontal = 8.dp, vertical = 2.dp),
                )
            }
        }

    }
}

/**
 * The stage where the critter animation and its label are displayed.
 *
 * The animation is as large as the round screen and the name below it allow.
 */
@Composable
private fun CritterStage(
    critter: Critter,
    text: CritterText,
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

    BoxWithConstraints(modifier = Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
        val radius = maxWidth.value / 2
        val nameStyle = MaterialTheme.typography.titleMedium
        val nameHeight = with(LocalDensity.current) { nameStyle.lineHeight.toDp() }
        val (size, lift) = stageFit(radius, nameTop = radius - (NAME_BOTTOM + nameHeight + NAME_GAP).value)

        LottieAnimation(
            composition = composition,
            progress = {
                val frames = composition?.durationFrames
                if (frames != null && '/' in critter.id) wholeFrame(progress, frames) else progress
            },
            modifier = Modifier
                .offset(y = -lift.dp)
                .size(size.dp)
                .scale(squash.value)
                .semantics { this.contentDescription = contentDescription },
        )
        SparkleBurst(
            trigger = reaction,
            color = critter.accent,
            modifier = Modifier
                .fillMaxWidth()
                .aspectRatio(1f),
        )
        FittedText(
            text = text.label,
            style = nameStyle.copy(
                fontWeight = FontWeight.SemiBold,
                // Gone at once while the next drawing loads; only its return is faded.
                color = critter.accent.copy(alpha = if (composition == null) 0f else labelAlpha),
                textAlign = TextAlign.Center,
            ),
            modifier = Modifier
                .align(Alignment.BottomCenter)
                .padding(bottom = NAME_BOTTOM)
                // The letters stand about 4 dp above the bottom of their line.
                .width(chord(radius, radius - NAME_BOTTOM.value - 4).dp),
        )
    }
}

/** How wide a round screen is at [distance] from its centre. */
internal fun chord(radius: Float, distance: Float): Float =
    2 * sqrt(radius * radius - distance * distance)

/**
 * The largest canvas size, and how far to lift it, so that a drawing neither leaves
 * the round screen nor reaches [nameTop], the distance from the centre to the name.
 */
internal fun stageFit(radius: Float, nameTop: Float): Pair<Float, Float> {
    val centred = radius / DRAWING_EDGE
    if (DRAWING_BOTTOM * centred <= nameTop) return 300 * centred to 0f
    // Lifted until its bottom meets the name, with its top corners on the screen's edge:
    // (EDGE s)^2 + 2 TOP s lift + lift^2 = radius^2, where lift = BOTTOM s - nameTop.
    val a = DRAWING_EDGE * DRAWING_EDGE + 2 * DRAWING_TOP * DRAWING_BOTTOM + DRAWING_BOTTOM * DRAWING_BOTTOM
    val b = nameTop * (DRAWING_TOP + DRAWING_BOTTOM)
    val c = nameTop * nameTop - radius * radius
    val scale = (b + sqrt(b * b - a * c)) / a
    return 300 * scale to DRAWING_BOTTOM * scale - nameTop
}

/**
 * Turns bezel or crown scrolling into whole items. [pixelsPerStep] has to be what one
 * click of a bezel sends: with less, the rest adds up and some clicks move two items.
 */
internal class RotarySteps(private val pixelsPerStep: Float) {
    private var pixels = 0f

    fun add(scrolled: Float): Int {
        pixels += scrolled
        val steps = (pixels / pixelsPerStep).roundToInt()
        pixels -= steps * pixelsPerStep
        return steps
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
