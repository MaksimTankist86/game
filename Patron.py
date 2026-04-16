import pygame
import Pistolet

class Patron(pygame.sprite.Sprite):
    def __init__(self, screen: pygame.Surface, pist: Pistolet.Pist):
        super().__init__()
        self.rect = pygame.Rect(50, 300, 50, 10)
        self.screen = screen
        self.rect.centerx = pist.rect.centerx
        self.rect.centery = pist.rect.centery

    def draw(self):
        pygame.draw.rect(self.screen,(255,0,0), self.rect)

    def update(self):
        self.rect.x += 20