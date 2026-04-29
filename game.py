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
from pathlib import Path

player1 = sys.argv[1]
player2 = sys.argv[2]

PROJECT_ROOT = Path(__file__).resolve().parent
HISTORY_PATH = PROJECT_ROOT / "history.csv"
STATS_PATH = PROJECT_ROOT / "assets" / "img" / "stats.png"

# Done cuz I didn't know the format in history.csv
def normalize_game_name(name):
    if name is None:
        return None
    return "".join(name.split()).lower()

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

def generate_stats(game_name=None):
    try:
        winners = []
        normalized_game_name = normalize_game_name(game_name)

        with open(HISTORY_PATH, newline='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if normalized_game_name is None or normalize_game_name(row["game"]) == normalized_game_name:
                    winners.append(row["winner"])

        win_count = Counter(winners).most_common(5)

        players = [p for p, _ in win_count]
        counts = [c for _, c in win_count]

        plt.figure(figsize=(8, 6))
        plt.bar(players, counts)
        if game_name:
            plt.title(f"Top 5 Players by Wins for {game_name}")
        else:
            plt.title("Top 5 Players by Wins")
        plt.xlabel("Player")
        plt.ylabel("Wins")

        plt.tight_layout()
        STATS_PATH.parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(STATS_PATH)
        plt.close()

    except Exception as e:
        print("Stats error:", e)

def show_stats_screen(renderer, game_name=None):
    import pygame

    generate_stats(game_name)

    screen = renderer.screen
    clock = pygame.time.Clock()

    # Load image
    stats_img = pygame.image.load(STATS_PATH)
    stats_img = pygame.transform.scale(stats_img, (700, 600))

    font = pygame.font.Font(None, 36)

    mode = "main"  # or "leaderboard"

    while True:
        screen.fill((8, 8, 18))

        # stats image (left)
        screen.blit(stats_img, (40, 100))

        # right panel
        panel_x = 780

        if mode == "main":
            options = ["Back", "Leaderboard"]
        else:
            options = ["Wins", "Losses", "Ratio"]

        rects = []

        for i, opt in enumerate(options):
            rect = pygame.Rect(panel_x, 150 + i*80, 200, 50)

            pygame.draw.rect(screen, (0,255,160), rect, 2)

            text = font.render(opt, True, (255,255,255))
            screen.blit(text, text.get_rect(center=rect.center))

            rects.append((rect, opt))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                renderer.quit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()

                for rect, opt in rects:
                    if rect.collidepoint(pos):

                        # MAIN
                        if mode == "main":
                            if opt == "Back":
                                return
                            elif opt == "Leaderboard":
                                mode = "leaderboard"

                        # LEADERBOARD
                        else:
                            metric = opt.lower()
                            subprocess.run(["bash", "leaderboard.sh", metric])
                            mode = "main"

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
        elif action == "View Stats":   
            show_stats_screen(renderer, choice)
            continue
        elif action == "Quit":
            renderer.quit()