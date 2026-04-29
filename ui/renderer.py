import pygame
import sys
from ui.effects import *
class Renderer:
    def __init__(self, screen):
        pygame.init()

        self.screen = screen

        self.clock = pygame.time.Clock()

    def get_events(self):
        events_list = []

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                events_list.append({"type": "QUIT"})

            elif event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                events_list.append({
                    "type": "CLICK",
                    "pos": (x, y)
                })

            elif event.type == pygame.KEYDOWN:
                events_list.append({
                    "type": "KEY",
                    "key": event.key
                })
                
            elif event.type == pygame.MOUSEMOTION:
                x, y = pygame.mouse.get_pos()
                events_list.append({
                    "type": "MOVE",
                    "pos": (x, y)
                })
        return events_list

    def draw(self, game):
        self.screen.fill((8, 8, 18))

        # draw background effects
        if hasattr(game, "particles"):
            draw_particles(self.screen, game.particles)

        draw_scanlines(self.screen)
        draw_vignette(self.screen)

        # now draw game on top
        game.draw(self.screen)

        pygame.display.update()
        self.clock.tick(60)

    def quit(self):
        pygame.quit()
        sys.exit()