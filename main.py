def on_gesture_shake():
    music.play(music.create_sound_expression(WaveShape.SINE,
            5000,
            0,
            255,
            0,
            500,
            SoundExpressionEffect.NONE,
            InterpolationCurve.LINEAR),
        music.PlaybackMode.LOOPING_IN_BACKGROUND)
    basic.show_icon(IconNames.SAD)
    basic.show_icon(IconNames.CONFUSED)
    basic.show_leds("""
        . # . # .
        . # # # #
        # # # # #
        # # # # .
        . # . # .
        """)
    basic.show_leds("""
        . . # . #
        . # # # .
        # # # # .
        . # # # #
        # . # . .
        """)
input.on_gesture(Gesture.SHAKE, on_gesture_shake)

def on_button_pressed_a():
    music._play_default_background(music.built_in_playable_melody(Melodies.ENTERTAINER),
        music.PlaybackMode.IN_BACKGROUND)
    basic.show_string("Yum!")
    for index in range(4):
        basic.show_leds("""
            . # . # .
            # # # # #
            . # # # .
            # # # # #
            . # . # .
            """)
        basic.show_leds("""
            # . # . #
            . # # # .
            # # # # #
            . # # # .
            # . . . #
            """)
        basic.show_leds("""
            . # . # .
            # # # # #
            . # # # .
            # # # # #
            . # . # .
            """)
        basic.show_leds("""
            # . # . #
            . # # # .
            # # # # #
            . # # # .
            # . . . #
            """)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_ab():
    basic.show_icon(IconNames.DIAMOND)
    basic.show_icon(IconNames.SMALL_DIAMOND)
    basic.show_leds("""
        . . . # .
        . # . . #
        . . # . .
        # . . . #
        . # . # .
        """)
    basic.show_string("good night...")
input.on_button_pressed(Button.AB, on_button_pressed_ab)

def on_button_pressed_b():
    music.play(music.builtin_playable_sound_effect(soundExpression.giggle),
        music.PlaybackMode.LOOPING_IN_BACKGROUND)
    basic.show_icon(IconNames.HEART)
    basic.show_icon(IconNames.HEART)
    basic.show_leds("""
        . # . # .
        # # # # #
        . # # # .
        # # # # #
        . # . # .
        """)
    basic.show_leds("""
        # . # . #
        . # # # .
        # # # # #
        . # # # .
        # . . . #
        """)
    basic.show_leds("""
        . # . # .
        # # # # #
        . # # # .
        # # # # #
        . # . # .
        """)
    basic.show_leds("""
        # . # . #
        . # # # .
        # # # # #
        . # # # .
        # . . . #
        """)
    basic.show_string("pat pat")
input.on_button_pressed(Button.B, on_button_pressed_b)

basic.show_leds("""
    # . . . #
    . # # # .
    # # # # #
    . # # # .
    # . . . #
    """)