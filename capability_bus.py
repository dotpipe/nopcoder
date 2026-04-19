class CapabilityBus:
    """
    Routes system outputs into:
    - visual rendering
    - animation frames
    - plugin execution hooks
    """

    def __init__(self):

        self.renderers = []
        self.plugins = []

        # NEW: AI renderer
        self.ai_renderer = None

    def register_ai_renderer(self, renderer):
        self.ai_renderer = renderer
    # -----------------------------
    # REGISTER SYSTEMS
    # -----------------------------
    def register_renderer(self, renderer):
        self.renderers.append(renderer)

    def register_plugin(self, plugin):
        self.plugins.append(plugin)

    # -----------------------------
    # VISUAL OUTPUT
    # -----------------------------
    def emit_scene(self, scene):

        # 1. traditional renderers (console / web / etc.)
        for r in self.renderers:
            r.render(scene)

        # 2. AI rendering layer
        if self.ai_renderer:

            prompt = self.ai_renderer.render_image_prompt(scene)

            print("\n🎨 AI IMAGE PROMPT:\n")
            print(prompt)

    # -----------------------------
    # PLUGIN HOOK
    # -----------------------------
    def emit_plugin_event(self, event):

        for p in self.plugins:
            p.handle(event)