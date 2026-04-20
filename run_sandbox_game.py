import pygame
import random

from controller_runtime import build_system


class SandboxGame:

    def __init__(self):

        pygame.init()

        self.size = 600
        self.screen = pygame.display.set_mode((self.size, self.size))
        pygame.display.set_caption("AI Sandbox Modes")

        self.clock = pygame.time.Clock()

        self.grid = 10
        self.cell = self.size // self.grid

        self.system = build_system()

        self.agent_pos = [5, 5]

        self.mode = 1  # default mode

    # =====================================================
    # MODES
    # =====================================================

    def mode_behavior(self, reward):

        # -------------------------
        # MODE 1: RANDOM WALK
        # -------------------------
        if self.mode == 1:
            self.agent_pos[0] += random.choice([-1, 0, 1])
            self.agent_pos[1] += random.choice([-1, 0, 1])

        # -------------------------
        # MODE 2: REWARD SEEKING
        # -------------------------
        elif self.mode == 2:

            if reward > 0.5:
                self.agent_pos[0] += 1
            else:
                self.agent_pos[1] += 1

        # -------------------------
        # MODE 3: AVOIDANCE
        # -------------------------
        elif self.mode == 3:

            if reward < 0.3:
                self.agent_pos[0] -= 1
                self.agent_pos[1] -= 1
            else:
                self.agent_pos[0] += 1

        # -------------------------
        # MODE 4: CHAOTIC OSCILLATION
        # -------------------------
        elif self.mode == 4:

            self.agent_pos[0] += random.randint(-2, 2)
            self.agent_pos[1] += random.randint(-2, 2)

        # clamp
        self.agent_pos[0] = max(0, min(self.grid - 1, self.agent_pos[0]))
        self.agent_pos[1] = max(0, min(self.grid - 1, self.agent_pos[1]))

    # =====================================================
    # DRAW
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

        # agent
        rect = pygame.Rect(
            self.agent_pos[0] * self.cell,
            self.agent_pos[1] * self.cell,
            self.cell,
            self.cell
        )

        pygame.draw.rect(self.screen, (0, 200, 255), rect)

        # mode text
        font = pygame.font.SysFont(None, 24)
        text = font.render(f"MODE: {self.mode}", True, (255, 255, 255))
        self.screen.blit(text, (10, 10))

    # =====================================================
    # RUN STEP
    # =====================================================

    def step_ai(self):

        output = self.system.run_cycle_live(
            goal="sandbox_observation",
            input_text="observe"
        )

        reward = sum(output["results"].values()) / max(1, len(output["results"]))

        return reward

    # =====================================================
    # MAIN LOOP
    # =====================================================

    def run(self):

        running = True

        while running:

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    running = False

                # mode switching
                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_1:
                        self.mode = 1
                    if event.key == pygame.K_2:
                        self.mode = 2
                    if event.key == pygame.K_3:
                        self.mode = 3
                    if event.key == pygame.K_4:
                        self.mode = 4

            reward = self.step_ai()

            self.mode_behavior(reward)

            self.draw()

            pygame.display.flip()

            self.clock.tick(3)

        pygame.quit()


if __name__ == "__main__":

    SandboxGame().run()