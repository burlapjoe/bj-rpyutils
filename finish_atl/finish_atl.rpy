# flip to False to turn off the plugin
define config.finish_interrupted_atl = True

init -100 python in _finish_atl:
    import math
    import renpy.atl as atl
    import renpy.config as settings
    from renpy.display.scenelists import SceneLists

    settings.finish_interrupted_atl = False

    def install(original):
        def transform_state(self, old, new, execution=False):
            result = original(self, old, new, execution)
            if execution or not settings.finish_interrupted_atl or old is None:
                return result

            source = old._target() if settings.take_state_from_target else old
            target = result._target() if settings.take_state_from_target else result
            if not isinstance(source, atl.ATLTransformBase) or source.done:
                return result
            if not isinstance(target, atl.ATLTransformBase) or target is source:
                return result

            block = source.get_block()

            if block is None:
                return result

            steps = block.statements

            # only run on sequential, finite interpolations
            if not all(isinstance(s, atl.Interpolation)
                   and math.isfinite(s.duration) for s in steps):
                return result

            # finish from the current tween
            index, tween = 0, None
            if source.atl_state:
                index, tween = source.atl_state[0], source.atl_state[-1]
            for step in steps[index:]:
                step.execute(target, step.duration, tween, [])
                tween = None
            return result

        return transform_state

    if not getattr(SceneLists.transform_state, "_finishes_atl", False):
        SceneLists.transform_state = install(SceneLists.transform_state)
        SceneLists.transform_state._finishes_atl = True

