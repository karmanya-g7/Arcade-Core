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

    name = name.lower().replace(" ", "")

    # normalize variants
    # This added cuz Class name is different from display name
    if name in ["connectfour", "connect4"]:
        return "connect4"

    if name in ["tictactoe", "tic-tac-toe"]:
        return "tictactoe"

    return name
 
# Was trying to use "seaborn-darkgrid" but realized that this will run on a 
# barebones linux system so need a fallback
def _set_plot_style():
    """Choose a safe plotting style with fallbacks for minimal installs.

    Tries a list of preferred builtin styles, then falls back to explicit
    rcParams so plots render sensibly on bare matplotlib installations.
    """
    # prefer a dark style for better contrast in the UI
    preferred = ["seaborn-darkgrid", "dark_background"]
    for s in preferred:
        if s in plt.style.available:
            plt.style.use(s)
            return

    # Dark fallback for minimal installs
    plt.rcParams.update({
        "figure.facecolor": "#121212",
        "axes.facecolor": "#121212",
        "axes.edgecolor": "white",
        "axes.labelcolor": "white",
        "text.color": "white",
        "xtick.color": "white",
        "ytick.color": "white",
        "axes.grid": True,
        "grid.color": "#2a2a2a",
        "grid.linestyle": "-",
        "font.size": 10,
        "axes.titlesize": 12,
        "axes.labelsize": 10,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "legend.fontsize": 9,
    })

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

# Generates a bar chart of top 5 players by wins for a specific game or overall if no game specified
def generate_stats(game_name=None):
    try:
        winners = []
        normalized_game_name = normalize_game_name(game_name)

        with open(HISTORY_PATH, newline='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if normalized_game_name is None or normalize_game_name(row["game"]) == normalized_game_name:
                    winner = row["winner"]

                    # skip draws
                    if winner == "-" or not winner:
                        continue

                    winners.append(winner)


        win_count = Counter(winners).most_common(5)

        players = [p for p, _ in win_count]
        counts = [c for _, c in win_count]

        # handle no-data
        if not players:
            plt.figure(figsize=(6.5, 6))
            plt.text(0.5, 0.5, "No wins recorded yet", ha='center', va='center', fontsize=14)
            STATS_PATH.parent.mkdir(parents=True, exist_ok=True)
            plt.savefig(STATS_PATH, bbox_inches='tight')
            plt.close()
            return

        _set_plot_style()
        plt.figure(figsize=(6.5, 6))
        cmap = plt.get_cmap('tab10')
        colors = [cmap(i) for i in range(len(players))]

        bars = plt.bar(players, counts, color=colors, edgecolor='white', linewidth=0.8, alpha=0.8)

        # annotate counts above bars
        for bar, cnt in zip(bars, counts):
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width() / 2, height + 0.05, str(cnt), ha='center', va='bottom', fontsize=9)

        if game_name:
            plt.title(f"Top {len(players)} Players by Wins for {game_name}")
        else:
            plt.title(f"Top {len(players)} Players by Wins")

        plt.xlabel("Player")
        plt.ylabel("Wins")
        plt.ylim(0, max(counts) * 1.2 + 1)

        plt.tight_layout()
        plt.savefig(STATS_PATH, bbox_inches='tight')
        plt.close()

    except Exception as e:
        print("Stats error:", e)

# Displays the stats screen with options to view overall or game-specific leaderboards,
#  which call generate_stats with appropriate filters

def show_stats_screen(renderer, game_name=None):
    import pygame

    generate_stats(game_name)

    screen = renderer.screen
    clock = pygame.time.Clock()

    # Load image
    stats_img = pygame.image.load(STATS_PATH)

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

# Generates a pie chart of most played games overall, or filtered by game if game_name provided
def generate_most_played():
    try:
        games_list = []

        with open(HISTORY_PATH, newline='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                games_list.append(row["game"])

        game_count = Counter(games_list)

        # handle no-data
        if not game_count:
            plt.figure(figsize=(6, 4))
            plt.text(0.5, 0.5, "No play history yet", ha='center', va='center', fontsize=14)
            plt.savefig(STATS_PATH, bbox_inches='tight')
            plt.close()
            return

        # sort by popularity
        items = game_count.most_common()
        labels = [g for g, _ in items]
        sizes = [c for _, c in items]

        _set_plot_style()
        plt.figure(figsize=(6.5, 6))
        cmap = plt.get_cmap('tab20')
        colors = [cmap(i) for i in range(len(labels))]

        pie_result = plt.pie(
            sizes,
            labels=labels,
            autopct="%1.1f%%",
            startangle=140,
            colors=colors,
            wedgeprops={"edgecolor": "w", "linewidth": 0.8, "alpha": 0.85},
        )

        # matplotlib may return 2- or 3-item tuple depending on autopct
        texts = pie_result[1] if len(pie_result) > 1 else []
        autotexts = pie_result[2] if len(pie_result) > 2 else []

        for t in texts:
            t.set_fontsize(9)
        for a in autotexts:
            a.set_fontsize(9)

        plt.title("Most Played Games")
        plt.axis('equal')

        plt.tight_layout()
        plt.savefig(STATS_PATH, bbox_inches='tight')
        plt.close()

    except Exception as e:
        print("Error:", e)

# Generates a horizontal bar chart showing the player with most wins for each game, sorted by win count
def generate_most_wins_per_game():
    try:
        data = {}

        with open(HISTORY_PATH, newline='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                game = row["game"]
                winner = row["winner"]

                # skip draws
                if winner == "-" or not winner:
                    continue

                if game not in data:
                    data[game] = Counter()

                data[game][winner] += 1

        if not data:
            plt.figure(figsize=(6.5, 6))
            plt.text(0.5, 0.5, "No play history yet", ha='center', va='center', fontsize=14)
            plt.savefig(STATS_PATH, bbox_inches='tight')
            plt.close()
            return

        games = []
        max_wins = []
        labels = []

        for game, counter in data.items():
            player, wins = counter.most_common(1)[0]
            games.append(game)
            max_wins.append(wins)
            labels.append(player)

        # sort by wins descending for nicer layout
        combined = sorted(zip(max_wins, games, labels), reverse=True)
        max_wins_sorted, games_sorted, labels_sorted = zip(*combined)

        _set_plot_style()
        plt.figure(figsize=(6.5, 6))
        y_pos = list(range(len(games_sorted)))
        cmap = plt.get_cmap('tab10')
        colors = [cmap(i) for i in range(len(games_sorted))]

        plt.barh(y_pos, max_wins_sorted, color=colors, alpha=0.8)
        plt.yticks(y_pos, games_sorted)
        plt.xlabel('Wins')

        # annotate player names on the bars
        for i, (wins, player) in enumerate(zip(max_wins_sorted, labels_sorted)):
            plt.text(wins + 0.1, i, player, va='center', fontsize=9)

        plt.gca().invert_yaxis()
        plt.title('Top Player per Game')
        plt.tight_layout()
        plt.savefig(STATS_PATH, bbox_inches='tight')
        plt.close()

    except Exception as e:
        print("Error:", e)

# Displays the stats screen with options to view most played games or most wins per game
def show_game_stats_screen(renderer):
    import pygame

    screen = renderer.screen
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 36)

    options = ["Most Played Games", "Most Wins", "Back"]

    selected = 0

    # default graph
    generate_most_played()
    stats_img = pygame.image.load(STATS_PATH)

    while True:
        screen.fill((8, 8, 18))

        # LEFT MENU (supports mouse hover)
        rects = []
        mouse_pos = pygame.mouse.get_pos()
        for i, opt in enumerate(options):
            rect = pygame.Rect(50, 150 + i*80, 250, 50)

            hovered = rect.collidepoint(mouse_pos)
            if hovered:
                selected = i

            color = (0,255,160) if i == selected else (100,100,100)
            pygame.draw.rect(screen, color, rect, 2)

            text = font.render(opt, True, (255,255,255))
            screen.blit(text, text.get_rect(center=rect.center))

            rects.append((rect, opt))

        # RIGHT IMAGE
        screen.blit(stats_img, (350, 100))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                renderer.quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    selected = (selected - 1) % len(options)
                elif event.key == pygame.K_DOWN:
                    selected = (selected + 1) % len(options)
                elif event.key == pygame.K_RETURN:
                    opt = options[selected]

                    if opt == "Back":
                        return

                    elif opt == "Most Played Games":
                        generate_most_played()

                    elif opt == "Most Wins":
                        generate_most_wins_per_game()

                    stats_img = pygame.image.load(STATS_PATH)

            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()

                for rect, opt in rects:
                    if rect.collidepoint(pos):

                        if opt == "Back":
                            return

                        elif opt == "Most Played Games":
                            generate_most_played()

                        elif opt == "Most Wins":
                            generate_most_wins_per_game()

                        stats_img = pygame.image.load(STATS_PATH)

# Main game loop that runs until the game is over, then returns the finished game object for post-game options    
def run_game(game, renderer):
    while True:
        events = renderer.get_events()

        for event in events:
            if event["type"] == "QUIT":
                renderer.quit()

            game.handle_event(event)
        
        renderer.draw(game)

        if game.game_over:
            # show final state for a bit before exiting
            pygame.display.update()
            pygame.time.delay(2000)

            game.update_history()            
            return game

# Main menu loop handling game selection, stats viewing, and post-game options
while True:
    menu = Menu(screen, player1, player2)
    menu.draw()
    choice = menu.get_choice()

    # Not a game, so out here
    if choice == "Game Stats":
        show_game_stats_screen(renderer)
        continue

    # For redundancy
    if choice == "Exit":
        renderer.quit()
    
    while True:
        game = games[choice](player1, player2)
        run_game(game, renderer)

        # Post game loop
        while True:
            action = menu.post_game_options()

            if action == "Replay":
                break
            elif action == "Main Menu":
                break
            elif action == "View Stats":   
                show_stats_screen(renderer, choice)
                continue
            elif action == "Quit":
                renderer.quit()
        
        if action == "Main Menu":
            break