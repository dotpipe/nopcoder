import random


def generate_room(room_id, difficulty=0.5):

    width = 10
    height = 10

    walls = []

    # outer walls
    for x in range(width):
        walls.append((x, 0))
        walls.append((x, height - 1))

    for y in range(height):
        walls.append((0, y))
        walls.append((width - 1, y))

    # exit ALWAYS on far side
    exit_zone = {
        "x": width - 2,
        "y": random.randint(2, height - 3),
        "radius": 1
    }

    enemies = []

    for _ in range(int(difficulty * 5)):

        enemies.append({
            "x": random.randint(2, width - 3),
            "y": random.randint(2, height - 3),
            "type": "balloon"
        })

    return {
        "id": room_id,
        "walls": walls,
        "exit": exit_zone,
        "enemies": enemies
    }