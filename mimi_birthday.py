
import sys
import time
import random
from pyscript import ffi

# Terminal appearance
__terminal__.options = ffi.to_js({
    "fontFamily": "monospace",
    "fontSize": 15,
    "cursorBlink": True,
    "cursorStyle": "block",
    "scrollback": 3000,
    "theme": {
        "background": "#030303",
        "foreground": "#e6e6e6",
        "cursor": "#55ffbb",
        "green": "#65ffad",
        "cyan": "#63eaff",
        "magenta": "#ff78d2",
        "yellow": "#ffe58a",
        "blue": "#9a8bff",
        "red": "#ff6688"
    }
})

# Colors
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
GREEN = "\033[92m"
CYAN = "\033[96m"
PINK = "\033[95m"
PURPLE = "\033[35m"
YELLOW = "\033[93m"
WHITE = "\033[97m"

def wait(seconds=0.5):
    time.sleep(seconds)

def write(text="", color=WHITE, delay=0.012):
    for char in text:
        print(color + char + RESET, end="", flush=True)
        time.sleep(delay)
    print()

def line(text="", color=WHITE):
    print(color + text + RESET)

def clear():
    print("\033[2J\033[H", end="", flush=True)

def ask(text, color=CYAN):
    return input(color + text + RESET)

def pause(message="Press ENTER to continue..."):
    input(DIM + "\n" + message + RESET)

def loading(label):
    print(GREEN + label + RESET, end="", flush=True)
    for _ in range(3):
        time.sleep(0.4)
        print(".", end="", flush=True)
    print(" " + GREEN + "[OK]" + RESET)

def center_art(art, color=CYAN, delay=0.015):
    for row in art.splitlines():
        write(row, color, delay)

# --------------------------------------------------
# OPENING
# --------------------------------------------------

def opening():
    clear()

    line("┌──────────────────────────────────────────────┐", DIM)
    line("│  SYSTEM BOOT                                  │", GREEN)
    line("│  unknown destination detected                 │", DIM)
    line("└──────────────────────────────────────────────┘", DIM)

    wait(0.6)
    loading("Initializing surprise.exe")
    loading("Loading little memories")
    loading("Scanning the universe")
    loading("Searching for someone special")

    wait(0.7)
    clear()

    center_art(r"""
        *             .          *
                  .        ✦
             .                     .
                  __________
             .   /          \    *
                |  TARGET    |
                |  FOUND     |
                 \__________/

              >>> M I M I <<<
    """, PINK, 0.025)

    wait(0.8)
    write("\nA little universe is waiting for you.", CYAN)
    write("Made with a little code and a lot of love.", GREEN)
    pause("\nPress ENTER to enter the universe...")

# --------------------------------------------------
# STAR FIELD
# --------------------------------------------------

def star_field():
    clear()
    stars = [
        "       .             *          .",
        "  *          .              ✦",
        "          .          *",
        "     ✧           .          .",
        " .             *          ✦",
        "        *             .",
        "   .         ✧                *"
    ]

    for _ in range(3):
        for s in stars:
            print(random.choice([CYAN, PURPLE, PINK]) + s + RESET)
            wait(0.12)

    write("\nSomewhere in this universe...", WHITE)
    write("something beautiful is about to happen.", PINK)
    pause()

# --------------------------------------------------
# ARROW AND HEART
# --------------------------------------------------

def arrow_scene():
    clear()

    write(">>> EVENT: shooting_star.exe", GREEN)
    wait(0.5)

    arrow = [
        "                         *",
        "                        /",
        "                       /",
        "          ------------>",
        "                       \\",
        "                        \\",
        "                         *"
    ]

    center_art("\n".join(arrow), CYAN, 0.06)
    wait(0.7)

    clear()
    write(">>> IMPACT DETECTED", YELLOW)
    wait(0.5)

    heart = r"""
             .:::.       .:::.
           .::::::.     .::::::.
          :::::::::.   .:::::::::
          ':::::::::..:::::::::'
            '::::::::::::::::'
              '::::::::::::'
                '::::::::'
                  '::::'
                    ''
    """

    center_art(heart, PINK, 0.035)
    write("A little heart, just for you.", PINK)
    pause()

# --------------------------------------------------
# CAKE
# --------------------------------------------------

def cake_scene():
    clear()

    write(">>> LOADING BIRTHDAY_CAKE.EXE", GREEN)
    wait(0.8)

    layers = [
        r"""
                    | | | | |
                 .-------------.
                 |   *  *  *   |
                 |_____________|
        """,
        r"""
                    | | | | |
                 .-------------.
                 |   *  *  *   |
                 |_____________|
               .-------------------.
               |    .  .  .  .     |
               |___________________|
        """,
        r"""
                    | | | | |
                 .-------------.
                 |   *  *  *   |
                 |_____________|
               .-------------------.
               |    .  .  .  .     |
               |___________________|
             .-------------------------.
             |   .   .   .   .   .     |
             |_________________________|
        """
    ]

    for i, layer in enumerate(layers):
        clear()
        write(">>> BUILDING CAKE: " + str(i + 1) + "/3", YELLOW)
        center_art(layer, PINK, 0.025)
        wait(0.8)

    clear()
    write(">>> CAKE READY", GREEN)
    center_art(layers[-1], PINK, 0.015)
    write("\nFive little candles are waiting...", YELLOW)

    candles = r"""
                       ( ) ( ) ( ) ( ) ( )
                    .-----------------------.
                    |       HAPPY DAY       |
                    |_______________________|
                  .---------------------------.
                  |        SWEET MIMI         |
                  |___________________________|
                .---------------------------------.
                |          MADE FOR YOU           |
                |_________________________________|
    """

    center_art(candles, PINK, 0.02)

    pause("\nTouch the keyboard: press ENTER to blow out the candles...")

    clear()
    write(">>> BLOWING OUT CANDLES", CYAN)
    for i in range(5):
        print(" " * (15 + i * 2) + "   ~  ~")
        wait(0.25)

    clear()
    center_art(r"""
                    .-=========-.
                    |           |
                    |  NO FLAME  |
                    |           |
                    '-----------'
    """, DIM, 0.04)

    wait(0.7)
    write("\nHAPPY BIRTHDAY MIMI!", PINK, 0.08)
    write("May your days keep glowing.", CYAN)
    pause()

# --------------------------------------------------
# CONNECT THE STARS
# --------------------------------------------------

def star_game():
    clear()

    write(">>> MINI GAME: CONNECT_THE_STARS", GREEN)
    write("A heart is hidden in the sky.", CYAN)
    write("Connect the stars in the correct order.", WHITE)

    game = r"""
                (1) *             * (2)

                      *       *

                 (3) *       * (4)

                        *

                      (5) *
    """

    center_art(game, YELLOW, 0.025)

    write("\nType the star numbers in order: 1 2 3 4 5", PINK)

    answer = ask("star_sequence > ").strip().replace(",", " ")

    if answer.replace(" ", "") == "12345":
        write("\n[ACCESS GRANTED] Correct sequence!", GREEN)
    else:
        write("\n[HINT] The stars were waiting for 1 2 3 4 5.", YELLOW)
        ask("Try again > ")

    clear()
    center_art(r"""
                *               *
             *     *         *     *
           *         *     *         *
             *         * *         *
                *       *       *
                   *       *
                      *
    """, PINK, 0.06)

    write("\nYou connected the stars.", CYAN)
    write("And made something that looks like love.", PINK)
    pause()

# --------------------------------------------------
# OWL AND ENVELOPE
# --------------------------------------------------

def owl_scene():
    clear()

    write(">>> INCOMING DELIVERY", GREEN)
    wait(0.8)

    owl = r"""
                       ___
                     <(o )___
                      ( ._> /
                       `---'
                      /|   |\
                     /_|___|_\
                        / \
                       /___\
    """

    center_art(owl, YELLOW, 0.04)
    write("\nAn unexpected visitor has arrived.", CYAN)
    write("It brought something for you.", PINK)

    pause("\nPress ENTER to receive the envelope...")

    clear()
    center_art(r"""
               ______________________
              /                      \
             /    A LITTLE LETTER     \
            /________________________\
            |                        |
            |       FOR MIMI          |
            |                        |
            |           ♡            |
            |________________________|
    """, PINK, 0.04)

    pause("\nPress ENTER to open your letter...")

# --------------------------------------------------
# FINAL MESSAGE
# --------------------------------------------------

def final_message():
    clear()

    write(">>> DECRYPTING PERSONAL MESSAGE...", GREEN)
    wait(0.8)

    clear()

    center_art(r"""
             *                 *
                 .         .
             .      _____      .
                   /     \
                  |  ♡ ♡  |
                   \_____/
             .                 .
    """, PINK, 0.04)

    write("\nDear Mimi,", CYAN, 0.08)
    wait(0.5)

    write("I hope life gives you a thousand reasons to smile.", WHITE, 0.045)
    write("You deserve beautiful things, today and always.", PINK, 0.045)

    write("\nHappy Birthday ♡", YELLOW, 0.09)

    wait(0.5)
    line("\n----------------------------------------", DIM)
    write("END OF PROGRAM", GREEN)
    line("made with love // mimi.exe", DIM)
    line("----------------------------------------", DIM)

    pause("\nPress ENTER to close the universe...")

    clear()
    center_art(r"""
             .       *        .
                   ✦
              THANK YOU
                MIMI
             *       .       *
    """, PINK, 0.06)


# --------------------------------------------------
# RUN
# --------------------------------------------------

def main():
    opening()
    star_field()
    arrow_scene()
    cake_scene()
    star_game()
    owl_scene()
    final_message()

try:
    main()
except Exception as error:
    print("\n[PROGRAM ERROR]", str(error), flush=True)
