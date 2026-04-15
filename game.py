from ui.menu import Menu
from ui.renderer import Renderer
from games.tictactoe import TicTacToe
from games.connect4 import Connect4
import sys

player1 = sys.argv[1]
player2 = sys.argv[2]

menu = Menu()
menu.draw()
choice = menu.get_choice()


if choice == "Tic Tac Toe":  # Tic Tac Toe
    game = TicTacToe(player1, player2)
    renderer = Renderer()

    while True:
        events = renderer.get_events()

        WIDTH, HEIGHT = 800, 800
        CELL_SIZE = 60
        OFFSET_X = 100
        OFFSET_Y = 100

        for event in events:
            if event["type"] == "QUIT":
                renderer.quit()

            elif event["type"] == "CLICK":
                x, y = event["pos"]

                col = (x - OFFSET_X) // CELL_SIZE
                row = (y - OFFSET_Y) // CELL_SIZE

                if 0 <= row < game.rows and 0 <= col < game.columns:
                    result = game.play_turn((row, col))
                    print(result)

            elif event["type"] == "MOVE":
                x, y = event["pos"]

                col = (x - OFFSET_X) // CELL_SIZE
                row = (y - OFFSET_Y) // CELL_SIZE

                if 0 <= row < game.rows and 0 <= col < game.columns:
                    game.hover_pos = (row, col)
                else:
                    game.hover_pos = None

        renderer.draw(game)
elif choice == "Connect Four":
    game = Connect4(player1, player2)
    renderer = Renderer()

    while True:
        events = renderer.get_events()

        WIDTH, HEIGHT = 800, 800
        CELL_SIZE = 80
        OFFSET_X = (WIDTH - game.columns * CELL_SIZE) // 2

        for event in events:
            if event["type"] == "QUIT":
                renderer.quit()

            elif event["type"] == "CLICK":
                x, y = event["pos"]
                col = (x - OFFSET_X) // CELL_SIZE

                if 0 <= col < game.columns:
                    result = game.play_turn(col)
                    print(result)

            elif event["type"] == "MOVE":
                x, _ = event["pos"]
                col = (x - OFFSET_X) // CELL_SIZE

                if 0 <= col < game.columns:
                    game.hover_col = col
                else:
                    game.hover_col = None

        renderer.draw(game)