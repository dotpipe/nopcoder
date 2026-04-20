import pygame
import math
import random
import subprocess

# =====================================================
# CONFIG
# =====================================================

WIDTH, HEIGHT = 900, 600
FOV = math.pi / 3
NUM_RAYS = 160
TILE = 50
MAX_DEPTH = 400

# =====================================================
# WORLD
# =====================================================

world = [
    [1,1,1,1,1,1,1,1,1,1,1,1],
    [1,6,6,6,6,6,6,6,6,6,6,1],
    [1,6,6,2,6,6,6,3,6,6,6,1],
    [1,6,6,6,6,6,6,6,6,6,6,1],
    [1,6,6,6,6,6,6,6,6,6,6,1],
    [1,6,6,6,6,6,6,6,6,6,6,1],
    [1,1,1,1,1,1,1,1,1,1,1,1],
]

# =====================================================
# PLAYER
# =====================================================

player = {"x": 200, "y": 200, "angle": 0}

# =====================================================
# NPCS
# =====================================================

npcs = [
    {"id": 1, "name": "Lena", "gender": "girl", "x": 250, "y": 250, "memory": [], "opinion": {}},
    {"id": 2, "name": "Mira", "gender": "girl", "x": 350, "y": 250, "memory": [], "opinion": {}},
    {"id": 3, "name": "Rex",  "gender": "boy",  "x": 250, "y": 350, "memory": [], "opinion": {}},
    {"id": 4, "name": "Kai",  "gender": "boy",  "x": 350, "y": 350, "memory": [], "opinion": {}},
]

# =====================================================
# COLLISION
# =====================================================

def tile_at(x, y):
    return world[int(y // TILE)][int(x // TILE)]

def can_move(x, y):
    return tile_at(x, y) != 1

# =====================================================
# RAYCAST
# =====================================================

def cast_ray(px, py, angle):

    sin_a = math.sin(angle)
    cos_a = math.cos(angle)

    for depth in range(1, MAX_DEPTH, 2):

        x = px + cos_a * depth
        y = py + sin_a * depth

        tile_x = int(x // TILE)
        tile_y = int(y // TILE)

        if tile_y < 0 or tile_y >= len(world):
            return depth, 1
        if tile_x < 0 or tile_x >= len(world[0]):
            return depth, 1

        tile = world[tile_y][tile_x]

        if tile != 6:
            return depth, tile

    return MAX_DEPTH, 1

# =====================================================
# RENDER WALLS
# =====================================================

def render(screen):

    zbuffer = []

    screen.fill((135, 200, 255))
    pygame.draw.rect(screen, (60,60,60), (0, HEIGHT//2, WIDTH, HEIGHT//2))

    start_angle = player["angle"] - FOV / 2
    ray_angle = start_angle

    for ray in range(NUM_RAYS):

        depth, tile = cast_ray(player["x"], player["y"], ray_angle)

        depth *= math.cos(player["angle"] - ray_angle)
        if depth < 1:
            depth = 1

        zbuffer.append(depth)

        wall_height = 30000 / depth

        COLORS = {
            1: (200,200,200),
            2: (40,160,40),
            3: (120,120,120)
        }

        base = COLORS.get(tile, (200,200,200))
        shade = 1 / (1 + depth * 0.02)

        color = (
            base[0] * shade,
            base[1] * shade,
            base[2] * shade
        )

        pygame.draw.rect(
            screen,
            color,
            (
                ray * (WIDTH // NUM_RAYS),
                HEIGHT//2 - wall_height//2,
                WIDTH // NUM_RAYS + 1,
                wall_height
            )
        )

        ray_angle += FOV / NUM_RAYS

    return zbuffer

# =====================================================
# NPC SPRITES (3D)
# =====================================================

def draw_npcs_3d(screen, zbuffer):

    sprites = []

    for n in npcs:

        dx = n["x"] - player["x"]
        dy = n["y"] - player["y"]

        dist = math.hypot(dx, dy)

        angle = math.atan2(dy, dx)
        rel_angle = angle - player["angle"]

        while rel_angle > math.pi:
            rel_angle -= 2 * math.pi
        while rel_angle < -math.pi:
            rel_angle += 2 * math.pi

        if abs(rel_angle) < FOV / 2:

            screen_x = (rel_angle + FOV/2) / FOV * WIDTH
            size = 3000 / (dist + 0.0001)

            sprites.append((dist, screen_x, size, n))

    sprites.sort(reverse=True, key=lambda x: x[0])

    for dist, sx, size, n in sprites:

        col = int(sx // (WIDTH / NUM_RAYS))

        if 0 <= col < len(zbuffer):
            if dist > zbuffer[col]:
                continue  # hidden behind wall

        y = HEIGHT // 2 - size // 2

        color = (255,100,100) if n["gender"] == "girl" else (100,150,255)

        pygame.draw.rect(
            screen,
            color,
            (sx - size//2, y, size, size)
        )

# =====================================================
# LLM
# =====================================================

def llm(prompt):
    try:
        r = subprocess.run(
            ["ollama", "run", "codegemma:7b"],
            input=prompt.encode(),
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            timeout=2
        )
        return r.stdout.decode().strip()
    except:
        return "..."

# =====================================================
# SOCIAL SYSTEM
# =====================================================

def process_rumor(speaker, text):

    for n in npcs:
        if n["id"] == speaker["id"]:
            continue

        if n["name"].lower() in text.lower():
            n["opinion"].setdefault(speaker["id"], 0)
            n["opinion"][speaker["id"]] -= 1

def npc_converse(a, b):

    prompt = f"""
You are {a['name']}.
Say one short sentence to {b['name']}.
Sometimes mention someone else.
"""

    reply = llm(prompt)

    a["memory"].append(reply)
    process_rumor(a, reply)

def social_tick():

    for _ in range(2):
        a, b = random.sample(npcs, 2)
        if random.random() < 0.3:
            npc_converse(a, b)

# =====================================================
# CONFLICT
# =====================================================

def update_conflict():

    for i, a in enumerate(npcs):
        for b in npcs[i+1:]:

            if a["gender"] != b["gender"]:
                continue

            a_op = a["opinion"].get(b["id"], 0)
            b_op = b["opinion"].get(a["id"], 0)

            hostility = -(a_op + b_op)

            if hostility > 3:

                dx = b["x"] - a["x"]
                dy = b["y"] - a["y"]

                dist = max(1, math.hypot(dx, dy))

                a["x"] += dx/dist * 0.5
                a["y"] += dy/dist * 0.5

                b["x"] -= dx/dist * 0.5
                b["y"] -= dy/dist * 0.5

                if dist < 15:
                    print(f"{a['name']} fought {b['name']}")
                    a["opinion"][b["id"]] = 0
                    b["opinion"][a["id"]] = 0

# =====================================================
# MAIN
# =====================================================

def main():

    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    tick = 0
    running = True

    while running:

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()

        speed = 4

        forward = keys[pygame.K_w] - keys[pygame.K_s]
        strafe = keys[pygame.K_d] - keys[pygame.K_a]

        nx = player["x"] + math.cos(player["angle"]) * speed * forward
        ny = player["y"] + math.sin(player["angle"]) * speed * forward

        if can_move(nx, player["y"]): player["x"] = nx
        if can_move(player["x"], ny): player["y"] = ny

        nx = player["x"] + math.cos(player["angle"]+math.pi/2)*speed*strafe
        ny = player["y"] + math.sin(player["angle"]+math.pi/2)*speed*strafe

        if can_move(nx, player["y"]): player["x"] = nx
        if can_move(player["x"], ny): player["y"] = ny

        player["angle"] += (keys[pygame.K_d]-keys[pygame.K_a]) * 0.03

        if tick % 120 == 0:
            social_tick()

        update_conflict()

        zbuffer = render(screen)
        draw_npcs_3d(screen, zbuffer)

        pygame.display.flip()
        clock.tick(60)

        tick += 1

    pygame.quit()

if __name__ == "__main__":
    main()