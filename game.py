from ui.menu import Menu
from ui.renderer import Renderer
from games.tictactoe import TicTacToe
from games.connect4 import Connect4
from games.othello import Othello
import sys

player1 = sys.argv[1]
player2 = sys.argv[2]

renderer = Renderer()

games = {"Tic Tac Toe": TicTacToe, "Connect Four": Connect4, "Othello": Othello}

def run_game(game, renderer):
    while True:
        events = renderer.get_events()

        for event in events:
            if event["type"] == "QUIT":
                renderer.quit()

            game.handle_event(event)
        
        renderer.draw(game)

        if game.game_over:
            game.update_history()
            return game

while True:
    menu = Menu()
    menu.draw()
    choice = menu.get_choice()  

    while True:
        game = games[choice](player1, player2)
        run_game(game, renderer)

        action = menu.post_game_options()

        if action == "Replay":
            continue
        elif action == "Main Menu":
            break
        elif action == "Quit":
            renderer.quit()