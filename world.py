from room_generator import generate_room

class World:

    def __init__(self):

        self.rooms = [generate_room(0)]
        self.current = 0

    # ---------------------------------
    # GET CURRENT ROOM
    # ---------------------------------
    def room(self):

        return self.rooms[self.current]

    # ---------------------------------
    # CHECK EXIT PROXIMITY
    # ---------------------------------
    def check_exit(self, player):

        room = self.room()
        exit_zone = room["exit"]

        dx = player["x"] - exit_zone["x"] * 50
        dy = player["y"] - exit_zone["y"] * 50

        dist = (dx*dx + dy*dy) ** 0.5

        return dist < 60

    # ---------------------------------
    # EXTEND WORLD
    # ---------------------------------
    def extend(self, difficulty=0.5):

        new_room = generate_room(len(self.rooms), difficulty)

        self.rooms.append(new_room)
        self.current += 1