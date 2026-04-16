import pygame
import Chel
import Pistolet
import Patron
class Game:
    def __init__(self):
        pygame.init()
        self.running = True
        self.FPS = 20
        self.screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("Голодные игры")
        pygame.mouse.set_visible(False)
        self.clock = pygame.time.Clock()
        self.chel = Chel.Chel(self.screen)
        self.pist = Pistolet.Pist(self.screen)
        self.patrony = pygame.sprite.Group()

    def getEvents(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                patron = Patron.Patron(self.screen, self.pist)
                self.patrony.add(patron)

        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            self.chel.update('up')
        elif keys[pygame.K_DOWN]:
            self.chel.update('down')
        elif keys[pygame.K_LEFT]:
            self.chel.update('left')
        elif keys[pygame.K_RIGHT]:
            self.chel.update('right')

    def checkCollides(self):
        pass
    def addEnemy(self):
        pass
    def draw(self):
        self.screen.fill((115, 66, 34))
        self.chel.draw()
        self.pist.draw()
        for p in self.patrony:
            p.draw()
            p = int()
            if p > 10:
                p.remove()

    def update(self):
        self.pist.update(self.chel)
        pygame.display.flip()
        self.clock.tick(self.FPS)
        self.patrony.update()



