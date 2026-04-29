from core.game_base import Game
import numpy as np
import pygame
from numpy.lib.stride_tricks import sliding_window_view

RED = (220, 50, 50)
YELLOW = (240, 220, 70)
EMPTY = (0, 0, 0)
BOARD = (30, 60, 200)
WIDTH, HEIGHT = 1024, 800
class Connect4(Game):
    def __init__(self, p1, p2):
        super().__init__(p1, p2, 7, 7)  # standard board
        self.winning_cells = []
        self.hover_col = None
        self.cell_size = 80
        board_width = self.columns * self.cell_size
        board_height = self.rows * self.cell_size

        self.offset_x = (WIDTH - board_width) // 2
        self.offset_y = (HEIGHT - board_height) // 2

    def is_valid_move(self, move):
        col = move
        return 0 <= col < self.columns and self.board[0][col] == 0

    def make_move(self, move):
        col = move
        for row in reversed(range(self.rows)):
            if self.board[row][col] == 0:
                self.board[row][col] = self.get_player_id()
                self.last_move = (row, col)
                break

    def check_draw(self):
        return (self.board != 0).all()

    def check_winner(self):
        player = self.get_player_id()
        board = (self.board == player).astype(int)

        # Horizontal
        windows = sliding_window_view(board, (1, 4))
        if np.any(np.sum(windows, axis=(2, 3)) == 4):
            return True

        # Vertical
        windows = sliding_window_view(board, (4, 1))
        if np.any(np.sum(windows, axis=(2, 3)) == 4):
            return True

        # Diagonal
        windows = sliding_window_view(board, (4, 4))
        diag = np.sum(windows * np.eye(4), axis=(2, 3))
        if np.any(diag == 4):
            return True

        # Anti-diagonal
        anti = np.sum(windows * np.fliplr(np.eye(4)), axis=(2, 3))
        if np.any(anti == 4):
            return True

        return False

    def draw(self, screen):
        board_rect = pygame.Rect(
            self.offset_x,
            self.offset_y,
            self.columns * self.cell_size,
            self.rows * self.cell_size
        )

        pygame.draw.rect(screen, BOARD, board_rect)
        pygame.draw.rect(screen, (255,255,255), board_rect, 2)
        # Draw board
        for r in range(self.rows):
            for c in range(self.columns):
                rect = pygame.Rect(
                    self.offset_x + c*self.cell_size,
                    self.offset_y + r*self.cell_size,
                    self.cell_size,
                    self.cell_size
                )

                pygame.draw.rect(screen, BOARD, rect)
                
                center = rect.center
                radius = 30

                if self.board[r][c] == 1:
                    color = RED
                elif self.board[r][c] == 2:
                    color = YELLOW
                else:
                    color = EMPTY

                # smooth edge illusion
                pygame.draw.circle(screen, (200, 200, 200), center, radius+2)

                # main disc
                pygame.draw.circle(screen, color, center, radius)

                # winning highlight (clean)
                if (r, c) in self.winning_cells:
                    pygame.draw.circle(screen, (255, 255, 180), center, radius+3, 3)

        # Hover preview
        if self.hover_col is not None:
            x = self.offset_x + self.hover_col * self.cell_size + self.cell_size//2
            y = self.offset_y - 40

            color = (255,0,0) if self.get_player_id() == 1 else (255,255,0)
            pygame.draw.circle(screen, color, (x,y), 30)

        font = pygame.font.Font(None, 40)

        turn_color = RED if self.get_player_id() == 1 else YELLOW
        turn_text = f"{self.current}'s Turn"
        text_surface = font.render(turn_text, True, turn_color)
        text_rect = text_surface.get_rect(center=(WIDTH//2, 40))
        screen.blit(text_surface, text_rect)

        if self.game_over:
            if self.winner == "-":
                text = "Draw"
            else:
                text = f"Winner: {self.winner}"
            win_color = RED if self.get_player_id() == 1 else YELLOW
            text_surface = font.render(text, True, win_color)
            text_rect = text_surface.get_rect(center=(WIDTH//2, HEIGHT - 40))
            screen.blit(text_surface, text_rect)

    def handle_event(self, event):
        if event["type"] == "CLICK":
            x, y = event["pos"]

            col = (x - self.offset_x) // self.cell_size

            if 0 <= col < self.columns:
                print(self.play_turn(col))

        elif event["type"] == "MOVE":
            x, _ = event["pos"]

            col = (x - self.offset_x) // self.cell_size

            if 0 <= col < self.columns:
                self.hover_col = col
            else:
                self.hover_col = None