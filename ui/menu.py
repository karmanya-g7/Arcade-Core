import pygame
import sys

class Menu:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("Game Menu")
        self.selected_index = 0
        self.font = pygame.font.Font(None, 36)
        self.options = ["Tic Tac Toe", "Othello", "Connect Four", "Exit"]
        self.option_rects = []

    def draw(self):
        self.screen.fill((255, 255, 255))
        self.option_rects = []
        
        for i, option in enumerate(self.options):
            # Highlight selected option in red
            color = (255, 0, 0) if i == self.selected_index else (0, 0, 0)
            text = self.font.render(f"{i+1}. {option}", True, color)
            rect = text.get_rect(topleft=(100, 100 + i * 60))
            self.option_rects.append(rect)
            self.screen.blit(text, rect)
        
        pygame.display.flip()

    def get_choice(self):
        clock = pygame.time.Clock()
        
        while True:
            clock.tick(60)
            self.draw()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.quit()
                
                # Handle keyboard navigation
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.selected_index = (self.selected_index - 1) % len(self.options)
                    elif event.key == pygame.K_DOWN:
                        self.selected_index = (self.selected_index + 1) % len(self.options)
                    elif event.key == pygame.K_RETURN:
                        return self.selected_index

                # Handle mouse hover
                if event.type == pygame.MOUSEMOTION:
                    for i, rect in enumerate(self.option_rects):
                        if rect.collidepoint(event.pos):
                            self.selected_index = i
                            break

                # Handle mouse click
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    for i, rect in enumerate(self.option_rects):
                        if rect.collidepoint(event.pos):
                            return i
                    
    def quit(self):
        pygame.quit()
        sys.exit()