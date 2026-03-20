#!/bin/bash

main_menu() {
    # Menu options array
    local options=( "Login" "Register" "Exit" )

    # Track currently selected menu item
    local selected=0

    # Main menu loop
    while true; do
        tput clear

        tput setaf 2    # Set text color to green
        echo "=== Arcade Core ==="
        tput sgr0   # Reset color

        # Display menu items
        for i in "${!options[@]}"; do

            if [ $i -eq $selected ]; then
                echo -n "> "    # Highlight selected option
                tput setaf 2
                tput setab 250  # Set background color to grey
                echo "$((i+1)). ${options[i]}"
                tput sgr0
            else
                tput setaf 2
                echo "$((i+1)). ${options[i]}"
                tput sgr0
            fi

        done

        # Read single keystroke
        read -rsn1 key
        
        case "$key" in
            # Handle arrow keys
            $'\x1b')

                read -rsn2 -t 0.1 next_key
                if [[ "$next_key" == "[A" ]]; then
                    # Up arrow: move selection up
                    ((selected--))
                    if (( $selected < 0 )); then
                        selected=$((${#options[@]} - 1))
                    fi
                elif [[ "$next_key" == "[B" ]]; then
                    # Down arrow: move selection down
                    ((selected++))
                    if (( $selected >= ${#options[@]} )); then
                        selected=0
                    fi
                fi
                ;;
            # Handle Enter key
            "")

                case $selected in
                    0)
                        login_user
                        ;;
                    1)
                        register_user
                        ;;
                    2)
                        echo "Thank you for playing on Arcade Core! Goodbye!"
                        exit 0
                        ;;
                esac
                read -n1 -s -r -p "Press any key to continue..."
                ;;
        esac

    done
}

login_user() {
    echo "=== User Login ==="
    
    while true; do
        echo "Player 1"
        read -p "Enter username: " username1

        # Validate username exists in users.tsv
        if ! check_username "$username1"; then
            echo "Username not found."
            read -p "Would you like to register? (y/n): " register_choice
            if [[ "$register_choice" =~ ^[Yy]$ ]]; then
                tput clear
                register_user
            fi
            continue
        fi

        read -s -p "Enter password: " password1
        echo

        # Hash the entered password
        password1_hash=$(echo -n "$password1" | sha256sum | awk '{print $1}')

        # Check credentials against users.tsv file
        if check_user "$username1" "$password1_hash"; then
            echo "Login successful! Welcome Player 1: $username1!"
            break
        else
            tput clear
            echo "Invalid password. Please try again."
        fi
    done

    while true; do
        echo "Player 2"
        read -p "Enter username: " username2

        # Validate username exists in users.tsv
        if ! check_username "$username2"; then
            echo "Username not found."
            read -p "Would you like to register? (y/n): " register_choice
            if [[ "$register_choice" =~ ^[Yy]$ ]]; then
                tput clear
                register_user
            fi
            continue
        fi

        # Ensure Player 2 is not the same as Player 1
        if [[ "$username2" == "$username1" ]]; then
            echo "Player 2 may not be the same as Player 1. Please try again."
            continue
        fi

        read -s -p "Enter password: " password2
        echo

        # Hash the entered password
        password2_hash=$(echo -n "$password2" | sha256sum | awk '{print $1}')

        # Check credentials against users.tsv file
        if check_user "$username2" "$password2_hash"; then
            echo "Login successful! Welcome Player 2: $username2!"
            break
        else
            tput clear
            echo "Invalid password. Please try again."
        fi
    done

    python3 game.py "$username1" "$username2"
}

register_user() {
    echo "=== User Registration ==="

    # Loop until a valid username is provided
    while true; do
        read -p "Enter username: " username

        # Validate username is not empty
        if [[ -z "$username" ]]; then
            echo "Username cannot be empty. Please try again."
        # Validate username contains only alphanumeric characters and underscores
        elif [[ ! "$username" =~ ^[a-zA-Z0-9_]+$ ]]; then
            echo "Username may contain only alphanumeric characters and/or underscores. Please try again."
        # Check if username already exists
        elif check_username "$username"; then
            echo "Username already exists. Please choose a different username."
        # Username is valid, exit loop
        else
            break
        fi
    done

    # Loop until passwords match and are not empty
    while true; do
        read -s -p "Enter password: " password
        echo
        read -s -p "Confirm password: " password_confirm
        echo

        # Validate passwords match
        if [[ "$password" != "$password_confirm" ]]; then
            echo "Passwords do not match. Please try again."
        # Validate password is not empty
        elif [[ -z "$password" ]]; then
            echo "Password cannot be empty. Please try again."
        # Passwords are valid, exit loop
        else
            break
        fi
    done

    # Hash the password using SHA256
    password_hash=$(echo -n "$password" | sha256sum | awk '{print $1}')

    # Append new user credentials to users.tsv file
    echo -e "$username\t$password_hash" >> users.tsv
}


check_username() {
    awk -F '\t' -v user="$1" '$1 == user {found=1; exit} END {exit (found ? 0 : 1)}' users.tsv
}

check_user() {
    awk -F '\t' -v user="$1" -v pwd="$2" '$1 == user && $2 == pwd {found=1; exit} END {exit (found ? 0 : 1)}' users.tsv
}

main_menu
