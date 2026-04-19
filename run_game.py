from controller_runtime import build_system
from game_view import GameView


def main():

    system = build_system()

    view = GameView(system)

    view.run()


if __name__ == "__main__":
    main()