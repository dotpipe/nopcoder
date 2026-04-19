class SceneExporter:
    """
    Converts WorldModelIR state into renderable scene graphs.
    """

    def export(self, world_snapshot):

        scene = {
            "objects": [],
            "time": world_snapshot.get("time", 0)
        }

        for name, obj in world_snapshot.get("objects", {}).items():

            scene["objects"].append({
                "id": name,
                "position": obj.get("position", [0, 0, 0]),
                "velocity": obj.get("velocity", [0, 0, 0]),
                "mass": obj.get("mass", 1.0)
            })

        return scene
    
class ConsoleRenderer:
    """
    Lightweight debug visualization layer.
    """

    def render(self, scene):

        print("\n--- SCENE ---")
        print(f"TIME: {scene['time']}")

        for obj in scene["objects"]:
            print(
                f"{obj['id']}: pos={obj['position']} vel={obj['velocity']}"
            )