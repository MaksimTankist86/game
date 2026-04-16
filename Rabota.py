import pygame
import Game
import Pistolet


def run():
    game = Game.Game()
    while game.running:

        game.getEvents()
        game.checkCollides()
        game.draw()
        game.update()

run()
pygame.quit()















































