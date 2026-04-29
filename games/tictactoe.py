from core.game_base import Game
import pygame
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

WIDTH, HEIGHT = 1024, 800
class TicTacToe(Game):
    def __init__(self, p1, p2):
        super().__init__(p1, p2, 10, 10)
        self.hover_pos = None
        self.winning_cells = []
        self.cell_size = 60

        board_width = self.columns * self.cell_size
        board_height = self.rows * self.cell_size

        self.offset_x = (WIDTH - board_width) // 2
        self.offset_y = (HEIGHT - board_height) // 2

    def is_valid_move(self, move):
        r, c = move
        return 0 <= r < self.rows and 0 <= c < self.columns and self.board[r][c] == 0

    def make_move(self, move):
        r, c = move
        self.board[r][c] = self.get_player_id()

    def check_draw(self):
        return (self.board != 0).all()

    
    def check_winner(self):
        player = self.get_player_id()
        board = (self.board == player).astype(int)

        # Horizontal
        windows = sliding_window_view(board, (1,5))
        mask = np.sum(windows, axis=(2,3)) == 5
        if np.any(mask):
            i, j = np.argwhere(mask)[0]
            self.winning_cells = [(i, j+k) for k in range(5)]
            return True

        # Vertical
        windows = sliding_window_view(board, (5,1))
        mask = np.sum(windows, axis=(2,3)) == 5
        if np.any(mask):
            i, j = np.argwhere(mask)[0]
            self.winning_cells = [(i+k, j) for k in range(5)]
            return True

        # Diagonal
        windows = sliding_window_view(board, (5,5))
        diag = np.sum(windows * np.eye(5), axis=(2,3))
        mask = diag == 5
        if np.any(mask):
            i, j = np.argwhere(mask)[0]
            self.winning_cells = [(i+k, j+k) for k in range(5)]
            return True

        # Anti-diagonal
        anti = np.sum(windows * np.fliplr(np.eye(5)), axis=(2,3))
        mask = anti == 5
        if np.any(mask):
            i, j = np.argwhere(mask)[0]
            self.winning_cells = [(i+k, j+4-k) for k in range(5)]
            return True

        return False

    def draw(self, screen):
        board_rect = pygame.Rect(
            self.offset_x,
            self.offset_y,
            self.columns * self.cell_size,
            self.rows * self.cell_size
        )

        pygame.draw.rect(screen, (0,0,0), board_rect)
        pygame.draw.rect(screen, (255,255,255), board_rect, 2)
        
        for r in range(self.rows):
            for c in range(self.columns):
                rect = pygame.Rect(
                    self.offset_x + c*self.cell_size,
                    self.offset_y + r*self.cell_size,
                    self.cell_size,
                    self.cell_size
                )

                # highlight winning cells
                if (r, c) in self.winning_cells:
                    pygame.draw.rect(screen, (255, 255, 0), rect)
                else:
                    pygame.draw.rect(screen, (255,255,255), rect, 1)

                center = rect.center

                if self.board[r][c] == 1:
                    # draw X
                    pygame.draw.line(screen, (255,0,0), 
                                    (rect.left+10, rect.top+10),
                                    (rect.right-10, rect.bottom-10), 3)
                    pygame.draw.line(screen, (255,0,0), 
                                    (rect.right-10, rect.top+10),
                                    (rect.left+10, rect.bottom-10), 3)

                elif self.board[r][c] == 2:
                    # draw O
                    pygame.draw.circle(screen, (0,0,255), center, 20, 3)

        # hover preview
        if self.hover_pos:
            r, c = self.hover_pos

            if self.board[r][c] == 0:
                rect = pygame.Rect(
                    self.offset_x + c*self.cell_size,
                    self.offset_y + r*self.cell_size,
                    self.cell_size,
                    self.cell_size
                )

                if self.get_player_id() == 1:
                    # X preview
                    pygame.draw.line(screen, (150, 80, 80),
                                    (rect.left+10, rect.top+10),
                                    (rect.right-10, rect.bottom-10), 2)
                    pygame.draw.line(screen, (150, 80, 80),
                                    (rect.right-10, rect.top+10),
                                    (rect.left+10, rect.bottom-10), 2)
                else:
                    # O preview
                    pygame.draw.circle(screen, (80, 80, 150),
                                    rect.center, 20, 2)
                        
        font = pygame.font.Font(None, 40)

        turn_text = f"Turn: {self.current}"
        text_surface = font.render(turn_text, True, (255,255,255))

        text_rect = text_surface.get_rect(center=(WIDTH//2, 30))
        screen.blit(text_surface, text_rect)
        
        if self.game_over:
            if self.winner == "-":
                text = "Draw"
            else:
                text = f"Winner: {self.winner}"
        else:
            text = ""

        text_surface = font.render(text, True, (255,255,0))
        text_rect = text_surface.get_rect(center=(WIDTH//2, HEIGHT - 30))
        screen.blit(text_surface, text_rect)

    def handle_event(self, event):
        if event["type"] == "CLICK":
            x, y = event["pos"]

            col = (x - self.offset_x) // self.cell_size
            row = (y - self.offset_y) // self.cell_size

            if 0 <= row < self.rows and 0 <= col < self.columns:
                print(self.play_turn((row, col)))

        elif event["type"] == "MOVE":
            x, y = event["pos"]

            col = (x - self.offset_x) // self.cell_size
            row = (y - self.offset_y) // self.cell_size

            if 0 <= row < self.rows and 0 <= col < self.columns:
                self.hover_pos = (row, col)
            else:
                self.hover_pos = None