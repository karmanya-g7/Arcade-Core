#!/bin/bash

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
USERS_FILE="$SCRIPT_DIR/users.tsv"
GAME_FILE="$SCRIPT_DIR/game.py"

# UI layout and state
HEADER_HEIGHT=3
BODY_START_ROW=5
MENU_SELECTED=0
# Active subtitle for auth screen header.
ACTIVE_AUTH_LABEL=""
KEY_REPEAT_MS=60
RENDER_MIN_MS=50
CACHED_FOOTER_TEXT=""

# Fixed BODY canvas rows
TITLE_ROW=$BODY_START_ROW
INFO_ROW=$((BODY_START_ROW + 1))
MENU_ROW_START=$((BODY_START_ROW + 2))
USERNAME_ROW=$((BODY_START_ROW + 4))
PASSWORD_ROW=$((BODY_START_ROW + 5))
CONFIRM_PASSWORD_ROW=$((BODY_START_ROW + 6))
REGISTER_CHOICE_ROW=$((BODY_START_ROW + 7))
STATUS_ROW=$((BODY_START_ROW + 8))
REGISTER_HINT_ROW=$((BODY_START_ROW + 9))
ERROR_ROW=$((BODY_START_ROW + 10))

# Initialization
init() {
    # Create users.tsv file if it doesn't exist
    if [ ! -f "$USERS_FILE" ]; then
        touch "$USERS_FILE"
    fi

    # Check if python3 is installed
    if ! command -v python3 &> /dev/null; then
        tput setaf 1 >&2   # Set text color to red
        echo "Error: python3 is not installed." >&2
        tput sgr0 >&2  # Reset color
        exit 1
    fi

    # Check if pygame is installed for game launch
    if ! python3 -c "import pygame" &> /dev/null; then
        tput setaf 1 >&2
        echo "Error: pygame is not installed for the active python3 environment." >&2
        echo "Run: python3 -m pip install pygame" >&2
        tput sgr0 >&2
        exit 1
    fi

    # Draw title screen on launch
    bash "$SCRIPT_DIR/title.sh"
}

center_text() {
    local text="$1"
    local width
    local pad

    # Get terminal width, default to 80 if unavailable
    width=$(tput cols 2>/dev/null || echo 80)
    # If text is longer than width, no centering
    if (( ${#text} >= width )); then
        echo "$text"
        return
    fi

    # Calculate left padding for centering
    pad=$(( (width - ${#text}) / 2 ))
    printf "%*s%s" "$pad" "" "$text"
}

draw_header() {
    local width
    local line

    # Create a line of '=' across the terminal width
    width=$(tput cols 2>/dev/null || echo 80)
    line=$(printf "%*s" "$width" "" | tr ' ' '=')

    # Render header with cyan color and bold text
    tput cup 0 0 >&2
    tput el >&2
    tput bold >&2
    tput setaf 6 >&2
    printf "%s\n" "$line" >&2

    tput cup 1 0 >&2
    tput el >&2
    printf "%s\n" "$(center_text "ARCADE CORE")" >&2

    tput cup 2 0 >&2
    tput el >&2
    printf "%s\n" "$line" >&2
    tput sgr0 >&2
}

footer_row() {
    local rows
    rows=$(tput lines 2>/dev/null || echo 24)
    echo $((rows - 1))
}

clamp_body_row() {
    local row="$1"
    local max_body_row

    max_body_row=$(( $(footer_row) - 1 ))
    if (( row < BODY_START_ROW )); then
        echo "$BODY_START_ROW"
        return
    fi

    if (( row > max_body_row )); then
        echo "$max_body_row"
        return
    fi

    echo "$row"
}

write_body_row() {
    local row
    local col="$2"
    local text="$3"
    local tone="${4:-normal}"

    row=$(clamp_body_row "$1")
    tput cup "$row" "$col" >&2
    tput el >&2

    case "$tone" in
        title)
            tput bold >&2
            tput setaf 2 >&2
            ;;
        info)
            tput setaf 3 >&2
            ;;
        error)
            tput setaf 1 >&2
            ;;
        dim)
            tput dim >&2
            tput setaf 3 >&2
            ;;
    esac

    printf "%s" "$text" >&2
    tput sgr0 >&2
}

# Clear only the BODY canvas, never footer/header
clear_body() {
    local row
    local max_body_row

    max_body_row=$(( $(footer_row) - 1 ))
    for ((row = BODY_START_ROW; row <= max_body_row; row++)); do
        tput cup "$row" 0 >&2
        tput el >&2
    done
}

draw_footer() {
    local footer_text="$1"
    local footer_r

    # Skip redraw if footer content has not changed
    if [[ "$footer_text" == "$CACHED_FOOTER_TEXT" ]]; then
        return
    fi
    CACHED_FOOTER_TEXT="$footer_text"

    # Last row of terminal for footer
    footer_r=$(footer_row)

    # Go to footer row, clear it, and print footer text in dim yellow
    tput cup "$footer_r" 0 >&2
    tput el >&2
    if [[ -n "$footer_text" ]]; then
        tput dim >&2
        tput setaf 3 >&2
        printf "%s" "$footer_text" >&2
        tput sgr0 >&2
    fi
}

# Central Renderer: Clears screen and draws header, body content, and footer
render_screen() {
    local content_function="$1"
    local footer_text="${2:-}"
    local clear_mode="${3:-full}"

    # Full clear only on major screen transitions
    if [[ "$clear_mode" == "full" ]]; then
        tput clear >&2
    fi

    # New screen transition should repaint footer
    CACHED_FOOTER_TEXT=""

    # Header stays fixed; body is the dynamic section
    draw_header
    clear_body

    # Check if function exists and then render its output in body
    if declare -F "$content_function" >/dev/null; then
        "$content_function"
    fi

    draw_footer "$footer_text"
}

print_error() {
    write_body_row "$ERROR_ROW" 0 "$1" "error"
}

print_info() {
    write_body_row "$STATUS_ROW" 0 "$1" "info"
}

draw_main_menu_body() {
    local options=( "Login" "Register" "Exit" )
    local i

    display_header "Main Menu"

    for i in "${!options[@]}"; do
        draw_menu_item "$i"
    done
}

draw_menu_item() {
    local i="$1"
    local options=( "Login" "Register" "Exit" )
    local start_row="$MENU_ROW_START"

    if (( i < 0 || i >= ${#options[@]} )); then
        return
    fi

    tput cup $((start_row + i)) 4 >&2
    tput el >&2

    # Highlight selected menu item with cyan background and bold text
    if [[ $i -eq $MENU_SELECTED ]]; then
        tput bold >&2
        tput setab 6 >&2
        tput setaf 0 >&2
        printf "  > %-18s" "${options[i]}" >&2
        tput sgr0 >&2
    else
        printf "    %s" "${options[i]}" >&2
    fi
}

draw_login_screen_body() {
    display_header "User Login"
    write_body_row "$INFO_ROW" 0 "Authenticate Player 1 and Player 2 to continue." "info"
    write_body_row "$STATUS_ROW" 0 "" "normal"
    write_body_row "$ERROR_ROW" 0 "" "normal"
}

draw_register_screen_body() {
    display_header "User Registration"
    write_body_row "$INFO_ROW" 0 "Create a username and password for your account." "info"
    write_body_row "$STATUS_ROW" 0 "" "normal"
    write_body_row "$ERROR_ROW" 0 "" "normal"
}

draw_auth_screen_body() {
    display_header "$ACTIVE_AUTH_LABEL"
    write_body_row "$INFO_ROW" 0 "Enter credentials. If username is missing, choose y to register." "info"
    write_body_row "$STATUS_ROW" 0 "" "normal"
    write_body_row "$REGISTER_HINT_ROW" 0 "" "normal"
    write_body_row "$ERROR_ROW" 0 "" "normal"
}

display_header() {
    local title="$1"
    write_body_row "$TITLE_ROW" 0 "=== $title ===" "title"
}

# Main function
main() {
    local choice
    local credentials
    local login_status
    local usernames
    local registered_username
    local register_status

    init

    while true; do
        choice=$(main_menu)

        case "$choice" in
            login)
                # Login and get player credentials
                credentials=$(login_user)
                login_status=$?

                # Check if login was successful and launch game
                if [[ $login_status -eq 0 && -n "$credentials" ]]; then
                    usernames=($credentials)
                    game_launcher "${usernames[0]}" "${usernames[1]}"
                fi
                ;;
            register)
                # Register new user. On success return to main menu
                registered_username=$(register_user)
                register_status=$?
                if [[ $register_status -eq 0 && -n "$registered_username" ]]; then
                    print_info "Registration complete. Choose Login to start a game."
                    sleep 0.5
                fi
                ;;
            exit)
                exit_game
                ;;
        esac
    done
}

# Main menu: Options and navigation
main_menu() {
    # Track currently selected menu item
    local selected=0
    local previous_selected=-1
    local key
    local next_key
    local now_ms
    local last_nav_ms=0
    local last_render_ms=0

    # Initial screen render for menu
    MENU_SELECTED=$selected
    render_screen draw_main_menu_body "Use Up/Down arrows to navigate, Enter to select." "full"
    previous_selected=$selected
    last_render_ms=$(date +%s%3N)

    while true; do
        # Read single keystroke
        read -rsn1 key

        case "$key" in
            # Handle arrow keys
            $'\x1b')
                read -rsn2 -t 0.1 next_key
                if [[ "$next_key" == "[A" || "$next_key" == "[B" ]]; then
                    now_ms=$(date +%s%3N)

                    # Limit navigation rate so key-repeat backlog does not overshoot.
                    if (( now_ms - last_nav_ms >= KEY_REPEAT_MS )); then
                        if [[ "$next_key" == "[A" ]]; then
                            # Up arrow: move selection up
                            ((selected--))
                            if (( selected < 0 )); then
                                selected=2
                            fi
                        else
                            # Down arrow: move selection down
                            ((selected++))
                            if (( selected >= 3 )); then
                                selected=0
                            fi
                        fi
                        last_nav_ms=$now_ms
                    fi

                    # Drain queued bytes when key held to prevent backlog
                    while IFS= read -rsn1 -t 0 _; do :; done 2>/dev/null || true
                fi
                ;;
            # Handle Enter key
            "")
                case $selected in
                    0)
                        echo "login"
                        return
                        ;;
                    1)
                        echo "register"
                        return
                        ;;
                    2)
                        echo "exit"
                        return
                        ;;
                esac
                ;;
        esac

        # Redraw only when selection changed to reduce flicker
        if [[ $selected -ne $previous_selected ]]; then
            now_ms=$(date +%s%3N)

            # Render rate capped independently from input rate
            if (( now_ms - last_render_ms >= RENDER_MIN_MS )); then
                MENU_SELECTED=$selected
                draw_menu_item "$previous_selected"
                draw_menu_item "$selected"
                previous_selected=$selected
                last_render_ms=$now_ms
            fi
        fi
    done
}

login_or_register_player() {
    local label="$1"
    local username
    local auth_status

    # authenticate_user returns username to stdout and status via exit code
    username=$(authenticate_user "$label")
    auth_status=$?

    if [[ $auth_status -eq 0 ]]; then
        echo "$username"
        return 0
    fi

    if [[ $auth_status -eq 2 ]]; then
        # Status 2 => user asked to register from auth screen
        username=$(register_user)
        if [[ $? -eq 0 && -n "$username" ]]; then
            echo "$username"
            return 0
        fi
    fi

    return 1
}

login_user() {
    local player1
    local player2

    render_screen draw_login_screen_body "Tip: Player 2 must be different from Player 1." "full"

    # Authenticate first player
    player1=$(login_or_register_player "Player 1")
    if [[ $? -ne 0 ]]; then
        return 1
    fi
    print_info "Login successful: Welcome $player1!"
    sleep 0.5

    # Authenticate second player (Ensure different username)
    while true; do
        player2=$(login_or_register_player "Player 2")
        if [[ $? -ne 0 ]]; then
            return 1
        fi

        if [[ "$player2" != "$player1" ]]; then
            print_info "Login successful: Welcome $player2!"
            sleep 0.5
            break
        fi

        print_error "Player 2 cannot be the same as Player 1. Please try again."
    done

    # Return Players
    echo "$player1" "$player2"
}

authenticate_user() {
    local label="$1"
    local username
    local password
    local password_hash
    local register_choice

    # Set screen subtitle
    ACTIVE_AUTH_LABEL="$label"
    render_screen draw_auth_screen_body "Use only letters, numbers, and underscores for usernames." "full"

    # Render auth body and loop until either login successful or user opts to register
    while true; do
        write_body_row "$REGISTER_CHOICE_ROW" 0 "" "normal"
        write_body_row "$REGISTER_HINT_ROW" 0 "" "normal"
        username=$(get_username "$USERNAME_ROW")

        if ! validate_username_format "$username"; then
            print_error "Invalid username format. Use only letters, numbers, and underscores."
            continue
        fi

        if ! user_exists "$username"; then
            write_body_row "$REGISTER_CHOICE_ROW" 0 "Would you like to register? (y/n): " "normal"
            read -r register_choice
            if [[ "$register_choice" =~ ^[Yy]$ ]]; then
                return 2
            fi

            write_body_row "$REGISTER_HINT_ROW" 0 "Try another username or choose y to register a new account." "info"
            write_body_row "$REGISTER_CHOICE_ROW" 0 "" "normal"
            continue
        fi

        write_body_row "$REGISTER_HINT_ROW" 0 "" "normal"
        write_body_row "$REGISTER_CHOICE_ROW" 0 "" "normal"
        password=$(get_password "Enter password: " "$PASSWORD_ROW")

        if [[ -z "$password" ]]; then
            print_error "Password cannot be empty. Please try again."
            continue
        fi

        password_hash=$(hash_password "$password")

        if check_user "$username" "$password_hash"; then
            echo "$username"
            return 0
        fi

        print_error "Invalid password. Please try again."
    done
}

register_user() {
    local username
    local password
    local confirm_password
    local password_hash

    render_screen draw_register_screen_body "Tip: Keep your password memorable and non-empty." "full"

    # Loop until valid username is provided
    while true; do
        username=$(get_username "$USERNAME_ROW")

        if ! validate_username_format "$username"; then
            print_error "Invalid username format. Use only letters, numbers, and underscores."
            continue
        elif user_exists "$username"; then
            print_error "Username already exists. Please choose a different one."
            continue
        else
            break
        fi
    done

    # Loop until passwords match and are not empty
    while true; do
        write_body_row "$PASSWORD_ROW" 0 "" "normal"
        write_body_row "$CONFIRM_PASSWORD_ROW" 0 "" "normal"
        password=$(get_password "Enter password: " "$PASSWORD_ROW")
        confirm_password=$(get_password "Confirm password: " "$CONFIRM_PASSWORD_ROW")

        if [[ -z "$password" ]]; then
            print_error "Password cannot be empty. Please try again."
        elif [[ "$password" != "$confirm_password" ]]; then
            print_error "Passwords do not match. Please try again."
        else
            break
        fi
    done

    # Hash password using SHA256
    password_hash=$(hash_password "$password")

    # Append new user credentials to users.tsv file
    echo -e "$username\t$password_hash" >> "$USERS_FILE"
    print_info "Registration successful: User $username created!"
    sleep 0.5
    echo "$username"
}

get_username() {
    local prompt_row="${1:-$USERNAME_ROW}"
    local username

    # Prompt into UI stream and echo only raw username to stdout
    write_body_row "$prompt_row" 0 "Enter username: " "normal"
    read username
    echo "$username"
}

get_password() {
    # Prompt passed as an argument, otherwise use default
    local prompt="${1:-Enter password: }"
    local prompt_row="${2:-$PASSWORD_ROW}"
    local password

    # Prompt into UI stream and echo only raw password to stdout
    write_body_row "$prompt_row" 0 "$prompt" "normal"
    read -s password
    echo "$password"
}

validate_username_format() {
    [[ "$1" =~ ^[a-zA-Z0-9_]+$ ]]
}

user_exists() {
    awk -F '\t' -v user="$1" '$1 == user {found=1; exit} END {exit (found ? 0 : 1)}' "$USERS_FILE"
}

check_user() {
    awk -F '\t' -v user="$1" -v pwd="$2" '$1 == user && $2 == pwd {found=1; exit} END {exit (found ? 0 : 1)}' "$USERS_FILE"
}

hash_password() {
    echo -n "$1" | sha256sum | awk '{print $1}'
}

game_launcher() {
    tput clear >&2
    echo "Launching game with players: $1 and $2" >&2
    python3 "$GAME_FILE" "$1" "$2";

    return 0
}

exit_game() {
    sleep 0.2
    tput clear >&2
    echo "Thank you for playing on Arcade Core! Goodbye!" >&2
    exit 0
}

main
