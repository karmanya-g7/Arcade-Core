#!/bin/bash

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SORT_METRIC="${1:-ratio}"
FILE="$SCRIPT_DIR/history.csv"

if [[ ! -s "$FILE" ]]; then
	echo "No game records found."
	exit 0
fi

# Build rows as tab-separated values: game, player, wins, losses, ratio
# trim extracts fields basd on header index.
# SUBSEP used to create keys for associative arrays
rows=$(awk -F',' '
function trim(s) {
	gsub(/^[[:space:]]+|[[:space:]]+$/, "", s)
	return s
}

NR == 1 {
	for (i = 1; i <= NF; i++) {
		col = tolower(trim($i))
		if (col == "winner") winner_idx = i
		else if (col == "loser") loser_idx = i
		else if (col == "date") date_idx = i
		else if (col == "game") game_idx = i
	}

	if (!winner_idx) winner_idx = 1
	if (!loser_idx) loser_idx = 2
	if (!date_idx) date_idx = 3
	if (!game_idx) game_idx = 4
	next
}

{
	winner = trim($(winner_idx))
	loser = trim($(loser_idx))
	date = trim($(date_idx))
	game = trim($(game_idx))

	# Skip malformed rows that do not contain required fields.
	if (winner == "" || loser == "" || date == "" || game == "") {
		next
	}

	win_key = game SUBSEP winner
	loss_key = game SUBSEP loser

	wins[win_key]++
	losses[loss_key]++
	players[win_key] = 1
	players[loss_key] = 1
}

END {
	for (k in players) {
		split(k, parts, SUBSEP)
		game = parts[1]
		player = parts[2]

		w = wins[k] + 0
		l = losses[k] + 0

		if (l == 0) {
			if (w > 0) {
				ratio = w
			} else {
				ratio = 0
			}
		} else {
			ratio = w / l
		}

		printf "%s\t%s\t%d\t%d\t%.6f\n", game, player, w, l, ratio
	}
}
' "$FILE")

if [[ -z "$rows" ]]; then
	echo "No game records found."
	exit 0
fi

case "$SORT_METRIC" in
	wins)
		sorted_rows=$(printf "%s\n" "$rows" | sort -t $'\t' -k3,3nr -k1,1 -k2,2)
		;;
	losses)
		sorted_rows=$(printf "%s\n" "$rows" | sort -t $'\t' -k4,4nr -k1,1 -k2,2)
		;;
	*)
		sorted_rows=$(printf "%s\n" "$rows" | sort -t $'\t' -k5,5nr -k1,1 -k2,2)
		;;
esac

tput bold
tput setaf 6
echo "==================== LEADERBOARD ===================="
tput sgr0

printf "%-14s | %-16s | %4s | %6s | %8s\n" "Game" "Player" "Wins" "Losses" "Ratio"

while IFS=$'\t' read -r game player wins losses ratio; do
	[[ -z "$game" ]] && continue
	printf "%-14s | %-16s | %4d | %6d | %8.3f\n" "$game" "$player" "$wins" "$losses" "$ratio"
done <<< "$sorted_rows"
