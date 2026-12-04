
import time
import random

RESET = "\033[0m"
BOLD = "\033[1m"
PINK = "\033[1;95m"
RED = "\033[1;91m"
CYAN = "\033[1;96m"
BLUE = "\033[1;94m"
PURPLE = "\033[1;35m"
YELLOW = "\033[1;93m"
GREEN = "\033[1;92m"
WHITE = "\033[1;97m"
DIM = "\033[2m"

WIDTH = 58


def wait(seconds=0.15):
    time.sleep(seconds)


def clear():
    print("\033[2J\033[H", end="", flush=True)


def center(line):
    print(line.center(WIDTH))


def say(text="", color=WHITE, speed=0.012):
    for char in text:
        print(color + char + RESET, end="", flush=True)
        time.sleep(speed)
    print()


def art(lines, color=CYAN, speed=0.008):
    for line in lines.strip("\n").split("\n"):
        center(color + BOLD + line + RESET)
        wait(speed)


def pause(message="Press ENTER to continue..."):
    input("\n" + YELLOW + BOLD + message + RESET)


def loading(message):
    print(GREEN + BOLD + message, end="", flush=True)
    for _ in range(3):
        wait(0.25)
        print(".", end="", flush=True)
    print("  [OK]" + RESET)


def sky():
    colors = [WHITE, CYAN, PURPLE, PINK, YELLOW]
    rows = [
        "  *       .        *       .       *       .",
        "       ✦       .       *       ✧",
        " .        *        ✧        .        *",
        "      .       *        ✦        .",
    ]
    for row in rows:
        center(random.choice(colors) + row + RESET)


def title(text):
    clear()
    sky()
    print()
    center(GREEN + BOLD + "═══ " + text + " ═══" + RESET)
    print()


def set_terminal_style():
    # Optional terminal styling; the animation still runs if unavailable.
    try:
        from pyscript import ffi
        __terminal__.options = ffi.to_js({
            "fontFamily": "Consolas, Courier New, monospace",
            "fontSize": 16,
            "fontWeight": "700",
            "fontWeightBold": "900",
            "lineHeight": 1.25,
            "letterSpacing": 0.5,
            "cursorBlink": True,
            "theme": {
                "background": "rgba(2, 3, 11, 0.45)",
                "foreground": "#ffffff",
                "cursor": "#ff8be5",
                "selectionBackground": "#633c80"
            }
        })
    except Exception:
        pass


# 01 — START

def opening():
    title("SYSTEM BOOT // MIMI.EXE")

    loading("Initializing birthday program")
    loading("Loading beautiful memories")
    loading("Searching the universe")
    loading("Finding someone special")

    wait(0.5)
    clear()
    sky()

    art(r"""
                 .        *        .
                       ✦
             *                    ✧

             _______________________
            |                       |
            |     TARGET FOUND      |
            |_______________________|

                  M I M I

             ✧          *          .
    """, PINK)

    say("\nA little universe is waiting for you.", CYAN)
    say("This program was made just for you.", WHITE)
    pause()


# 02 — STARS

def universe():
    title("THE UNIVERSE")

    say("Scanning the stars...", CYAN)
    wait(0.4)

    for _ in range(5):
        clear()
        sky()
        for _ in range(5):
            row = "".join(
                random.choice(["  *  ", "  .  ", "  ✦  ", "  ✧  "])
                for _ in range(8)
            )
            center(random.choice([WHITE, CYAN, PURPLE, PINK]) + row + RESET)
        wait(0.22)

    print()
    say("Somewhere among all these stars...", WHITE)
    say("there is one person worth celebrating.", PINK)
    pause()


# 03 — ARROW AND HEARTS

def heart_shower():
    symbols = ["♥", "❤", "♡", "ღ", "♥", "❤"]
    colors = [PINK, RED, PURPLE, CYAN]

    for frame in range(9):
        clear()
        sky()
        print()

        for row in range(9):
            line = ""
            for col in range(11):
                if random.random() < 0.78:
                    line += random.choice(symbols) + " "
                else:
                    line += "  "
            center(random.choice(colors) + BOLD + line + RESET)

        wait(0.16)


def arrow_scene():
    title("SHOOTING STAR DETECTED")

    frames = [
        r"""
                                      *
                                     /
                                    /
        --------------------------->
                                    \
                                     *
        """,
        r"""
                             *
                            /
                           /
        ------------------>
                           \
                            *
        """,
        r"""
                    *
                   /
                  /
        --------->
                  \
                   *
        """,
        r"""
             *
            /
           /
        -->
           \
            *
        """
    ]

    for frame in frames:
        clear()
        sky()
        art(frame, CYAN, 0.012)
        wait(0.35)

    clear()
    sky()
    say("\nA HEART EXPLOSION!", PINK)
    wait(0.3)

    heart_shower()

    clear()
    sky()

    art(r"""
              .:::.       .:::.
           .:::::::.   .:::::::.
          :::::::::::::::::::::::
          ':::::::::::::::::::::'
            ':::::::::::::::::'
              ':::::::::::'
                ':::::::'
                  ':::'
                    ':'
    """, PINK, 0.015)

    say("\nA thousand hearts, sent across the universe.", RED)
    pause()


# 04 — CAKE

def cake_scene():
    title("BIRTHDAY CAKE // ASSEMBLY")

    say("Preparing something sweet...", CYAN)
    wait(0.5)

    layers = [
r"""
                 |  |  |  |  |  |  |
          .================================.
          |       *    *    *    *         |
          '================================'
""",
r"""
                 |  |  |  |  |  |  |
          .================================.
          |       *    *    *    *         |
          '================================'
        .====================================.
        |        .     .     .     .         |
        '===================================='
""",
r"""
                 |  |  |  |  |  |  |
          .================================.
          |       *    *    *    *         |
          '================================'
        .====================================.
        |        .     .     .     .         |
        '===================================='
      .========================================.
      |     .      .      .      .      .      |
      '========================================'
"""
    ]

    for number, layer in enumerate(layers, 1):
        clear()
        sky()
        center(YELLOW + BOLD + f"CAKE LAYER {number} / 3" + RESET)
        print()
        art(layer, PINK, 0.012)
        wait(0.6)

    clear()
    sky()
    say("CAKE ASSEMBLY COMPLETE!", GREEN)
    art(layers[-1], PINK, 0.012)

    say("\nFive candles. One birthday girl.", YELLOW)
    pause("Press ENTER to blow out the candles...")

    clear()
    sky()
    art(r"""
                    .----------------------.
                    |                      |
                    |        M I M I       |
                    |                      |
                    '----------------------'

                       CANDLES: OFF
    """, CYAN)

    wait(0.6)
    clear()
    sky()

    art(r"""
          *======================================*
          |                                      |
          |          HAPPY BIRTHDAY              |
          |                                      |
          |                 MIMI                 |
          |                                      |
          *======================================*
    """, PINK, 0.025)

    say("\nMay your days always be full of light.", CYAN)
    pause()


# 05 — OWL AND ENVELOPE

def owl_scene():
    title("INCOMING DELIVERY")

    say("A little visitor is on the way...", CYAN)
    wait(0.5)

    art(r"""
                         ___
                       <(o )___
                        ( ._> /
                         `---'
                        /|   |\
                       /_|___|_\
                          / \
                         /___\
    """, YELLOW, 0.025)

    say("\nIt is carrying something for you.", PINK)
    pause("Press ENTER to receive the envelope...")

    clear()
    sky()

    art(r"""
          *==================================*
          |                                  |
          |          PRIVATE LETTER          |
          |                                  |
          |              FOR                 |
          |             MIMI                 |
          |                                  |
          |                ♥                 |
          *==================================*
    """, PINK)

    pause("Press ENTER to open the letter...")


# 06 — MESSAGE

def final_message():
    title("DECRYPTING PERSONAL MESSAGE")

    loading("Opening a little letter")
    wait(0.5)

    clear()
    sky()

    art(r"""
                  .         .
              *       _____       *
                     /     \
                    |  ♥ ♥  |
                     \_____/
              .                   .
    """, PINK)

    say("\nDear Mimi,", CYAN, 0.035)
    wait(0.4)

    # Replace these two lines with your personal message later.
    say("I hope life gives you a thousand reasons to smile.", WHITE)
    say("You deserve beautiful things, today and always.", PINK)

    wait(0.5)
    say("\nHAPPY BIRTHDAY, MIMI ♥", YELLOW, 0.035)

    print()
    center(PURPLE + "════════════════════════════════════" + RESET)
    center(GREEN + "END OF PROGRAM" + RESET)
    center(PINK + "made with love // mimi.exe" + RESET)
    center(PURPLE + "════════════════════════════════════" + RESET)

    pause("Press ENTER to close the universe...")

    clear()
    sky()
    art(r"""
                    THANK YOU

                      MIMI

              *       ♥       ✦
    """, PINK, 0.025)


# RUN

def main():
    set_terminal_style()
    opening()
    universe()
    arrow_scene()
    cake_scene()
    owl_scene()
    final_message()


if __name__ == "__main__":
    main()
