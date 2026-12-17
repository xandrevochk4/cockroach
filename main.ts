input.onGesture(Gesture.Shake, function () {
    music.play(music.createSoundExpression(
    WaveShape.Sine,
    5000,
    0,
    255,
    0,
    500,
    SoundExpressionEffect.None,
    InterpolationCurve.Linear
    ), music.PlaybackMode.LoopingInBackground)
    basic.showIcon(IconNames.Sad)
    basic.showIcon(IconNames.Confused)
    basic.showLeds(`
        . # . # .
        . # # # #
        # # # # #
        # # # # .
        . # . # .
        `)
    basic.showLeds(`
        . . # . #
        . # # # .
        # # # # .
        . # # # #
        # . # . .
        `)
})
input.onButtonPressed(Button.A, function () {
    music._playDefaultBackground(music.builtInPlayableMelody(Melodies.Entertainer), music.PlaybackMode.InBackground)
    basic.showString("Yum!")
    for (let index = 0; index < 4; index++) {
        basic.showLeds(`
            . # . # .
            # # # # #
            . # # # .
            # # # # #
            . # . # .
            `)
        basic.showLeds(`
            # . # . #
            . # # # .
            # # # # #
            . # # # .
            # . . . #
            `)
        basic.showLeds(`
            . # . # .
            # # # # #
            . # # # .
            # # # # #
            . # . # .
            `)
        basic.showLeds(`
            # . # . #
            . # # # .
            # # # # #
            . # # # .
            # . . . #
            `)
    }
})
input.onButtonPressed(Button.AB, function () {
    basic.showIcon(IconNames.Diamond)
    basic.showIcon(IconNames.SmallDiamond)
    basic.showLeds(`
        . . . # .
        . # . . #
        . . # . .
        # . . . #
        . # . # .
        `)
    basic.showString("good night...")
})
input.onButtonPressed(Button.B, function () {
    music.play(music.builtinPlayableSoundEffect(soundExpression.giggle), music.PlaybackMode.LoopingInBackground)
    basic.showIcon(IconNames.Heart)
    basic.showIcon(IconNames.Heart)
    basic.showLeds(`
        . # . # .
        # # # # #
        . # # # .
        # # # # #
        . # . # .
        `)
    basic.showLeds(`
        # . # . #
        . # # # .
        # # # # #
        . # # # .
        # . . . #
        `)
    basic.showLeds(`
        . # . # .
        # # # # #
        . # # # .
        # # # # #
        . # . # .
        `)
    basic.showLeds(`
        # . # . #
        . # # # .
        # # # # #
        . # # # .
        # . . . #
        `)
    basic.showString("pat pat")
})
basic.showLeds(`
    # . . . #
    . # # # .
    # # # # #
    . # # # .
    # . . . #
    `)
