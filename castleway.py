import pygame
import math
import random
import sys
import subprocess
import threading
from collections import deque
from engine import Engine

# =====================================================
# CONFIG
# =====================================================

WIDTH, HEIGHT = 900, 600
FOV = math.pi / 3
NUM_RAYS = 120
TILE = 50
MAX_DEPTH = 800

# =====================================================
# STATE
# =====================================================

world_state = {
    "room_x": 0,
    "room_y": 0,
    "tick": 0,
}

rooms = {}
npcs = {}
chat_log = []

player = {
    "x": 200,
    "y": 200,
    "angle": 0
}

chat_input = ""

# AI queue (prevents thread chaos)
ai_queue = deque()
engine = Engine()
# =====================================================
# ROOM GEN
# =====================================================

WALL = "1"
FLOOR = "0"
TREE = "2"
DOOR = "3"
OPEN = "4"

def generate_room(rx, ry):
    random.seed(f"{rx},{ry}")
    size = 12
    room = []

    for y in range(size):
        row = ""
        for x in range(size):
            if x == 0 or y == 0 or x == size-1 or y == size-1:
                r = random.random()
                row += DOOR if r < 0.2 else WALL
            else:
                row += TREE if random.random() < 0.05 else FLOOR
        room.append(row)

    key = (rx, ry)
    npcs[key] = []

    for i in range(random.randint(2, 5)):
        npcs[key].append({
            "id": f"{rx}_{ry}_{i}",
            "name": random.choice(["Lena","Rex","Kai","Nora","Mira","Juno"]),
            "x": random.randint(100, 500),
            "y": random.randint(100, 500),
            "mood": random.uniform(-1, 1),
            "memory": [],
            "opinion": {},
            "persona": random.choice(["calm","curious","guarded","friendly"])
        })

    rooms[key] = room
    return room


def get_npcs():
    return npcs.get((world_state["room_x"], world_state["room_y"]), [])

# =====================================================
# TILE / COLLISION
# =====================================================

def tile_at(x, y, room):
    if y < 0 or y >= len(room) or x < 0 or x >= len(room[0]):
        return WALL
    return room[y][x]

def can_move(x, y, room):
    return tile_at(int(x//TILE), int(y//TILE), room) != WALL

# =====================================================
# SOCIETY SIM
# =====================================================

def update_npcs(npcs_list):
    for n in npcs_list:
        n["mood"] += random.uniform(-0.05, 0.05)
        n["mood"] = max(-5, min(5, n["mood"]))

def move_npcs(npcs_list):
    for n in npcs_list:
        n["x"] += random.uniform(-0.5, 0.5)
        n["y"] += random.uniform(-0.5, 0.5)

# =====================================================
# AI SYSTEM (SAFE QUEUE)
# =====================================================

def ai_worker():
    while True:
        if ai_queue:
            npc, prompt, cb = ai_queue.popleft()

            try:
                result = subprocess.run(
                    ["ollama", "run", "phi3:mini"],
                    input=prompt.encode(),
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    timeout=6
                )
                reply = result.stdout.decode(errors="ignore").strip()
            except:
                reply = "..."

            npc["memory"].append(prompt)
            npc["memory"].append(reply)

            cb(npc, reply)

threading.Thread(target=ai_worker, daemon=True).start()

def talk(npc, msg, cb):
    prompt = f"""
You are {npc['name']}.
Personality: {npc['persona']}
Memory: {npc['memory'][-4:]}

Player: {msg}
Reply in 1-2 sentences.
"""
    ai_queue.append((npc, prompt, cb))

# =====================================================
# CHAT
# =====================================================

def add_chat(msg):
    chat_log.append(msg)
    if len(chat_log) > 12:
        chat_log.pop(0)

def nearest_npc():
    best = None
    best_d = 9999
    for n in get_npcs():
        d = math.hypot(n["x"]-player["x"], n["y"]-player["y"])
        if d < best_d:
            best_d = d
            best = n
    return best if best_d < 120 else None

def handle_enter():
    global chat_input

    npc = nearest_npc()

    if chat_input.strip():
        add_chat("You: " + chat_input)

        if npc:
            def cb(n, r):
                add_chat(n["name"] + ": " + r)
            talk(npc, chat_input, cb)
        else:
            add_chat("...no one nearby")

    chat_input = ""

# =====================================================
# MOVEMENT
# =====================================================

def movement():
    keys = pygame.key.get_pressed()
    speed = 2.5

    if keys[pygame.K_LEFT]:
        engine.world["player"]["angle"] -= 0.04
    if keys[pygame.K_RIGHT]:
        engine.world["player"]["angle"] += 0.04

    player = engine.world["player"]

    dx = math.cos(player["angle"]) * speed * (keys[pygame.K_w] - keys[pygame.K_s])
    dy = math.sin(player["angle"]) * speed * (keys[pygame.K_w] - keys[pygame.K_s])

    room_key = (
        engine.world["state"]["room_x"],
        engine.world["state"]["room_y"]
    )

    room = engine.get_room(room_key)

    if can_move(player["x"] + dx, player["y"], room):
        player["x"] += dx

    if can_move(player["x"], player["y"] + dy, room):
        player["y"] += dy

# =====================================================
# RENDER (RAYCAST)
# =====================================================

def render(engine, screen):
    viewport = engine.viewport

    # -------------------------
    # GET CURRENT ROOM
    # -------------------------
    room_key = (
        engine.world["state"]["room_x"],
        engine.world["state"]["room_y"]
    )

    room = engine.get_room(room_key)

    # -------------------------
    # BASE CLEAR
    # -------------------------
    screen.fill((30, 30, 30))

    # -------------------------
    # RAYCAST (camera)
    # -------------------------
    zbuffer = engine.raycast(
        screen,
        room,
        engine.world["player"],
        viewport
    )

    # -------------------------
    # LIGHTING (secondary ray system)
    # -------------------------
    light_map = engine.compute_light_map(room)

    # -------------------------
    # SPRITES (NPCs, etc)
    # -------------------------
    for p in engine.plugins:
        if hasattr(p, "render_sprites"):
            p.render_sprites(engine, screen, zbuffer, viewport)

    # -------------------------
    # LIGHT OVERLAY (glow + darkness)
    # -------------------------
    engine.render_lighting(screen, light_map)

    # -------------------------
    # UI
    # -------------------------
    for p in engine.plugins:
        if hasattr(p, "render_ui"):
            p.render_ui(engine, screen, viewport)

# =====================================================
# NPC RENDER
# =====================================================

def draw_npcs(screen):
    for n in get_npcs():
        pygame.draw.circle(screen,(255,255,255),(int(n["x"]),int(n["y"])),5)

def compute_light_map(engine, room):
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

    for light in engine.world.get("lights", []):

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

def render_lighting(engine, screen, light_map):
    import pygame

    WIDTH = engine.viewport["width"]
    HEIGHT = engine.viewport["height"]

    light_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

    # ambient darkness
    light_surface.fill((0, 0, 0, 160))

    for rays in light_map:
        for x, y, power, color in rays:

            px = int(x)
            py = int(y)

            if 0 <= px < WIDTH and 0 <= py < HEIGHT:

                alpha = int(200 * power)

                pygame.draw.circle(
                    light_surface,
                    (color[0], color[1], color[2], alpha),
                    (px, py),
                    2
                )

    # subtract darkness = light appears
    screen.blit(light_surface, (0, 0), special_flags=pygame.BLEND_RGBA_SUB)
# =====================================================
# MAIN LOOP
# =====================================================

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    global chat_input

    running = True
    while running:
        room_key = (engine.world["state"]["room_x"], engine.world["state"]["room_y"])
        room = engine.get_room(room_key)

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False

            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_RETURN:
                    handle_enter()
                elif e.key == pygame.K_BACKSPACE:
                    chat_input = chat_input[:-1]
                else:
                    chat_input += e.unicode

        movement()
        update_npcs(get_npcs())
        move_npcs(get_npcs())

        z = render(screen, room)
        draw_npcs(screen)

        pygame.display.flip()
        clock.tick(60)

        world_state["tick"] += 1

    pygame.quit()

if __name__ == "__main__":
    main()