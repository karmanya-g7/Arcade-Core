from ui.menu import Menu
from ui.renderer import Renderer
from games.tictactoe import TicTacToe
from games.connect4 import Connect4
from games.othello import Othello
import sys

player1 = sys.argv[1]
player2 = sys.argv[2]

menu = Menu()
menu.draw()
choice = menu.get_choice()
games = {"Tic Tac Toe": TicTacToe, "Connect Four": Connect4, "Othello": Othello}

def run_game(game, renderer):
    while True:
        events = renderer.get_events()

        for event in events:
            if event["type"] == "QUIT":
                renderer.quit()

            game.handle_event(event)
        
        renderer.draw(game)

renderer = Renderer()
game = games[choice](player1, player2)

run_game(game, renderer)

# if choice == "Tic Tac Toe":  # Tic Tac Toe
#     game = TicTacToe(player1, player2)
#     renderer = Renderer()

#     while True:
#         events = renderer.get_events()

#         WIDTH, HEIGHT = 800, 800
#         CELL_SIZE = 60
#         OFFSET_X = 100
#         OFFSET_Y = 100

#         for event in events:
#             if event["type"] == "QUIT":
#                 renderer.quit()

#             elif event["type"] == "CLICK":
#                 x, y = event["pos"]

#                 col = (x - OFFSET_X) // CELL_SIZE
#                 row = (y - OFFSET_Y) // CELL_SIZE

#                 if 0 <= row < game.rows and 0 <= col < game.columns:
#                     result = game.play_turn((row, col))
#                     print(result)

#             elif event["type"] == "MOVE":
#                 x, y = event["pos"]

#                 col = (x - OFFSET_X) // CELL_SIZE
#                 row = (y - OFFSET_Y) // CELL_SIZE

#                 if 0 <= row < game.rows and 0 <= col < game.columns:
#                     game.hover_pos = (row, col)
#                 else:
#                     game.hover_pos = None

#         renderer.draw(game)
# elif choice == "Connect Four":
#     game = Connect4(player1, player2)
#     renderer = Renderer()

#     while True:
#         events = renderer.get_events()

#         WIDTH, HEIGHT = 800, 800
#         CELL_SIZE = 80
#         OFFSET_X = (WIDTH - game.columns * CELL_SIZE) // 2

#         for event in events:
#             if event["type"] == "QUIT":
#                 renderer.quit()

#             elif event["type"] == "CLICK":
#                 x, y = event["pos"]
#                 col = (x - OFFSET_X) // CELL_SIZE

#                 if 0 <= col < game.columns:
#                     result = game.play_turn(col)
#                     print(result)

#             elif event["type"] == "MOVE":
#                 x, _ = event["pos"]
#                 col = (x - OFFSET_X) // CELL_SIZE

#                 if 0 <= col < game.columns:
#                     game.hover_col = col
#                 else:
#                     game.hover_col = None

#         renderer.draw(game)

# elif choice == "Othello":
#     game = Othello(player1, player2)
#     renderer = Renderer()

#     CELL_SIZE = 80
#     OFFSET_X = (800 - 8*CELL_SIZE)//2
#     OFFSET_Y = (800 - 8*CELL_SIZE)//2

#     while True:
#         events = renderer.get_events()

#         for event in events:
#             if event["type"] == "QUIT":
#                 renderer.quit()

#             elif event["type"] == "MOVE":
#                 x, y = event["pos"]

#                 col = (x - OFFSET_X) // CELL_SIZE
#                 row = (y - OFFSET_Y) // CELL_SIZE

#                 if 0 <= row < 8 and 0 <= col < 8:
#                     if not game.game_over:
#                         game.hover_pos = (row, col)
#                     else:
#                         game.hover_pos = None
#                 else:
#                     game.hover_pos = None

                

#             elif event["type"] == "CLICK":
#                 x, y = event["pos"]

#                 col = (x - OFFSET_X)//CELL_SIZE
#                 row = (y - OFFSET_Y)//CELL_SIZE

#                 if 0 <= row < 8 and 0 <= col < 8:
#                     print(game.play_turn((row, col)))

#         renderer.draw(game)