import pygame
import math
import random
import threading
import requests

# =====================================================
# CONFIG
# =====================================================

WIDTH, HEIGHT = 900, 600
FOV = math.pi / 3
NUM_RAYS = 80
TILE = 50
MAX_DEPTH = 400

# =====================================================
# WORLD
# =====================================================

chat_scroll = 0
rooms = {}
room_npcs = {}
current_room = (0, 0)

# =====================================================
# PLAYER
# =====================================================

player = {"x": 200, "y": 200, "angle": 0}

# =====================================================
# CHAT SYSTEM
# =====================================================

chat_log = []
MAX_CHAT_LINES = 6
chat_input = ""
typing = False

def add_chat(msg):
    global chat_scroll

    chat_log.append(msg)

    if len(chat_log) > 200:
        chat_log.pop(0)

    # auto-scroll to bottom
    chat_scroll = 999999

# =====================================================
# NPC SYSTEM
# =====================================================

NPC_NAMES = [
    "Lena", "Mira", "Rex", "Kai", "Nova", "Aria", "Juno", "Soren", "Talia", "Ezra",
    "Mason", "Iris", "Luca", "Nina", "Orin", "Vera", "Silas", "Ari", "Kira", "Dante",
    "Elena", "Bram", "Zoe", "Jasper", "Lila", "Rowan", "Faye", "Theo", "Sage", "Nico",
    "Mara", "Axel", "Freya", "Eli", "Cora", "Leo", "Nyx", "Alina", "Hugo", "Mila",
    "Rune", "Esme", "Jax", "Rhea", "Noel", "Vito", "Lyra", "Ash", "Briar", "Kian",
    "Selene", "Troy", "Indra", "Pax", "Yara", "Cass", "Orion", "Lennox", "Skye", "Ivo",
    "Ayla", "Bodhi", "Zara", "Ember", "Dax", "Sienna", "Cai", "Lior", "Riven", "Tove",
    "Nox", "Eira", "Kael", "Maven", "Rio", "Suri", "Vale", "Nyra", "Quin", "Rey",
    "Aster", "Zephyr", "Lux", "Onyx", "Elio", "Vega", "Arlo", "Neve", "Cleo", "Jett",
    "Isla", "Rumi", "Sol", "Atlas", "Wren", "Kade", "Lumi", "Nylo", "Sable", "Evren",
    "Thorne", "Lark", "Ziven", "Moss", "Aven", "Noa", "Rook", "Vail", "Kova", "Elowen",
    "Bran", "Ione", "Tal", "Eden", "Rai", "Nerys", "Bex", "Cyra"
]

def create_npc(rx, ry, i):

    random.seed(hash((rx, ry, i)))

    return {
        "name": random.choice(NPC_NAMES),
        "gender": random.choice(["girl","boy"]),
        "x": random.randint(2, 13) * TILE,
        "y": random.randint(2, 13) * TILE,
        "memory": [],
        "persona": random.choice(["friendly","calm","curious","suspicious"])
    }

def get_npcs():
    return room_npcs.get(current_room, [])

def nearest_npc():

    best = None
    best_d = 9999

    for n in get_npcs():

        d = math.hypot(n["x"] - player["x"], n["y"] - player["y"])

        if d < best_d:
            best_d = d
            best = n

    if best and best_d < 150:
        return best

    return None

# =====================================================
# LLM ASYNC CHAT (OLLAMA)
# =====================================================

def talk_async(npc, msg, callback):

    def run():

        prompt = f"""
You are {npc['name']}.
Personality: {npc['persona']}
Reply in one short sentence.

Memory:
{" ".join(npc["memory"][-4:])}

Player: {msg}
"""

        try:
            r = requests.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "phi3:mini",
                    "prompt": prompt,
                    "stream": False
                },
                timeout=20
            )

            reply = r.json().get("response", "").strip()

            if not reply:
                reply = "..."

        except:
            reply = "..."

        npc["memory"].append("P:" + msg)
        npc["memory"].append("N:" + reply)

        callback(reply)

    threading.Thread(target=run, daemon=True).start()

# =====================================================
# ROOM GENERATION
# =====================================================

def generate_room(rx, ry):

    if (rx, ry) in rooms:
        return

    size = 16
    grid = []

    random.seed(hash((rx, ry)))

    for y in range(size):
        row = []
        for x in range(size):

            if x == 0 or y == 0 or x == size-1 or y == size-1:
                row.append(1)
            else:
                if random.random() < 0.15:
                    row.append(1)
                else:
                    row.append(6)

        grid.append(row)

    grid[8][15] = 7  # forward
    grid[8][0] = 8   # back

    rooms[(rx, ry)] = grid

    room_npcs[(rx, ry)] = [create_npc(rx, ry, i) for i in range(3)]

def get_room():
    if current_room not in rooms:
        generate_room(*current_room)
    return rooms[current_room]

# =====================================================
# COLLISION
# =====================================================

def tile_at(x, y, room):

    if y < 0 or y >= len(room) or x < 0 or x >= len(room[0]):
        return 1

    return room[int(y)][int(x)]

def can_move(x, y, room):
    return tile_at(x//TILE, y//TILE, room) != 1

# =====================================================
# RAYCAST
# =====================================================

def cast_ray(px, py, angle, room):

    sin_a = math.sin(angle)
    cos_a = math.cos(angle)

    for depth in range(1, MAX_DEPTH):

        x = px + cos_a * depth
        y = py + sin_a * depth

        tx = int(x // TILE)
        ty = int(y // TILE)

        if ty < 0 or ty >= len(room) or tx < 0 or tx >= len(room[0]):
            return depth, 1

        if room[ty][tx] == 1:
            return depth, 1

    return MAX_DEPTH, 1

# =====================================================
# RENDER
# =====================================================

def render(screen, room):

    zbuffer = []

    screen.fill((135,200,255))
    pygame.draw.rect(screen, (60,60,60), (0, HEIGHT//2, WIDTH, HEIGHT//2))

    ray_angle = player["angle"] - FOV/2

    for ray in range(NUM_RAYS):

        depth, tile = cast_ray(player["x"], player["y"], ray_angle, room)

        depth *= math.cos(player["angle"] - ray_angle)
        depth = max(1, depth)

        zbuffer.append(depth)

        wall_height = 30000 / depth

        colors = {
            1: (200,200,200),  # wall
            2: (40,160,40),    # tree
            3: (120,120,120),  # rock
            7: (255,200,50),   # door forward
            8: (255,120,50)    # door back
        }

        base = colors.get(tile, (200,200,200))

        shade = 1 / (1 + depth * 0.02)

        color = (
            int(base[0] * shade),
            int(base[1] * shade),
            int(base[2] * shade)
        )

        pygame.draw.rect(
            screen,
            color,
            (
                ray * (WIDTH//NUM_RAYS),
                HEIGHT//2 - wall_height//2,
                WIDTH//NUM_RAYS + 1,
                wall_height
            )
        )

        ray_angle += FOV / NUM_RAYS

    return zbuffer

# =====================================================
# DRAW NPCS
# =====================================================

def draw_npcs(screen, zbuffer):

    for n in get_npcs():

        dx = n["x"] - player["x"]
        dy = n["y"] - player["y"]

        dist = math.hypot(dx, dy)

        angle = math.atan2(dy, dx)
        rel = angle - player["angle"]

        while rel > math.pi: rel -= 2*math.pi
        while rel < -math.pi: rel += 2*math.pi

        if abs(rel) < FOV/2:

            sx = (rel + FOV/2)/FOV * WIDTH
            size = 2000 / (dist + 0.1)

            col = int((sx / WIDTH) * NUM_RAYS)

            if 0 <= col < len(zbuffer):
                if dist > zbuffer[col]:
                    continue

            color = (255,100,100) if n["gender"]=="girl" else (100,150,255)

            pygame.draw.rect(
                screen,
                color,
                (sx - size//2, HEIGHT//2 - size//2, size, size)
            )

# =====================================================
# CHAT UI
# =====================================================

def draw_chat(screen, font):

    global chat_scroll

    box_h = 160
    y0 = HEIGHT - box_h

    pygame.draw.rect(screen, (10,10,10), (0,y0,WIDTH,box_h))

    # --- build ALL wrapped lines ---
    all_lines = []

    for line in chat_log:
        wrapped = wrap_text(line, font, WIDTH - 20)
        all_lines.extend(wrapped)

    line_h = 18
    total_height = len(all_lines) * line_h

    # clamp scroll
    max_scroll = max(0, total_height - (box_h - 40))
    chat_scroll = max(0, min(chat_scroll, max_scroll))

    # starting draw position
    start_y = y0 + 10 - chat_scroll

    # draw visible lines only
    for i, line in enumerate(all_lines):
        y = start_y + i * line_h

        if y < y0 or y > HEIGHT - 40:
            continue

        txt = font.render(line, True, (220,220,220))
        screen.blit(txt, (10, y))

    # --- input line ---
    if typing:
        prompt = "> " + chat_input + "_"
        col = (255,255,100)
    else:
        prompt = "[Press ENTER to talk]"
        col = (140,140,140)

    txt = font.render(prompt, True, col)
    screen.blit(txt, (10, HEIGHT - 25))

# =====================================================
# ROOM EXIT
# =====================================================

def check_exit(room):

    global current_room

    x = int(player["x"] // TILE)
    y = int(player["y"] // TILE)

    if room[y][x] == 7:
        current_room = (current_room[0], current_room[1] + 1)
        player["x"], player["y"] = 2*TILE, 2*TILE

    elif room[y][x] == 8:
        current_room = (current_room[0], current_room[1] - 1)
        player["x"], player["y"] = 12*TILE, 12*TILE

def wrap_text(text, font, max_width):
    words = text.split(" ")
    lines = []
    current = ""

    for w in words:
        test = current + (" " if current else "") + w
        if font.size(test)[0] <= max_width:
            current = test
        else:
            lines.append(current)
            current = w

    if current:
        lines.append(current)

    return lines

# =====================================================
# MAIN
# =====================================================

def main():

    global chat_input, typing

    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("consolas", 18)

    running = True

    while running:

        room = get_room()

        for e in pygame.event.get():

            if e.type == pygame.QUIT:
                running = False

            if e.type == pygame.KEYDOWN:

                if e.key == pygame.K_RETURN:

                    if not typing:
                        typing = True

                    else:
                        npc = nearest_npc()

                        if npc and chat_input.strip():

                            add_chat("You: " + chat_input)

                            def cb(reply):
                                add_chat(npc["name"] + ": " + reply)

                            talk_async(npc, chat_input, cb)

                        chat_input = ""
                        typing = False

                elif typing:

                    if e.key == pygame.K_BACKSPACE:
                        chat_input = chat_input[:-1]
                    else:
                        chat_input += e.unicode
            if e.type == pygame.MOUSEWHEEL:
                chat_scroll -= e.y * 20

        keys = pygame.key.get_pressed()
        if typing:
            if keys[pygame.K_UP]:
                chat_scroll -= 5
            if keys[pygame.K_DOWN]:
                chat_scroll += 5

        if not typing:

            speed = 3

            forward = keys[pygame.K_w] - keys[pygame.K_s]
            strafe = keys[pygame.K_d] - keys[pygame.K_a]

            nx = player["x"] + math.cos(player["angle"]) * speed * forward
            ny = player["y"] + math.sin(player["angle"]) * speed * forward

            if can_move(nx, player["y"], room): player["x"] = nx
            if can_move(player["x"], ny, room): player["y"] = ny

            nx = player["x"] + math.cos(player["angle"]+math.pi/2)*speed*strafe
            ny = player["y"] + math.sin(player["angle"]+math.pi/2)*speed*strafe

            if can_move(nx, player["y"], room): player["x"] = nx
            if can_move(player["x"], ny, room): player["y"] = ny

            player["angle"] += (keys[pygame.K_LEFT] - keys[pygame.K_RIGHT]) * 0.05

        check_exit(room)

        z = render(screen, room)
        draw_npcs(screen, z)
        draw_chat(screen, font)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()