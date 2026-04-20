import pygame
import random

from controller_runtime import build_system


class InteractiveSandbox:

    def __init__(self):

        pygame.init()

        self.size = 600
        self.screen = pygame.display.set_mode((self.size, self.size))
        pygame.display.set_caption("AI Interactive Sandbox")

        self.clock = pygame.time.Clock()

        self.grid = 10
        self.cell = self.size // self.grid

        self.system = build_system()

        self.agent_pos = [5, 5]

        self.obstacles = set()
        self.rewards = set()

        self.mode = 2

    # =====================================================
    # WORLD EVENTS
    # =====================================================

    def spawn_obstacle(self):
        self.obstacles.add((
            random.randint(0, self.grid - 1),
            random.randint(0, self.grid - 1)
        ))

    def spawn_reward(self):
        self.rewards.add((
            random.randint(0, self.grid - 1),
            random.randint(0, self.grid - 1)
        ))

    def clear_world(self):
        self.obstacles.clear()
        self.rewards.clear()

    # =====================================================
    # AI STEP
    # =====================================================

    def step_ai(self):

        output = self.system.run_cycle_live(
            goal="interactive_sandbox",
            input_text="observe environment"
        )

        reward = sum(output["results"].values()) / max(1, len(output["results"]))

        return reward

    # =====================================================
    # AGENT UPDATE
    # =====================================================

    def update_agent(self, reward):

        x, y = self.agent_pos

        # simple reward influence
        if reward > 0.6:
            x += 1
        elif reward < 0.3:
            y += 1
        else:
            x -= 1

        # obstacle collision penalty
        if (x, y) in self.obstacles:
            x, y = 5, 5  # reset

        self.agent_pos = [
            max(0, min(self.grid - 1, x)),
            max(0, min(self.grid - 1, y))
        ]

    # =====================================================
    # DRAW WORLD
    # =====================================================

    def draw(self):

        self.screen.fill((0, 0, 0))

        for x in range(self.grid):
            for y in range(self.grid):

                rect = pygame.Rect(
                    x * self.cell,
                    y * self.cell,
                    self.cell,
                    self.cell
                )

                pygame.draw.rect(self.screen, (40, 40, 40), rect, 1)

        # obstacles
        for ox, oy in self.obstacles:
            pygame.draw.rect(
                self.screen,
                (255, 80, 80),
                pygame.Rect(
                    ox * self.cell,
                    oy * self.cell,
                    self.cell,
                    self.cell
                )
            )

        # rewards
        for rx, ry in self.rewards:
            pygame.draw.rect(
                self.screen,
                (80, 255, 120),
                pygame.Rect(
                    rx * self.cell,
                    ry * self.cell,
                    self.cell,
                    self.cell
                )
            )

        # agent
        pygame.draw.rect(
            self.screen,
            (0, 200, 255),
            pygame.Rect(
                self.agent_pos[0] * self.cell,
                self.agent_pos[1] * self.cell,
                self.cell,
                self.cell
            )
        )

        # HUD
        font = pygame.font.SysFont(None, 24)

        hud = font.render(
            f"MODE:{self.mode} | O:{len(self.obstacles)} R:{len(self.rewards)}",
            True,
            (255, 255, 255)
        )

        self.screen.blit(hud, (10, 10))

    # =====================================================
    # INPUT CONTROLS
    # =====================================================

    def handle_input(self, event):

        if event.type != pygame.KEYDOWN:
            return

        # world controls
        if event.key == pygame.K_o:
            self.spawn_obstacle()

        if event.key == pygame.K_r:
            self.spawn_reward()

        if event.key == pygame.K_c:
            self.clear_world()

        # mode controls
        if event.key == pygame.K_1:
            self.mode = 1
        if event.key == pygame.K_2:
            self.mode = 2
        if event.key == pygame.K_3:
            self.mode = 3
        if event.key == pygame.K_4:
            self.mode = 4

    # =====================================================
    # RUN LOOP
    # =====================================================

    def run(self):

        running = True

        while running:

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    running = False

                self.handle_input(event)

            reward = self.step_ai()

            self.update_agent(reward)

            self.draw()

            pygame.display.flip()

            self.clock.tick(5)

        pygame.quit()


if __name__ == "__main__":

    InteractiveSandbox().run()