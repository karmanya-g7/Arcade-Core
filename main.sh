#!/bin/bash

# Menu options array
options=( "Login" "Register" "Exit" )

# Track currently selected menu item
selected=0

# Main menu loop
while true; do
    tput clear

    tput setaf 2    # Set text color to green
    echo "=== Arcade Core ==="
    tput sgr0   # Reset color

    # Display menu items with highlight on selected option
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
                    echo "Login selected"
                    ;;
                1)
                    echo "Register selected"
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

