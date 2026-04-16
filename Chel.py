import pygame

class Chel(pygame.sprite.Sprite):
    def __init__(self, screen):
        super().__init__()
        self.screen = screen
        image = pygame.image.load('images/chel.png').convert_alpha()
        width, height = image.get_size()
        w = width / 12
        h = height / 4

        self.frames1 = []
        self.frames2 = []
        self.frames3 = []
        self.frames4 = []
        self.frames = self.frames1

        for i in range(12):
            frame = image.subsurface(pygame.Rect(i * w, 0, w, h))
            self.frames1.append(frame)
        for i in range(12):
            frame = image.subsurface(pygame.Rect(i * w, h, w, h))
            self.frames2.append(frame)
        for i in range(12):
            frame = image.subsurface(pygame.Rect(i * w, h*2, w, h))
            self.frames3.append(frame)
        for i in range(12):
            frame = image.subsurface(pygame.Rect(i * w, h*3, w, h))
            self.frames4.append(frame)
        self.image = self.frames[5]
        self.rect = self.image.get_rect()
        self.index = 0
    def draw(self):
        self.screen.blit(self.frames[self.index], self.rect)

    def update(self, dir):
        self.index += 1
        self.index %= 12
        if dir == 'up':
            self.frames = self.frames4
            self.rect.y -= 5
        elif dir == 'down':
            self.frames = self.frames1
            self.rect.y += 5
        elif dir == 'right':
            self.frames = self.frames3
            self.rect.x += 5
        elif dir == 'left':
            self.frames = self.frames2
            self.rect.x -= 5