from core.game_base import Game
import numpy as np
import pygame

BLACK = (30, 30, 30)
WHITE = (240, 240, 240)
EMPTY = (0, 120, 0)
HIGHLIGHT = (255, 255, 0)

WIDTH, HEIGHT = 1024, 800

class Othello(Game):
    def __init__(self, p1, p2):
        super().__init__(p1, p2, 8, 8)

        # Initial 4 discs
        self.board[3][3] = 2
        self.board[3][4] = 1
        self.board[4][3] = 1
        self.board[4][4] = 2
        

        self.valid_moves = []
        self.update_valid_moves()
        self.hover_pos = None

        self.cell_size = 80

        board_width = self.columns * self.cell_size
        board_height = self.rows * self.cell_size

        self.offset_x = (WIDTH - board_width) // 2
        self.offset_y = (HEIGHT - board_height) // 2

    # 8 directions
    directions = [
        (-1,0),(1,0),(0,-1),(0,1),
        (-1,-1),(-1,1),(1,-1),(1,1)
    ]

    def in_bounds(self, r, c):
        return 0 <= r < self.rows and 0 <= c < self.columns

    def get_flips(self, r, c):
        """Return list of discs to flip if move is made"""
        if self.board[r][c] != 0:
            return []

        player = self.get_player_id()
        opponent = 2 if player == 1 else 1

        flips = []

        for dr, dc in self.directions:
            path = []
            nr, nc = r + dr, c + dc

            while self.in_bounds(nr, nc) and self.board[nr][nc] == opponent:
                path.append((nr, nc))
                nr += dr
                nc += dc

            if self.in_bounds(nr, nc) and self.board[nr][nc] == player and path:
                flips.extend(path)

        return flips

    def update_valid_moves(self):
        self.valid_moves = []
        for r in range(self.rows):
            for c in range(self.columns):
                if self.get_flips(r, c):
                    self.valid_moves.append((r, c))

    def is_valid_move(self, move):
        r, c = move
        return (r, c) in self.valid_moves

    def make_move(self, move):
        r, c = move
        flips = self.get_flips(r, c)

        if not flips:
            return

        player = self.get_player_id()
        self.board[r][c] = player

        for fr, fc in flips:
            self.board[fr][fc] = player

        # switch turn logic handled here (special rule)
        self.switch_turn()
        self.update_valid_moves()

        if not self.valid_moves:
            # opponent has no moves: skip turn back
            self.switch_turn()
            self.update_valid_moves()

    def check_draw(self):
        # Game ends when neither player has moves
        current_moves = len(self.valid_moves)

        self.switch_turn()
        self.update_valid_moves()
        other_moves = len(self.valid_moves)
        self.switch_turn()
        self.update_valid_moves()

        return current_moves == 0 and other_moves == 0

    def check_winner(self):
        if not self.check_draw():
            return False

        p1_count = np.sum(self.board == 1)
        p2_count = np.sum(self.board == 2)

        if p1_count > p2_count:
            self.winner = self.p1
        elif p2_count > p1_count:
            self.winner = self.p2
        else:
            self.winner = "-"

        return True
    
    def play_turn(self, move):
        if self.game_over:
            return "Game over."

        if not self.is_valid_move(move):
            return "Invalid move."

        self.make_move(move)

        if self.check_winner():
            self.game_over = True

            if self.winner == "-":
                return "Draw!"
            else:
                return f"{self.winner} wins!"

        if self.check_draw():
            self.game_over = True
            return "Draw!"

        return "Continue"

    #  DRAW 

    def draw(self, screen):
        board_rect = pygame.Rect(
            self.offset_x,
            self.offset_y,
            self.columns * self.cell_size,
            self.rows * self.cell_size
        )

        pygame.draw.rect(screen, EMPTY, board_rect)
        pygame.draw.rect(screen, (255,255,255), board_rect, 2)

        # Board
        for r in range(self.rows):
            for c in range(self.columns):
                rect = pygame.Rect(
                    self.offset_x + c*self.cell_size,
                    self.offset_y + r*self.cell_size,
                    self.cell_size,
                    self.cell_size
                )

                pygame.draw.rect(screen, EMPTY, rect)
                pygame.draw.rect(screen, (0,0,0), rect, 1)

                center = rect.center

                if self.board[r][c] == 1:
                    pygame.draw.circle(screen, BLACK, center, 30)
                elif self.board[r][c] == 2:
                    pygame.draw.circle(screen, WHITE, center, 30)

        # Highlight valid moves
        for r, c in self.valid_moves:
            rect = pygame.Rect(
                self.offset_x + c*self.cell_size,
                self.offset_y + r*self.cell_size,
                self.cell_size,
                self.cell_size
            )
            pygame.draw.circle(screen, HIGHLIGHT, rect.center, 8)

        black_count = np.sum(self.board == 1)
        white_count = np.sum(self.board == 2)


        font = pygame.font.Font(None, 40)

        # Turn text
        turn = f"{self.current}'s Turn"
        turn_text = font.render(turn, True, (255,255,255))
        screen.blit(turn_text, turn_text.get_rect(center=(WIDTH//2, 30)))

        # Score display
        score_text = f"Black: {black_count}  White: {white_count}"
        score_surface = font.render(score_text, True, (200,200,200))
        screen.blit(score_surface, score_surface.get_rect(center=(WIDTH//2, 70)))

        # Game over
        if self.game_over:
            if self.winner == "-":
                win_text = "Draw"
            else:
                win_text = f"Winner: {self.winner}"
            text = font.render(win_text, True, (255,255,0))
            screen.blit(text, text.get_rect(center=(WIDTH//2, HEIGHT-30)))

        if self.hover_pos:
            r, c = self.hover_pos

            if (r, c) in self.valid_moves:
                rect = pygame.Rect(
                    self.offset_x + c*self.cell_size,
                    self.offset_y + r*self.cell_size,
                    self.cell_size,
                    self.cell_size
                )

                # Create transparent surface
                preview = pygame.Surface((self.cell_size, self.cell_size), pygame.SRCALPHA)

                if self.get_player_id() == 1:
                    color = (30, 30, 30, 150)  
                else:
                    color = (240, 240, 240, 150) 

                pygame.draw.circle(preview, color, (self.cell_size//2, self.cell_size//2), 30)

                screen.blit(preview, (rect.x, rect.y))
                
    def handle_event(self, event):
        if event["type"] == "MOVE":
            x, y = event["pos"]

            col = (x - self.offset_x) // self.cell_size
            row = (y - self.offset_y) // self.cell_size

            if 0 <= row < 8 and 0 <= col < 8 and not self.game_over:
                self.hover_pos = (row, col)
            else:
                self.hover_pos = None

        elif event["type"] == "CLICK":
            x, y = event["pos"]

            col = (x - self.offset_x) // self.cell_size
            row = (y - self.offset_y) // self.cell_size

            if 0 <= row < 8 and 0 <= col < 8:
                print(self.play_turn((row, col)))