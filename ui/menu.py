import math
import random
import sys

import pygame

from ui.effects import draw_scanlines, draw_vignette, draw_particles


class Menu:
    def __init__(self, screen=None, player1="Player 1", player2="Player 2"):
        try:
            pygame.mixer.init()
            self.audio_available = True
        except pygame.error:
            print("Warning: No audio device. Running without sound.")
            self.audio_available = False

        if screen is None:
            screen = pygame.display.set_mode((1024, 700))
        self.screen = screen
        self.player1 = player1
        self.player2 = player2
        pygame.display.set_caption("Arcade Core")

        self.selected_index = 0
        self.options = ["Tic Tac Toe", "Othello", "Connect Four", "Checkers", "Game Stats", "Exit"]
        self.option_rects = []

        # Palette
        self.BG     = (8, 8, 18)
        self.ACCENT = (0, 255, 160)
        self.DIM    = (70, 70, 100)
        self.WHITE  = (220, 220, 240)

        # Fonts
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
        if self.audio_available:
            self.sfx_hover  = pygame.mixer.Sound("assets/sounds/hover.wav")
            self.sfx_select = pygame.mixer.Sound("assets/sounds/select.wav")
            pygame.mixer.music.load("assets/sounds/bgm.ogg")
            pygame.mixer.music.play(-1)
        else:
            self.sfx_hover  = None
            self.sfx_select = None

    # Sound helper — avoids repeating the audio_available check everywhere

    def _play(self, sfx):
        if self.audio_available and sfx:
            sfx.play()

    # Drawing

    def draw(self):
        self.screen.fill(self.BG)
        draw_particles(self.screen, self.particles)
        self._draw_title()
        self._draw_player_names()
        self._draw_options()
        draw_scanlines(self.screen)
        draw_vignette(self.screen)
        pygame.display.flip()

    def _draw_title(self):
        pulse = int(180 + 60 * math.sin(self.tick * 0.05))
        title_text = "POST GAME" if "Replay" in self.options else "ARCADE CORE"
        title = self.font_title.render(title_text, True, (0, pulse, 130))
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
            # Ease slide-in on startup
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

    # Event handlers

    def _handle_key(self, key):
        self.last_input_tick = self.tick
        if key == pygame.K_UP:
            self.selected_index = (self.selected_index - 1) % len(self.options)
            self._play(self.sfx_hover)
        elif key == pygame.K_DOWN:
            self.selected_index = (self.selected_index + 1) % len(self.options)
            self._play(self.sfx_hover)
        elif key == pygame.K_RETURN:
            self._play(self.sfx_select)
            if self.options[self.selected_index] == "Exit":
                self.quit()
            return self.options[self.selected_index]
        return None

    def _handle_hover(self, pos):
        for i, rect in enumerate(self.option_rects):
            if rect.collidepoint(pos):
                if self.selected_index != i:
                    self._play(self.sfx_hover)
                self.selected_index = i
                self.last_input_tick = self.tick
                break

    def _handle_click(self, pos):
        for i, rect in enumerate(self.option_rects):
            if rect.collidepoint(pos):
                self._play(self.sfx_select)
                if self.options[i] == "Exit":
                    self.quit()
                return self.options[i]
        return None

    # Main loop

    def get_choice(self):
        clock = pygame.time.Clock()

        while True:
            self.tick += 1
            clock.tick(60)
            self.draw()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.quit()

                if event.type == pygame.KEYDOWN:
                    result = self._handle_key(event.key)
                    if result:
                        return result

                if event.type == pygame.MOUSEMOTION:
                    self._handle_hover(event.pos)

                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    result = self._handle_click(event.pos)
                    if result:
                        return result

    # Post game options
    def post_game_options(self):
        # backup
        # [:] for deep copy
        original_options = self.options[:]
        original_index = self.selected_index
        original_offsets = self.slide_offsets[:]

        # override
        self.options = ["Replay", "Main Menu", "View Stats", "Quit"]
        self.selected_index = 0
        self.slide_offsets = [500.0] * len(self.options)

        result = self.get_choice()

        # restore
        self.options = original_options
        self.selected_index = original_index
        self.slide_offsets = original_offsets

        return result



    # Cleanup

    def quit(self):
        if self.audio_available:
            pygame.mixer.music.stop()
        pygame.quit()
        sys.exit()