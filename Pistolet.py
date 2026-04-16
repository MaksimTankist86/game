import pygame
import Chel
class Pist(pygame.sprite.Sprite):
    def __init__(self, screen: pygame.Surface):
        super().__init__()
        self.image = pygame.image.load('images/pistolet-900x900.png')
        self.image = pygame.transform.scale_by(self.image, 0.09)
        self.rect = self.image.get_rect()
        self.screen = screen
    def draw(self):
        self.screen.blit(self.image, self.rect)
    def update(self, chel: Chel.Chel):
        self.rect.x = chel.rect.x
        self.rect.y = chel.rect.y
