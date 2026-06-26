import pygame


class Timer:

    def __init__(self, seconds):
        self.start_ticks = pygame.time.get_ticks()
        self.total_seconds = seconds
        self.time_left = seconds

    def update(self):

        elapsed_time = (pygame.time.get_ticks() - self.start_ticks) // 1000
        self.time_left = self.total_seconds - elapsed_time

        if self.time_left < 0:
            self.time_left = 0

    def is_time_up(self):

        return self.time_left <= 0

    def draw(self, screen):

        font = pygame.font.SysFont(None, 40)

        if self.time_left <= 10:
            color = (255, 0, 0)
        else:
            color = (255, 255, 255)

        text = font.render(f"Time: {self.time_left}", True, color)
        screen.blit(text, (30, 30))