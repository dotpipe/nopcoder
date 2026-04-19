import time
import os


class FrameRenderer:
    """
    Renders FrameStore data into a live terminal visualization.
    Lightweight debug + animation layer.
    """

    def __init__(self, frame_store):

        self.frame_store = frame_store

    # =====================================================
    # LIVE PLAYBACK
    # =====================================================
    def play(self, delay=0.1, clear=True):

        for frame in self.frame_store.replay():

            if clear:
                os.system("cls" if os.name == "nt" else "clear")

            self._render_frame(frame)

            time.sleep(delay)

    # =====================================================
    # FRAME RENDERER
    # =====================================================
    def _render_frame(self, frame):

        print(f"STEP: {frame.get('step')}")

        world = frame.get("world", {})

        print("\nWORLD STATE:")
        print(world)

        agents = frame.get("agents", {})

        print("\nAGENTS:")

        for name, state in agents.items():
            print(f"- {name}: {state}")