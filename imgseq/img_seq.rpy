init python:
    class ImgSeq:
        def __init__(self, seq, name=None, frame_time=0.041666, hold=True, behind=[], loop=False, zorder=0, predict=False):
            self.seq = seq
            self.dt = frame_time
            self.hold = hold
            self.behind = behind
            self.loop = loop
            self.zorder = zorder
            self.displayable = self._create_animation_displayable()
            self.name = name

            if self.name:
                self.tag = self.name
                self._register_image()
            else:
                self.tag = "anim_" + str(id(self))

            if predict:
                self.start_predict()

        def __setstate__(self, state):
            self.__dict__.update(state)
            if not hasattr(self, 'name'):
                self.name = None
            self._register_image()

        def _register_image(self):
            if self.name:
                tag_tuple = tuple(self.name.split())
                renpy.display.image.images[tag_tuple] = self.displayable

        def _unregister_image(self):
            if self.name:
                tag_tuple = tuple(self.name.split())
                if tag_tuple in renpy.display.image.images:
                    del renpy.display.image.images[tag_tuple]

        def _create_animation_displayable(self):
            frames = []
            for frame in self.seq:
                frames.extend([renpy.displayable(frame), self.dt])
            
            if not frames:
                return Null()

            if self.loop:
                anim = Animation(*frames)
                return Fixed(
                    Transform(anim),
                    xysize=(config.screen_width, config.screen_height)
                )
            else:
                if not self.hold:
                    frames.extend([Null(), self.dt])

                if len(frames) > 2:
                    frames[-1] = 365.25 * 86400.0  # One year
                
                anim = Animation(*frames)
                return Fixed(
                    Transform(anim),
                    xysize=(config.screen_width, config.screen_height)
                )

        def play(self):
            """
            Starts playing the animation
            """
            self.hide()  # Stop any existing animation

            self.displayable = self._create_animation_displayable()

            if self.name:
                self.tag = self.name
                self._register_image()
            else:
                self.tag = "anim_" + str(id(self))

            renpy.show(self.tag, what=self.displayable, behind=self.behind, zorder=self.zorder)

        def hide(self):
            """
            Removes the animation from the scene
            """
            if hasattr(self, 'tag'):
                renpy.hide(self.tag)
                del self.tag

        def start_predict(self):
            """
            Tells Ren'Py to expect all the frames of the animation. **IMPORTANT**: If you call this, you must call `stop_predict()` or `cleanup()` when you're done with the animation, to avoid potential performance issues
            """
            for img in self.seq:
                renpy.start_predict(img)
        
        def stop_predict(self):
            """
            Tells Ren'Py to stop expecting all the frames of the animation. This, or `cleanup()`, should be called when you're done with the animation and one of the following is true:

            - The animation was initialized with `predict=True`
            - You called `start_predict()`
            """
            for img in self.seq:
                renpy.stop_predict(img)
        
        def cleanup(self):
            """
            Removes the animation from the scene, and tells Ren'Py to stop expecting all the frames of the animation
            """
            self.hide()
            self._unregister_image()
            for img in self.seq:
                renpy.stop_predict(img)
