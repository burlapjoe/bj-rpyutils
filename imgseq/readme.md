# 🐎 Simple Ren'Py Image Sequences

This is a super simple utility for displaying an image sequence as an animation in Ren'Py. Doesn't reinvent anything not already in the engine, but it does provide a pretty nice interface for doing so. Feel free to drop it in your own project, modify it to your needs, or whatever you like. 

No attribution necessary, but if you use it feel free to let me know, I'd love to play your game

You can find an example below. All you need is a list of your frames in order. If you need to refer to the animation with `show`/`hide` statements, ATL, etc., provide a `name` so it's registered as an image.

## Installation

You can download `img_seq.rpy` and drop it in your project folder, or simply copy the code in from that file anywhere into your project. Make sure the class is in an `init python:` block.

## Usage

```rpy
eileen "This is a Ren'Py file"

$ sequence = ["frame0001", "frame0002", "frame0003"]

$ my_animation = ImgSeq(seq=sequence, name="ball_bounce")

eileen "Watch this ball {i}bounce"

$ my_animation.play()

eileen "When you provide a `name` in the ImgSeq(), you can use your animation as you would any other image. Since we named it 'ball_bounce', we can do:"

show eileen_house behind ball_bounce

show ball_bounce:
    ease 1 alpha 0

eileen "Remember to clean up after yourself when you don't need the animation anymore"

$ my_animation.cleanup()
```

### Other configuration

#### Frame time

By default, the animation runs at ~24fps (0.041666 seconds per frame). Adjust this with the `frame_time` parameter:

```rpy
$ my_animation = ImgSeq(seq=sequence, frame_time=0.05)
```

#### Hold

By default, the animation holds on the last frame. Adjust this with the `hold` parameter:

```rpy
$ my_animation = ImgSeq(seq=sequence, hold=False)
```

#### Behind

You can provide a `['list']` of images for the animation to appear behind with the `behind` parameter:

```rpy
$ my_animation = ImgSeq(seq=sequence, behind=["eileen_house"])
```

#### Z-order

```rpy
$ my_animation = ImgSeq(seq=sequence, zorder=1)
```

#### Loop

By default, the animation will play once and then stop. Adjust this with the `loop` parameter:

```rpy
$ my_animation = ImgSeq(seq=sequence, loop=True)
```

#### Frame Prediction

The utility can tell Ren'Py to expect all the frames of your animation at once (via [`renpy.start_predict`](https://www.renpy.org/doc/html/displaying_images.html#renpy.start_predict)), which may improve animation smoothness in certain cases. This is off by default, and for shorter animations it's largely unnecessary. If your animation is longer and/or you notice performance issues, you can configure your animation to start predicting the frames early.

> ⚠️ ***IMPORTANT***: If you use this, the images are NOT automatically removed from Ren'Py's prediction list, not even when the animation is hidden. You must call `cleanup()` or `stop_predict()` when you're done with the animation. Ren'Py will handle a lot, but leaving very many images in the prediction list may risk performance issues.
>
> To be clear, this is only necessary when you're using `predict=True` or have manually started prediction with `animation.start_predict()`.

##### Turning prediction on
This will add all the frames to the prediction list immediately upon initialization. 
```rpy
$ my_animation = ImgSeq(seq=sequence, predict=True)
```

Or, to add them manually:

```rpy
$ my_animation.start_predict()
```

Then to clean up:

```rpy
$ my_animation.stop_predict()

# or

$ my_animation.cleanup()
```