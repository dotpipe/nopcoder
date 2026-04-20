import pygame

import controller_runtime


def main():

    pygame.init()

    screen = pygame.display.set_mode((600, 600))
    pygame.display.set_caption("AI Live Game")

    clock = pygame.time.Clock()

    system = controller_runtime.build_system()

    agent_pos = [5, 5]
    grid = 10
    cell = 60

    running = True

    while running:

        moved = False

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_LEFT:
                    agent_pos[0] -= 1
                    moved = True

                if event.key == pygame.K_RIGHT:
                    agent_pos[0] += 1
                    moved = True

                if event.key == pygame.K_UP:
                    agent_pos[1] -= 1
                    moved = True

                if event.key == pygame.K_DOWN:
                    agent_pos[1] += 1
                    moved = True

                # spawn powerup
                if event.key == pygame.K_p:
                    system.powerups.add(
                        "boost",
                        {"reward": 0.5},
                        duration=5.0
                    )

        # clamp
        agent_pos[0] = max(0, min(grid - 1, agent_pos[0]))
        agent_pos[1] = max(0, min(grid - 1, agent_pos[1]))

        # -----------------------------
        # LOG PLAYER ACTION
        # -----------------------------
        if moved:
            system.tracker.log("move")
        else:
            system.tracker.log("idle")

        # -----------------------------
        # RUN AI SYSTEM
        # -----------------------------
        output = system.run_cycle_live(
            goal="survive",
            input_text="player interacting"
        )

        # -----------------------------
        # DRAW
        # -----------------------------
        screen.fill((0, 0, 0))

        # grid
        for x in range(grid):
            for y in range(grid):

                rect = pygame.Rect(x * cell, y * cell, cell, cell)
                pygame.draw.rect(screen, (40, 40, 40), rect, 1)

        # agent
        pygame.draw.rect(
            screen,
            (0, 200, 255),
            pygame.Rect(
                agent_pos[0] * cell,
                agent_pos[1] * cell,
                cell,
                cell
            )
        )

        # HUD shapes
        system.shape_renderer.submit(output["hud_shapes"])
        system.shape_renderer.render(screen)

        # debug text
        font = pygame.font.SysFont(None, 24)

        txt = font.render(
            f"Style: {output['style']}",
            True,
            (255, 255, 255)
        )

        screen.blit(txt, (10, 560))

        pygame.display.flip()

        clock.tick(5)

    pygame.quit()


if __name__ == "__main__":
    main()