class VisualMapper:
    """
    Converts abstract nodes into renderable primitives.
    """

    def __init__(self):

        self.palette = {
            "room": "cube",
            "entity": "sphere"
        }

    # =====================================================
    # MAP TO VISUAL FORM
    # =====================================================
    def map(self, scene_nodes):

        render_objects = []

        for node in scene_nodes:

            obj_type = self.palette.get(node["type"], "point")

            render_objects.append({
                "shape": obj_type,
                "id": node["id"],
                "data": node
            })

        return render_objects