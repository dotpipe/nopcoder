import pygame
import math
from color_parser import parse_color


class ShapeRenderer:

    def __init__(self):
        self.shapes = []

    # ---------------------------------------------
    # ACCEPT SHAPES
    # ---------------------------------------------
    def submit(self, shapes):

        self.shapes = shapes if isinstance(shapes, list) else [shapes]

    # ---------------------------------------------
    # POLYGON
    # ---------------------------------------------
    def draw_polygon(self, screen, shape):

        x, y = shape.get("position", [200, 200])

        sides = shape.get("sides", 3)
        radius = shape.get("radius", 40)
        rotation = shape.get("rotation", 0)

        color = parse_color(shape.get("color", "white"))

        points = []

        for i in range(sides):

            angle = (2 * math.pi * i / sides) + rotation

            px = x + math.cos(angle) * radius
            py = y + math.sin(angle) * radius

            points.append((px, py))

        pygame.draw.polygon(screen, color, points, 2)

    # ---------------------------------------------
    # CIRCLE
    # ---------------------------------------------
    def draw_circle(self, screen, shape):

        x, y = shape.get("position", [200, 200])

        radius = shape.get("radius", 30)

        color = parse_color(shape.get("color", "white"))

        pygame.draw.circle(screen, color, (int(x), int(y)), int(radius), 2)

    # ---------------------------------------------
    # MAIN RENDER
    # ---------------------------------------------
    def render(self, screen):

        for shape in self.shapes:

            t = shape.get("type")

            if t == "polygon":
                self.draw_polygon(screen, shape)

            elif t == "circle":
                self.draw_circle(screen, shape)