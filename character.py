import pygame


class Character:
    def __init__(self, name, image_path, x, y):

        self.name = name

        self.image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(self.image, (130, 130))

        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

        # Smaller clickable area
        self.hitbox = self.rect.inflate(-50, -50)

        self.side = "left"
        self.selected = False

    def draw(self, screen):

        screen.blit(self.image, self.rect)

        # Update hitbox position
        self.hitbox.center = self.rect.center

        if self.selected:
            pygame.draw.rect(
                screen,
                (255, 255, 0),
                self.hitbox,
                3
            )

    def is_clicked(self, pos):

        return self.hitbox.collidepoint(pos)

    def move_to(self, x, y):

        self.rect.x = x
        self.rect.y = y
        self.hitbox.center = self.rect.center