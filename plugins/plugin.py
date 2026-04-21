import random
import math
import pygame

class Plugin:
    def __init__(self):
        self.WIDTH = 900
        self.HEIGHT = 600

    def on_load(self, engine):
        self.engine = engine

    def render_world(self, engine, screen, viewport):
        import math

        player = engine.world["player"]
        room = engine.world["rooms"][(0,0)]

        self.WIDTH = viewport["width"]
        FOV = math.pi / 3
        NUM_RAYS = 120

        zbuffer = []

        ray_angle = player["angle"] - FOV/2

        for ray in range(NUM_RAYS):
            for depth in range(1, 800):

                x = player["x"] + math.cos(ray_angle) * depth
                y = player["y"] + math.sin(ray_angle) * depth

                tx = int(x // 50)
                ty = int(y // 50)

                if room[ty][tx] != "0":
                    zbuffer.append(depth)
                    break

            ray_angle += FOV / NUM_RAYS

        engine.state["zbuffer"] = zbuffer

    def update(self, engine):
        for npc in engine.world["npcs"].get((0,0), []):
            npc["x"] += random.uniform(-0.5, 0.5)
            npc["y"] += random.uniform(-0.5, 0.5)

    def render_sprites(self, engine, screen, zbuffer):

        player = engine.world["player"]
        npcs = engine.world["npcs"].get((0,0), [])

        for npc in npcs:

            dx = npc["x"] - player["x"]
            dy = npc["y"] - player["y"]

            dist = (dx*dx + dy*dy) ** 0.5
            angle = math.atan2(dy, dx) - player["angle"]

            if abs(angle) > 1.0:
                continue

            screen_x = int((angle / (math.pi/3)) * self.WIDTH + self.WIDTH/2)

            ray_index = max(0, min(len(zbuffer)-1, screen_x // (self.WIDTH // len(zbuffer))))

            if dist < zbuffer[ray_index]:

                size = int(5000 / (dist + 1))

                pygame.draw.circle(
                    screen,
                    (255,255,255),
                    (screen_x, self.HEIGHT//2),
                    max(2, size // 10)
                )