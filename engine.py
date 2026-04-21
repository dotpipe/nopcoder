import math
import random

class Engine:
    def __init__(self):
        self.viewport = {"width": 900, "height": 600}

        self.world = {
            "rooms": {},
            "npcs": {},
            "entities": {},
            "room_index": {},
            "lights": [],
            "state": {
                "room_x": 0,
                "room_y": 0
            },
            "player": {
                "x": 200,
                "y": 200,
                "angle": 0
            }
        }

        self.plugins = []
        from event_bus import EventBus

        self.events = EventBus()

    # -------------------------
    # WORLD ACCESS
    # -------------------------

    def get_room(self, key):

        # ensure container exists
        if "rooms" not in self.world:
            self.world["rooms"] = {}

        # DEBUG (keep temporarily)
        print("BEFORE:", self.world["rooms"].keys())

        # generate if missing
        if key not in self.world["rooms"]:
            self.generate_room(*key)

        # DEBUG (verify generation worked)
        print("AFTER:", self.world["rooms"].keys())

        return self.world["rooms"][key]

    # -------------------------
    # ROOM GEN
    # -------------------------

    def generate_room(self, rx, ry):
        random.seed(f"{rx},{ry}")

        size = 12
        room = []

        for y in range(size):
            row = []
            for x in range(size):

                if x == 0 or y == 0 or x == size - 1 or y == size - 1:
                    row.append("1" if random.random() > 0.2 else "3")
                else:
                    row.append("0")

            room.append(row)

        key = (rx, ry)

        self.world["rooms"][key] = room
        self.world["room_index"][key] = []

        for i in range(3):
            npc_id = f"{rx}_{ry}_{i}"

            npc = {
                "id": npc_id,
                "name": random.choice(["Lena","Kai","Rex","Mira"]),
                "x": random.randint(100, 500),
                "y": random.randint(100, 500),
                "room": key,
                "memory": [],
                "relationships": {},
                "mood": random.uniform(-1, 1)
            }

            self.world["entities"][npc_id] = npc
            self.world["room_index"][key].append(npc_id)

        return room
    
    # -------------------------
    # RAYCAST (simple stable)
    # -------------------------

    def get_room_npcs(self, room_key):
        ids = self.world["room_index"].get(room_key, [])
        return [self.world["entities"][i] for i in ids]

    def raycast(self, screen, room, player, viewport):
        import math
        import pygame

        WIDTH = viewport["width"]
        HEIGHT = viewport["height"]

        FOV = math.pi / 3
        NUM_RAYS = 120
        TILE = 50
        MAX_DEPTH = 800

        zbuffer = []

        # sky / floor
        screen.fill((120, 180, 255))
        pygame.draw.rect(screen, (40, 40, 40), (0, HEIGHT//2, WIDTH, HEIGHT//2))

        ray_angle = player["angle"] - FOV / 2

        for ray in range(NUM_RAYS):

            sin_a = math.sin(ray_angle)
            cos_a = math.cos(ray_angle)

            hit_depth = MAX_DEPTH
            hit_tile = "1"

            for depth in range(1, MAX_DEPTH):

                x = player["x"] + cos_a * depth
                y = player["y"] + sin_a * depth

                tx = int(x // TILE)
                ty = int(y // TILE)

                if ty < 0 or ty >= len(room) or tx < 0 or tx >= len(room[0]):
                    break

                tile = room[ty][tx]

                if tile != "0":
                    hit_depth = depth
                    hit_tile = tile
                    break

            # fix fisheye
            hit_depth *= math.cos(player["angle"] - ray_angle)
            hit_depth = max(1, hit_depth)

            zbuffer.append(hit_depth)

            # wall height
            h = 5000 / hit_depth

            # -------------------------
            # BASE COLOR
            # -------------------------
            base_color = {
                "1": (180, 180, 180),
                "3": (210, 180, 120),
                "4": (140, 140, 140)
            }.get(hit_tile, (180, 180, 180))

            # -------------------------
            # DISTANCE SHADING
            # -------------------------
            dist_shade = 1 / (1 + hit_depth * 0.01)

            # -------------------------
            # LIGHTING (NEW CORE)
            # -------------------------
            light_value = 0.2  # ambient

            for light in self.world.get("lights", []):

                dx = light["x"] - (player["x"] + cos_a * hit_depth)
                dy = light["y"] - (player["y"] + sin_a * hit_depth)

                dist = math.hypot(dx, dy)

                if dist < light["radius"]:
                    # inverse falloff
                    intensity = light["intensity"] * (1 - dist / light["radius"])
                    light_value += intensity

            light_value = max(0.1, min(1.5, light_value))

            # -------------------------
            # FINAL COLOR
            # -------------------------
            color = (
                int(base_color[0] * dist_shade * light_value),
                int(base_color[1] * dist_shade * light_value),
                int(base_color[2] * dist_shade * light_value)
            )

            pygame.draw.rect(
                screen,
                color,
                (
                    ray * (WIDTH // NUM_RAYS),
                    HEIGHT//2 - h//2,
                    WIDTH // NUM_RAYS + 1,
                    h
                )
            )

            ray_angle += FOV / NUM_RAYS

        return zbuffer

    # -------------------------
    # RENDER
    # -------------------------

    def render(self, screen):
        viewport = self.viewport

        room_key = (
            self.world["state"]["room_x"],
            self.world["state"]["room_y"]
        )

        print("lights:", len(self.world.get("lights", [])))
    
        row = []
        room = self.get_room(room_key)
        row.append("0")
        zbuffer = self.raycast(
            screen,
            room,
            self.world["player"],
            viewport
        )

        for p in self.plugins:
            if hasattr(p, "render_sprites"):
                p.render_sprites(self, screen, zbuffer, viewport)

        for p in self.plugins:
            if hasattr(p, "render_ui"):
                p.render_ui(self, screen, viewport)
        light_map = self.compute_light_map(room)
        self.render_lighting(screen, light_map)
    # -------------------------
    # UPDATE LOOP
    # -------------------------

    def update(self):
        for p in self.plugins:
            if hasattr(p, "update"):
                p.update(self)

    def compute_light_map(self, room):
        import math

        TILE = 50
        MAX_DEPTH = 400
        LIGHT_RAYS = 120

        opacity = {
            "0": 0.0,
            "1": 1.0,
            "3": 0.4,
            "4": 0.1
        }

        light_map = []

        for light in self.world.get("lights", []):

            rays = []

            for i in range(LIGHT_RAYS):

                angle = (i / LIGHT_RAYS) * math.pi * 2
                power = light["intensity"]

                for depth in range(1, MAX_DEPTH, 5):

                    x = light["x"] + math.cos(angle) * depth
                    y = light["y"] + math.sin(angle) * depth

                    tx = int(x // TILE)
                    ty = int(y // TILE)

                    if ty < 0 or ty >= len(room) or tx < 0 or tx >= len(room[0]):
                        break

                    tile = room[ty][tx]

                    power *= (1 - opacity.get(tile, 0))

                    if power < 0.05:
                        break

                    rays.append((x, y, power, light["color"]))

            light_map.append(rays)

        return light_map
    
    def render_lighting(self, screen, light_map):

        import pygame

        WIDTH = self.viewport["width"]
        HEIGHT = self.viewport["height"]

        light_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

        # dark base (ambient darkness)
        light_surface.fill((0, 0, 0, 180))

        for rays in light_map:
            for x, y, power, color in rays:

                px = int(x)
                py = int(y)

                if 0 <= px < WIDTH and 0 <= py < HEIGHT:

                    glow = int(255 * power)

                    pygame.draw.circle(
                        light_surface,
                        (color[0], color[1], color[2], glow),
                        (px, py),
                        2
                    )

        screen.blit(light_surface, (0, 0), special_flags=pygame.BLEND_RGBA_SUB)