package com.example.crittertap.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.runtime.Composable
import androidx.compose.runtime.derivedStateOf
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.tooling.preview.Preview
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.wear.compose.foundation.lazy.ScalingLazyColumn
import androidx.wear.compose.foundation.lazy.ScalingLazyColumnDefaults
import androidx.wear.compose.foundation.lazy.rememberScalingLazyListState
import androidx.wear.compose.material3.Button
import androidx.wear.compose.material3.ButtonDefaults
import androidx.wear.compose.material3.MaterialTheme
import androidx.wear.tooling.preview.devices.WearDevices
import com.airbnb.lottie.LottieComposition
import com.airbnb.lottie.compose.LottieAnimation
import com.airbnb.lottie.compose.LottieCompositionSpec
import com.airbnb.lottie.compose.LottieConstants
import com.airbnb.lottie.compose.animateLottieCompositionAsState
import com.airbnb.lottie.compose.rememberLottieComposition
import com.example.crittertap.data.Category
import com.example.crittertap.data.Language
import com.example.crittertap.data.UiStrings
import com.example.crittertap.data.UiText
import com.example.crittertap.data.nameOf
import com.example.crittertap.ui.theme.CritterColors
import com.example.crittertap.ui.theme.CritterTapTheme

/**
 * The landing screen: pick a category to play, or go and change the settings.
 *
 * Made for a child who cannot read: each category has its own moving picture and
 * colour, and nothing else takes up room. It opens on the second category, with the
 * first in full above it. The list only holds the buttons in view, so only their
 * pictures move.
 */
@Composable
fun MenuScreen(
    strings: UiStrings,
    categories: List<Category>,
    onPlay: (Category) -> Unit,
    onSettings: () -> Unit,
    modifier: Modifier = Modifier,
) {
    // Three to a screen, still 48 dp high where the list shrinks them.
    val categoryHeight = (LocalConfiguration.current.screenHeightDp * 0.3f).dp
    ScalingLazyColumn(
        state = rememberScalingLazyListState(),
        modifier = modifier
            .fillMaxSize()
            .background(Color.Black),
        horizontalAlignment = Alignment.CenterHorizontally,
        // Shrinks earlier than usual, or the round edge cuts into the first and third picture.
        scalingParams = ScalingLazyColumnDefaults.scalingParams(
            edgeScale = 0.5f,
            minTransitionArea = 0.5f,
            maxTransitionArea = 0.65f,
        ),
    ) {
        items(categories.size) { index ->
            val category = categories[index]
            MenuButton(
                label = strings.nameOf(category),
                picture = category.name.lowercase(),
                height = categoryHeight,
                container = category.color,
                content = Color.White,
                onClick = { onPlay(category) },
                modifier = Modifier.fillMaxWidth(),
            )
        }
        item {
            MenuButton(
                label = strings.settings,
                picture = "settings",
                height = 48.dp,
                container = CritterColors.Container,
                content = CritterColors.UnselectedContent,
                onClick = onSettings,
                modifier = Modifier.fillMaxWidth(0.75f),
            )
        }
    }
}

private val Category.color: Color
    get() = when (this) {
        Category.Animals -> CritterColors.SelectedContainer
        Category.Feelings -> Color(0xFFA8325A)
        Category.Things -> Color(0xFF1F5FA8)
        Category.Actions -> Color(0xFF6A3FB0)
    }

/** The [picture] is a file in `animations/menu`; without it the name stands alone. */
@Composable
private fun MenuButton(
    label: String,
    picture: String,
    height: Dp,
    container: Color,
    content: Color,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
) {
    val loaded = rememberLottieComposition(
        LottieCompositionSpec.Asset("animations/menu/$picture.json"),
    )
    Button(
        onClick = onClick,
        modifier = modifier.height(height),
        colors = ButtonDefaults.buttonColors(
            containerColor = container,
            contentColor = content,
        ),
        contentPadding = PaddingValues(start = 8.dp, end = 10.dp),
    ) {
        if (!loaded.isFailure) {
            MenuPicture(loaded.value, Modifier.size(height - 8.dp))
            Spacer(Modifier.width(8.dp))
        }
        FittedText(
            text = label,
            style = MaterialTheme.typography.labelMedium.copy(
                color = content,
                textAlign = if (loaded.isFailure) TextAlign.Center else TextAlign.Start,
            ),
            modifier = Modifier.weight(1f),
        )
    }
}

@Composable
private fun MenuPicture(composition: LottieComposition?, modifier: Modifier) {
    val progress by animateLottieCompositionAsState(
        composition = composition,
        iterations = LottieConstants.IterateForever,
        ignoreSystemAnimatorScale = true,
    )
    // Whole frames only: AniCraft art needs it, and it draws half as often as the screen refreshes.
    val shown by remember(composition) {
        derivedStateOf { composition?.let { wholeFrame(progress, it.durationFrames) } ?: 0f }
    }
    LottieAnimation(composition = composition, progress = { shown }, modifier = modifier)
}

@Preview(device = WearDevices.LARGE_ROUND, showSystemUi = true)
@Composable
private fun MenuScreenPreview() {
    CritterTapTheme {
        MenuScreen(UiText.of(Language.ENGLISH), Category.entries, onPlay = {}, onSettings = {})
    }
}
