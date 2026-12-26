package com.example.crittertap.ui

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test
import kotlin.math.hypot
import kotlin.math.min
import kotlin.math.sqrt

class PlayScreenMathTest {

    @Test
    fun `each click of the bezel moves one item, on every screen density`() {
        // The system sends 64 dp for a click.
        listOf(1.5f, 2f, 2.125f).map { it * 64 }.forEach { click ->
            val steps = RotarySteps(click)
            assertEquals(List(20) { 1 }, List(20) { steps.add(click) })
            assertEquals(List(20) { -1 }, List(20) { steps.add(-click) })
            assertEquals("two clicks in one event", 2, steps.add(2 * click))
        }
    }

    @Test
    fun `a smooth crown moves one item for each click's worth of turning`() {
        val steps = RotarySteps(128f)
        assertEquals(10, (1..160).sumOf { steps.add(8f) })
    }

    @Test
    fun `the largest drawing stays on the round screen and off the name`() {
        listOf(192f, 213f, 227f).forEach { screen ->
            listOf(18f, 23f, 40f).forEach { line ->
                val radius = screen / 2
                val nameTop = radius - 12 - line
                val (size, lift) = stageFit(radius, nameTop)
                val scale = size / 300
                val topCorner = hypot(
                    min(150f, sqrt(DRAWING_EDGE * DRAWING_EDGE - DRAWING_TOP * DRAWING_TOP)) * scale,
                    DRAWING_TOP * scale + lift,
                )
                val reach = maxOf(topCorner, DRAWING_EDGE * scale)
                val gap = nameTop - (DRAWING_BOTTOM * scale - lift)
                assertTrue("$screen reaches $reach", reach <= radius + 0.01f)
                assertTrue("$screen leaves $gap", gap >= -0.01f)
                assertTrue("$screen could be larger", reach >= radius - 0.01f)
            }
        }
    }
}
