from castleway import movement
import engine
import pygame
from engine import Engine

def main():
    pygame.init()
    screen = pygame.display.set_mode((900,600))
    clock = pygame.time.Clock()

    engine = Engine()
    engine.load_plugins()

    running = True
    engine = Engine()
    while running:

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False

            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_t:
                    engine.emit({
                        "type": "npc_talk",
                        "npc": engine.world["npcs"][(0,0)][0],
                        "message": "hello"
                    })

        engine.update()
        movement(engine)
        screen.fill((30,30,30))
        engine.render(screen)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()