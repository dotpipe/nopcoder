import pygame
import math
import random
import json
import os


# =====================================================
# CONFIG
# =====================================================

WIDTH, HEIGHT = 900, 600
FOV = math.pi / 3
HALF_FOV = FOV / 2
NUM_RAYS = 180
MAX_DEPTH = 800
TILE = 50

ROOM_CACHE_FILE = "room_cache.json"


# =====================================================
# BASIC ROOM CACHE SYSTEM
# =====================================================

def load_cache():

    if os.path.exists(ROOM_CACHE_FILE):
        with open(ROOM_CACHE_FILE, "r") as f:
            return json.load(f)

    return {}


def save_cache(cache):

    with open(ROOM_CACHE_FILE, "w") as f:
        json.dump(cache, f)


# =====================================================
# DEFAULT ROOM GENERATION (FALLBACK)
# =====================================================

def generate_room(seed=0):

    random.seed(seed)

    size = 10

    room = []

    for y in range(size):

        row = ""

        for x in range(size):

            if x == 0 or y == 0 or x == size - 1 or y == size - 1:
                row += "1"
            else:
                row += "0"

        room.append(row)

    return room


# =====================================================
# LLM ROOM GENERATOR (SAFE MOCK / PLUG POINT)
# =====================================================

def llm_generate_room(room_id):

    """
    Replace this with Ollama call later.
    Must return valid grid map (list of strings)
    """

    # simulated variation
    base = generate_room(room_id)

    mutated = []

    for row in base:

        new_row = ""

        for c in row:

            if c == "1" and random.random() < 0.1:
                new_row += "0"
            else:
                new_row += c

        mutated.append(new_row)

    return mutated


# =====================================================
# WORLD SYSTEM
# =====================================================

class World:

    def __init__(self):

        self.cache = load_cache()
        self.current_id = 0
        self.rooms = {}

        self.player = {
            "x": 150,
            "y": 150,
            "angle": 0,
            "hp": 100
        }

        self.load_room(0)

    # ---------------------------------
    # GET OR GENERATE ROOM
    # ---------------------------------
    def load_room(self, room_id):

        key = str(room_id)

        if key in self.cache:
            room = self.cache[key]
        else:
            room = llm_generate_room(room_id)
            self.cache[key] = room
            save_cache(self.cache)

        self.rooms[room_id] = room
        self.current_id = room_id

    # ---------------------------------
    # GET CURRENT ROOM
    # ---------------------------------
    def room(self):

        return self.rooms[self.current_id]

    # ---------------------------------
    # CHECK EXIT CONDITION
    # ---------------------------------
    def at_exit(self):

        return self.player["x"] > 450


    # ---------------------------------
    # NEXT ROOM
    # ---------------------------------
    def next_room(self):

        self.load_room(self.current_id + 1)

        self.player["x"] = 100
        self.player["y"] = 100


# =====================================================
# RAYCAST ENGINE
# =====================================================

def cast_rays(screen, world):

    player = world.player
    grid = world.room()

    start_angle = player["angle"] - HALF_FOV

    for ray in range(NUM_RAYS):

        angle = start_angle + ray * (FOV / NUM_RAYS)

        sin_a = math.sin(angle)
        cos_a = math.cos(angle)

        for depth in range(1, MAX_DEPTH):

            x = player["x"] + cos_a * depth
            y = player["y"] + sin_a * depth

            mx = int(x / TILE)
            my = int(y / TILE)

            if my < 0 or mx < 0 or my >= len(grid) or mx >= len(grid[0]):
                break

            if grid[my][mx] == "1":

                depth *= math.cos(player["angle"] - angle)

                wall_height = 5000 / (depth + 0.0001)

                shade = max(30, 255 / (1 + depth * 0.02))

                color = (
                    shade,
                    shade * 0.8,
                    shade * 0.6
                )

                pygame.draw.rect(
                    screen,
                    color,
                    (
                        ray * (WIDTH // NUM_RAYS),
                        HEIGHT // 2 - wall_height // 2,
                        WIDTH // NUM_RAYS + 1,
                        wall_height
                    )
                )

                break


# =====================================================
# INPUT + MOVEMENT
# =====================================================

def handle_input(world):

    keys = pygame.key.get_pressed()
    p = world.player

    speed = 2.5
    rot = 0.04

    if keys[pygame.K_w]:
        p["x"] += math.cos(p["angle"]) * speed
        p["y"] += math.sin(p["angle"]) * speed

    if keys[pygame.K_s]:
        p["x"] -= math.cos(p["angle"]) * speed
        p["y"] -= math.sin(p["angle"]) * speed

    if keys[pygame.K_a]:
        p["angle"] -= rot

    if keys[pygame.K_d]:
        p["angle"] += rot


# =====================================================
# MAIN LOOP
# =====================================================

def main():

    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    world = World()

    running = True

    while running:

        screen.fill((0, 0, 0))

        # ceiling / floor
        pygame.draw.rect(screen, (25, 25, 40), (0, 0, WIDTH, HEIGHT // 2))
        pygame.draw.rect(screen, (15, 15, 15), (0, HEIGHT // 2, WIDTH, HEIGHT))

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_SPACE:
                    print("shoot (placeholder ray)")

        handle_input(world)

        # EXIT LOGIC
        if world.at_exit():
            world.next_room()

        cast_rays(screen, world)

        # HUD
        font = pygame.font.SysFont(None, 24)
        hud = font.render(f"ROOM: {world.current_id} HP:{world.player['hp']}", True, (255, 255, 255))
        screen.blit(hud, (10, 10))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()