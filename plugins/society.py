import random
import math

class Plugin:

    def update(self, engine):

        room_key = (
            engine.world["state"]["room_x"],
            engine.world["state"]["room_y"]
        )

        npcs = engine.get_room_npcs(room_key)

        # movement + mood drift
        for n in npcs:
            n["x"] += random.uniform(-0.4, 0.4)
            n["y"] += random.uniform(-0.4, 0.4)
            n["mood"] += random.uniform(-0.01, 0.01)

        # interaction system
        if len(npcs) > 1 and random.random() < 0.05:

            a, b = random.sample(npcs, 2)

            dist = math.hypot(a["x"] - b["x"], a["y"] - b["y"])

            if dist < 120:

                # update relationship
                a["relationships"][b["id"]] = a["relationships"].get(b["id"], 0) + random.uniform(-1, 2)
                b["relationships"][a["id"]] = b["relationships"].get(a["id"], 0) + random.uniform(-1, 2)

                event = {
                    "type": "npc_interaction",
                    "a": a,
                    "b": b
                }

                engine.events.emit(event)

    def render_sprites(self, engine, screen, zbuffer, viewport):
        import pygame, math

        player = engine.world["player"]

        WIDTH = viewport["width"]
        HEIGHT = viewport["height"]

        room_key = (
            engine.world["state"]["room_x"],
            engine.world["state"]["room_y"]
        )

        npcs = engine.get_room_npcs(room_key)

        for n in npcs:

            dx = n["x"] - player["x"]
            dy = n["y"] - player["y"]

            dist = math.hypot(dx, dy)
            angle = math.atan2(dy, dx) - player["angle"]

            if abs(angle) > 1.2:
                continue

            screen_x = int((angle / (math.pi/3)) * WIDTH + WIDTH/2)

            ray_index = max(0, min(len(zbuffer)-1, screen_x // 7))

            if dist < zbuffer[ray_index]:

                size = int(5000 / (dist + 1))

                pygame.draw.circle(
                    screen,
                    (255, 255, 255),
                    (screen_x, HEIGHT//2),
                    max(2, size // 10)
                )