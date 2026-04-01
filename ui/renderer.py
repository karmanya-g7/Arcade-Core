import pygame
import sys

class Renderer:
    def __init__(self, width=800, height=800, title="Game Hub"):
        pygame.init()

        self.width = width
        self.height = height

        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption(title)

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
        self.screen.fill((30, 30, 30))

        game.draw(self.screen)

        pygame.display.update()
        self.clock.tick(60)

    def quit(self):
        pygame.quit()
        sys.exit()