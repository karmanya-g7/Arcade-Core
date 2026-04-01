#!/bin/bash

WELCOME=(
    "██     ██ ██████ ██     ▄█████ ▄████▄ ██▄  ▄██ ██████"
    "██ ▄█▄ ██ ██▄▄   ██     ██     ██  ██ ██ ▀▀ ██ ██▄▄  "
    " ▀██▀██▀  ██▄▄▄▄ ██████ ▀█████ ▀████▀ ██    ██ ██▄▄▄▄"
)

TO=(
    "██████ ▄████▄ "
    "  ██   ██  ██ "
    "  ██   ▀████▀ "
)

frame1=(
    " █████╗ " 
    "██╔══██╗" 
    "███████║" 
    "██╔══██║" 
    "██║  ██║" 
    "╚═╝  ╚═╝"
)

frame2=(
    " █████╗ ██████╗ " 
    "██╔══██╗██╔══██╗" 
    "███████║██████╔╝" 
    "██╔══██║██╔══██╗" 
    "██║  ██║██║  ██║" 
    "╚═╝  ╚═╝╚═╝  ╚═╝"
)

frame3=(
    " █████╗ ██████╗  ██████╗" 
    "██╔══██╗██╔══██╗██╔════╝" 
    "███████║██████╔╝██║     " 
    "██╔══██║██╔══██╗██║     " 
    "██║  ██║██║  ██║╚██████╗" 
    "╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝"
)

frame4=(
    " █████╗ ██████╗  ██████╗ █████╗ " 
    "██╔══██╗██╔══██╗██╔════╝██╔══██╗" 
    "███████║██████╔╝██║     ███████║" 
    "██╔══██║██╔══██╗██║     ██╔══██║" 
    "██║  ██║██║  ██║╚██████╗██║  ██║" 
    "╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝"
)

frame5=(
    " █████╗ ██████╗  ██████╗ █████╗ ██████╗ " 
    "██╔══██╗██╔══██╗██╔════╝██╔══██╗██╔══██╗" 
    "███████║██████╔╝██║     ███████║██║  ██║" 
    "██╔══██║██╔══██╗██║     ██╔══██║██║  ██║" 
    "██║  ██║██║  ██║╚██████╗██║  ██║██████╔╝" 
    "╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚═════╝ "
)

frame6=(
    " █████╗ ██████╗  ██████╗ █████╗ ██████╗ ███████╗" 
    "██╔══██╗██╔══██╗██╔════╝██╔══██╗██╔══██╗██╔════╝" 
    "███████║██████╔╝██║     ███████║██║  ██║█████╗  " 
    "██╔══██║██╔══██╗██║     ██╔══██║██║  ██║██╔══╝  " 
    "██║  ██║██║  ██║╚██████╗██║  ██║██████╔╝███████╗" 
    "╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚═════╝ ╚══════╝"
)

frame7=(
    " █████╗ ██████╗  ██████╗ █████╗ ██████╗ ███████╗        " 
    "██╔══██╗██╔══██╗██╔════╝██╔══██╗██╔══██╗██╔════╝        " 
    "███████║██████╔╝██║     ███████║██║  ██║█████╗          " 
    "██╔══██║██╔══██╗██║     ██╔══██║██║  ██║██╔══╝          " 
    "██║  ██║██║  ██║╚██████╗██║  ██║██████╔╝███████╗        " 
    "╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚═════╝ ╚══════╝        "
)

frame7=(
    " █████╗ ██████╗  ██████╗ █████╗ ██████╗ ███████╗         ██████╗" 
    "██╔══██╗██╔══██╗██╔════╝██╔══██╗██╔══██╗██╔════╝        ██╔════╝" 
    "███████║██████╔╝██║     ███████║██║  ██║█████╗          ██║     " 
    "██╔══██║██╔══██╗██║     ██╔══██║██║  ██║██╔══╝          ██║     " 
    "██║  ██║██║  ██║╚██████╗██║  ██║██████╔╝███████╗        ╚██████╗" 
    "╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚═════╝ ╚══════╝         ╚═════╝"
)

frame9=(
    " █████╗ ██████╗  ██████╗ █████╗ ██████╗ ███████╗         ██████╗ ██████╗ " 
    "██╔══██╗██╔══██╗██╔════╝██╔══██╗██╔══██╗██╔════╝        ██╔════╝██╔═══██╗" 
    "███████║██████╔╝██║     ███████║██║  ██║█████╗          ██║     ██║   ██║" 
    "██╔══██║██╔══██╗██║     ██╔══██║██║  ██║██╔══╝          ██║     ██║   ██║" 
    "██║  ██║██║  ██║╚██████╗██║  ██║██████╔╝███████╗        ╚██████╗╚██████╔╝" 
    "╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚═════╝ ╚══════╝         ╚═════╝ ╚═════╝ "
)

frame10=(
    " █████╗ ██████╗  ██████╗ █████╗ ██████╗ ███████╗         ██████╗ ██████╗ ██████╗ " 
    "██╔══██╗██╔══██╗██╔════╝██╔══██╗██╔══██╗██╔════╝        ██╔════╝██╔═══██╗██╔══██╗" 
    "███████║██████╔╝██║     ███████║██║  ██║█████╗          ██║     ██║   ██║██████╔╝" 
    "██╔══██║██╔══██╗██║     ██╔══██║██║  ██║██╔══╝          ██║     ██║   ██║██╔══██╗" 
    "██║  ██║██║  ██║╚██████╗██║  ██║██████╔╝███████╗        ╚██████╗╚██████╔╝██║  ██║" 
    "╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚═════╝ ╚══════╝         ╚═════╝ ╚═════╝ ╚═╝  ╚═╝"
)

frame11=(
    " █████╗ ██████╗  ██████╗ █████╗ ██████╗ ███████╗         ██████╗ ██████╗ ██████╗ ███████╗" 
    "██╔══██╗██╔══██╗██╔════╝██╔══██╗██╔══██╗██╔════╝        ██╔════╝██╔═══██╗██╔══██╗██╔════╝" 
    "███████║██████╔╝██║     ███████║██║  ██║█████╗          ██║     ██║   ██║██████╔╝█████╗  " 
    "██╔══██║██╔══██╗██║     ██╔══██║██║  ██║██╔══╝          ██║     ██║   ██║██╔══██╗██╔══╝  " 
    "██║  ██║██║  ██║╚██████╗██║  ██║██████╔╝███████╗        ╚██████╗╚██████╔╝██║  ██║███████╗" 
    "╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚═════╝ ╚══════╝         ╚═════╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝"
)

frames=(frame1 frame2 frame3 frame4 frame5 frame6 frame7 frame8 frame9 frame10 frame11)

print_centered_text() {
    local text="$1"
    local width=$(tput cols 2>/dev/null || echo 80)
    local len=${#text}
    local pad=$(( (width - len) / 2 ))
    printf "%*s%s\n" $pad "" "$text"
}

print_vertical_padding() {
    local num_lines="$1"
    local height=$(tput lines 2>/dev/null || echo 24)
    local padding=$(( (height - num_lines) / 2 ))
    padding=$(( padding > 0 ? padding : 0 ))
    for ((i = 0; i < padding; i++)); do
        echo
    done
}

print_block() {
    local -a lines=("$@")
    local line
    print_vertical_padding "${#lines[@]}"
    for line in "${lines[@]}"; do
        print_centered_text "$line"
    done
}

print_block_fixed_pad() {
    local pad="$1"
    local content_width="$2"
    shift 2

    local -a lines=("$@")
    local line
    print_vertical_padding "${#lines[@]}"
    for line in "${lines[@]}"; do
        printf "%*s%-*s\n" "$pad" "" "$content_width" "$line"
    done
}

get_frame_width() {
    local frame_name="$1"
    local max_width=0
    local line

    declare -n frame_ref="$frame_name"
    for line in "${frame_ref[@]}"; do
        if ((${#line} > max_width)); then
            max_width=${#line}
        fi
    done

    echo "$max_width"
}

animate_disintegrate() {
    local hold_time="$1"
    local frame_delay="$2"
    local color="$3"
    local wait_after="$4"
    shift 4

    local -a lines=("$@")
    local -a positions=()
    local line
    local li
    local ci
    local ch

    # Collect pos of all non-space chars in array as "line_ind:char_ind"
    for li in "${!lines[@]}"; do
        line="${lines[$li]}"
        for ((ci = 0; ci < ${#line}; ci++)); do
            ch="${line:ci:1}"
            if [[ "$ch" != " " ]]; then
                positions+=("$li:$ci")
            fi
        done
    done

    tput sgr0
    tput clear
    tput setaf "$color"
    print_block "${lines[@]}"
    sleep "$hold_time"

    while ((${#positions[@]} > 0)); do
        local remaining=${#positions[@]}
        # Ensures more disintegration in beginning and less as chars decrease
        local per_frame=$(( remaining / 15 + 1 ))
        local pick
        local pos

        # Randomly pick pos and replace with space, then remove from array
        for ((pick = 0; pick < per_frame && ${#positions[@]} > 0; pick++)); do
            local idx=$(( RANDOM % ${#positions[@]} ))
            pos="${positions[$idx]}"
            li="${pos%%:*}"
            ci="${pos##*:}"

            line="${lines[$li]}"
            lines[$li]="${line:0:ci} ${line:ci+1}"

            unset 'positions[idx]'
            positions=("${positions[@]}")   # This fixes array indexing
        done

        tput clear
        print_block "${lines[@]}"
        sleep "$frame_delay"
    done
    sleep "$wait_after"
    tput clear
}

# Draw the final frame centered for current terminal size.
draw_final_frame() {
    local content_width="$1"
    local terminal_width
    local terminal_height
    local frame_lines
    local frame_pad
    local frame_top_pad
    local lines_left
    local blank_lines
    local i
    local line

    terminal_width=$(tput cols 2>/dev/null || echo 80)
    terminal_height=$(tput lines 2>/dev/null || echo 24)

    frame_lines=${#frame11[@]}
    frame_pad=$(( (terminal_width - content_width) / 2 ))
    frame_pad=$(( frame_pad > 0 ? frame_pad : 0 ))
    frame_top_pad=$(( (terminal_height - frame_lines) / 2 ))
    frame_top_pad=$(( frame_top_pad > 0 ? frame_top_pad : 0 ))
    lines_left=$(( terminal_height - frame_top_pad - frame_lines ))
    lines_left=$(( lines_left > 0 ? lines_left : 0 ))
    blank_lines=$(( lines_left < 3 ? lines_left : 3 ))

    tput clear
    for ((i = 0; i < frame_top_pad; i++)); do
        echo
    done

    for line in "${frame11[@]}"; do
        printf "%*s%-*s\n" "$frame_pad" "" "$content_width" "$line"
    done

    for ((i = 0; i < blank_lines; i++)); do
        echo
    done

    tput cr
}

tput clear
tput civis

animate_disintegrate 1 0.03 3 0.5 "${WELCOME[@]}"

animate_disintegrate 1 0.03 3 0.5 "${TO[@]}"

tput sgr0

# Calculate left padding and clamp it
frame_content_width=$(get_frame_width frame11)
terminal_width=$(tput cols 2>/dev/null || echo 80)
frame_pad=$(( (terminal_width - frame_content_width) / 2 ))
frame_pad=$(( frame_pad > 0 ? frame_pad : 0 ))

tput setaf 6
for f in "${frames[@]}"; do
    tput clear
    # Use a reference to frame. For some reason, "${!f[@]}" doesn't work, but "${frame[@]}" does.
    declare -n frame="$f"
    print_block_fixed_pad "$frame_pad" "$frame_content_width" "${frame[@]}"
    sleep 0.05
done

sleep 1

resize_pending=1
prompt_color_a=3
prompt_color_b=6
prompt_color="$prompt_color_a"
prompt_blink_delay=1

# Check for terminal resize
trap 'resize_pending=1' WINCH

while true; do
    if ((resize_pending)); then
        tput setaf 6
        draw_final_frame "$frame_content_width"
        resize_pending=0
    fi

    tput cr
    tput el
    tput setaf "$prompt_color"
    printf "Press any key to continue..."
    tput sgr0

    if IFS= read -r -n 1 -s -t "$prompt_blink_delay"; then
        break
    fi

    if [[ "$prompt_color" -eq "$prompt_color_a" ]]; then
        prompt_color="$prompt_color_b"
    else
        prompt_color="$prompt_color_a"
    fi
done

# Restore default terminal settings
tput sgr0
trap - WINCH
tput clear
tput cnorm