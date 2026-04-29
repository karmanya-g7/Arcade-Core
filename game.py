import pygame

from ui.menu import Menu
from ui.renderer import Renderer
from games.tictactoe import TicTacToe
from games.connect4 import Connect4
from games.othello import Othello
from games.checkers import Checkers
import subprocess
import matplotlib.pyplot as plt
import csv
from collections import Counter
import sys

player1 = sys.argv[1]
player2 = sys.argv[2]

pygame.init()
screen = pygame.display.set_mode((1024, 800))
pygame.display.set_caption("Arcade Core")

renderer = Renderer(screen)

games = {
    "Tic Tac Toe": TicTacToe,
    "Connect Four": Connect4,
    "Othello": Othello,
    "Checkers": Checkers
}

def show_stats():
    try:
        winners = []
        games = []

        with open("history.csv", newline='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                winners.append(row["winner"])
                games.append(row["game"])

        # ---- Top 5 Players ----
        win_count = Counter(winners).most_common(5)

        players = [p for p, _ in win_count]
        counts = [c for _, c in win_count]

        plt.figure()
        plt.bar(players, counts)
        plt.title("Top 5 Players by Wins")
        plt.xlabel("Player")
        plt.ylabel("Wins")

        # ---- Most Played Games ----
        game_count = Counter(games)

        labels = list(game_count.keys())
        sizes = list(game_count.values())

        plt.figure()
        plt.pie(sizes, labels=labels, autopct="%1.1f%%")
        plt.title("Most Played Games")

        plt.show()

    except Exception as e:
        print("Matplotlib error:", e)

    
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

            subprocess.run(["bash", "leaderboard.sh"])

            show_stats()

            return game

while True:
    menu = Menu(screen, player1, player2)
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