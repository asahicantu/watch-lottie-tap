package com.example.crittertap.ui

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test
import kotlin.math.floor

class WholeFrameTest {

    @Test
    fun `lands just after the start of the frame it is in, and stays there`() {
        // Lottie takes 0.01 off the end of a 90 frame animation.
        listOf(89.99f, 90f).forEach { duration ->
            listOf(0f, 23.5f, 24.9f, 33.5f, 89.5f).forEach { frame ->
                val once = wholeFrame(frame / duration, duration)
                val twice = wholeFrame(once, duration)
                listOf(once, twice).forEach { result ->
                    val shown = result * duration
                    assertTrue("$frame of $duration shows $shown", shown in floor(frame)..floor(frame) + 0.05f)
                }
            }
        }
    }

    @Test
    fun `stays between 0 and 1`() {
        listOf(89.99f, 90f).forEach { duration ->
            (0..1000).forEach { assertTrue(wholeFrame(it / 1000f, duration) in 0f..1f) }
        }
        assertEquals(1f, wholeFrame(1f, 90f), 0f)
    }
}
