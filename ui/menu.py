import math

import pygame
import sys

import random
from ui.effects import draw_scanlines, draw_vignette, draw_particles
class Menu:
    def __init__(self, screen=None, player1="Player 1", player2="Player 2"):
        pygame.init()
        # pygame.mixer.init()
        if screen is None:
            screen = pygame.display.set_mode((1024, 700))
        self.screen = screen
        self.player1 = player1
        self.player2 = player2
        pygame.display.set_caption("Game Menu")
        self.selected_index = 0
        self.font = pygame.font.Font(None, 36)
        self.options = ["Tic Tac Toe", "Othello", "Connect Four", "Exit"]
        self.option_rects = []

        # Palette
        self.BG      = (8, 8, 18)
        self.ACCENT  = (0, 255, 160)
        self.DIM     = (70, 70, 100)
        self.WHITE   = (220, 220, 240)

        # Fonts
        pygame.font.init()
        self.font_title  = pygame.font.Font("assets/fonts/PressStart2P.ttf", 36)
        self.font_option = pygame.font.Font("assets/fonts/PressStart2P.ttf", 18)
        self.font_sub    = pygame.font.Font("assets/fonts/VT323.ttf", 28)

        # Animation state
        self.tick = 0
        self.slide_offsets = [500.0] * len(self.options)
        self.last_input_tick = 0

        # Particles
        self.particles = [
            [random.randint(0, 1024), random.randint(0, 700), random.uniform(0.3, 1.0)]
            for _ in range(60)
        ]

        # Sounds
        # self.sfx_hover  = pygame.mixer.Sound("assets/sounds/hover.wav")
        # self.sfx_select = pygame.mixer.Sound("assets/sounds/select.wav")
        # pygame.mixer.music.load("assets/sounds/bgm.ogg")
        # pygame.mixer.music.play(-1)

    def draw(self):
        from ui.effects import draw_scanlines, draw_vignette, draw_particles
        self.screen.fill(self.BG)
        draw_particles(self.screen, self.particles)   # background layer
        self._draw_title()
        self._draw_player_names()
        self._draw_options()
        draw_scanlines(self.screen)                   # overlay layer
        draw_vignette(self.screen)                    # overlay layer
        pygame.display.flip()

    def get_choice(self):
        clock = pygame.time.Clock()
        
        while True:
            self.tick += 1
            clock.tick(60)
            self.draw()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.quit()
                
                # Handle keyboard navigation
                if event.type == pygame.KEYDOWN:
                    self.last_input_tick = self.tick
                    if event.key == pygame.K_UP:
                        self.selected_index = (self.selected_index - 1) % len(self.options)
                        # self.sfx_hover.play()
                    elif event.key == pygame.K_DOWN:
                        self.selected_index = (self.selected_index + 1) % len(self.options)
                        # self.sfx_hover.play()
                    elif event.key == pygame.K_RETURN:
                        # self.sfx_select.play()
                        if self.options[self.selected_index] == "Exit":
                            self.quit()
                        return self.selected_index

                # Handle mouse hover
                if event.type == pygame.MOUSEMOTION:
                    for i, rect in enumerate(self.option_rects):
                        if rect.collidepoint(event.pos):
                            if self.selected_index != i:
                                pass
                                # self.sfx_hover.play()
                            self.selected_index = i
                            self.last_input_tick = self.tick
                            break

                # Handle mouse click
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    for i, rect in enumerate(self.option_rects):
                        if rect.collidepoint(event.pos):
                            # self.sfx_select.play()
                            if self.options[i] == "Exit":
                                self.quit()
                            return i
                    
    def quit(self):
        pygame.quit()
        sys.exit()

    def _draw_title(self):
        pulse = int(180 + 60 * math.sin(self.tick * 0.05))
        title = self.font_title.render("ARCADE CORE", True, (0, pulse, 130))
        W = self.screen.get_width()
        self.screen.blit(title, title.get_rect(center=(W // 2, 100)))

    def _draw_player_names(self):
        p1 = self.font_sub.render(f"P1: {self.player1}", True, self.ACCENT)
        p2 = self.font_sub.render(f"P2: {self.player2}", True, self.ACCENT)
        self.screen.blit(p1, (20, 20))
        self.screen.blit(p2, (self.screen.get_width() - p2.get_width() - 20, 20))

    def _draw_options(self):
        self.option_rects = []
        for i, option in enumerate(self.options):
            # ease slide-in
            self.slide_offsets[i] += (0 - self.slide_offsets[i]) * 0.10
            x = int(200 + self.slide_offsets[i])
            y = 220 + i * 80
            is_selected = (i == self.selected_index)

            if is_selected:
                bar = pygame.Surface((450, 55), pygame.SRCALPHA)
                bar.fill((0, 255, 160, 20))
                self.screen.blit(bar, (x - 12, y - 10))
                pygame.draw.rect(self.screen, self.ACCENT, (x - 20, y - 10, 5, 55))

            color = self.ACCENT if is_selected else self.DIM
            text = self.font_option.render(option, True, color)
            rect = text.get_rect(topleft=(x, y))
            self.option_rects.append(rect.inflate(80, 30))
            self.screen.blit(text, rect)