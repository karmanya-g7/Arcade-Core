import numpy as np

class Game:
    def __init__(self, p1, p2, rows, columns, dtype=int):
        self.p1 = p1
        self.p2 = p2
        self.current = p1

        self.rows = rows
        self.columns = columns

        self.board = np.zeros((rows, columns), dtype=dtype)
        self.game_over = False
    
    def switch_turn(self):
        self.current = self.p1 if self.current == self.p2 else self.p2
    
    def get_player_id(self):
        return 1 if self.current == self.p1 else 2

    def check_winner(self):
        raise NotImplementedError("This method should be implemented by subclasses")
    
    def check_draw(self):
        raise NotImplementedError("This method should be implemented by subclasses")
    
    def make_move(self, move):
        raise NotImplementedError("This method should be implemented by subclasses")
    
    def is_valid_move(self, move):
        raise NotImplementedError("This method should be implemented by subclasses")
    
    def play_turn(self, move):
        if self.game_over:
            return "Game over."
        
        if not self.is_valid_move(move):
            return "Invalid move."
        
        self.make_move(move)
        
        if self.check_winner():
            self.game_over = True
            self.winner = self.current   # store winner
            return f"{self.current} wins!"
        elif self.check_draw():
            self.game_over = True
            return "Draw!"
        else:
            self.switch_turn()
            return "Continue"    
