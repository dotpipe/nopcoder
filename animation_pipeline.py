class AnimationPipeline:
    """
    Turns world evolution into frame sequences.
    """

    def __init__(self, renderer):

        self.renderer = renderer

    # =====================================================
    # GENERATE FRAMES
    # =====================================================
    def generate_frames(self, world_snapshots):

        frames = []

        for i, scene in enumerate(world_snapshots):

            result = self.renderer.render_image_prompt(scene)

            frames.append(result)

        return frames