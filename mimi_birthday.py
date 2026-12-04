
import time
import random

RESET = "\033[0m"
GREEN = "\033[92m"
CYAN = "\033[96m"
PINK = "\033[95m"
PURPLE = "\033[35m"
YELLOW = "\033[93m"
WHITE = "\033[97m"
DIM = "\033[2m"
BOLD = "\033[1m"


def wait(seconds=0.4):
    time.sleep(seconds)


def clear():
    print("\033[2J\033[H", end="", flush=True)


def say(text="", color=WHITE, speed=0.012):
    for char in text:
        print(color + char + RESET, end="", flush=True)
        time.sleep(speed)
    print()


def art(text, color=CYAN, speed=0.025):
    for row in text.split("\n"):
        say(row, color, speed)


def pause(message="Press ENTER to continue..."):
    input(DIM + message + RESET)


def loading(text):
    print(GREEN + text, end="", flush=True)
    for _ in range(3):
        wait(0.35)
        print(".", end="", flush=True)
    print(" [OK]" + RESET)


# --------------------------------
# 01 - SYSTEM START
# --------------------------------

def opening():
    clear()

    say("SYSTEM BOOT // 01", GREEN)
    say("------------------------------------------", DIM)

    loading("Initializing mimi.exe")
    loading("Loading memories")
    loading("Connecting to the universe")
    loading("Searching for someone special")

    wait(0.7)
    clear()

    art(r"""
          .        *             .
                   ✦
              .         .
             _____________
            |             |
            | TARGET FOUND|
            |_____________|

                 M I M I

          *          .          ✧
    """, PINK)

    say("\nA little universe is waiting for you.", CYAN)
    say("This program was made just for you.", WHITE)

    pause("\nPress ENTER to begin...")


# --------------------------------
# 02 - THE UNIVERSE
# --------------------------------

def universe():
    clear()

    say("LOADING: /universe/stars", GREEN)
    wait(0.5)

    for frame in range(3):
        clear()

        stars = [
            "      *              .          ✦",
            "  .         ✧              *",
            "            .          *",
            "      ✦             .",
            "  *             .           ✧",
            "          *              .",
            "     .          ✦"
        ]

        for item in stars:
            color = random.choice([CYAN, PURPLE, PINK])
            print(color + item + RESET)
            wait(0.13)

    say("\nSomewhere among all these stars...", WHITE)
    say("There is one person worth celebrating.", PINK)

    pause()


# --------------------------------
# 03 - ARROW AND HEART
# --------------------------------

def arrow_scene():
    clear()

    say("EVENT DETECTED: shooting_star.exe", GREEN)
    wait(0.5)

    art(r"""
                                      *
                                     /
                                    /
            ---------------------->
                                    \
                                     \
                                      *
    """, CYAN, 0.045)

    wait(0.8)
    clear()

    say("IMPACT DETECTED...", YELLOW)
    wait(0.7)

    art(r"""
              .::::.       .::::.
            .::::::::.   .::::::::.
           :::::::::::::::::::::::::
           ':::::::::::::::::::::::'
             ':::::::::::::::::::'
               ':::::::::::::::'
                 ':::::::::::'
                   ':::::::'
                     ':::'
                       '
    """, PINK, 0.035)

    say("\nA little heart, sent across the universe.", PINK)
    pause()


# --------------------------------
# 04 - THREE LAYER CAKE
# --------------------------------

def cake_scene():
    layers = [
r"""
                     |  |  |  |  |
                  .----------------.
                  |  *  *  *  *   |
                  |________________|
""",
r"""
                     |  |  |  |  |
                  .----------------.
                  |  *  *  *  *   |
                  |________________|
                .--------------------.
                |    .  .  .  .      |
                |____________________|
""",
r"""
                     |  |  |  |  |
                  .----------------.
                  |  *  *  *  *   |
                  |________________|
                .--------------------.
                |    .  .  .  .      |
                |____________________|
              .--------------------------.
              |  .   .   .   .   .       |
              |__________________________|
"""
    ]

    for number, layer in enumerate(layers, start=1):
        clear()
        say("BUILDING BIRTHDAY CAKE", GREEN)
        say("Layer " + str(number) + " / 3", YELLOW)
        art(layer, PINK, 0.035)
        wait(0.8)

    clear()

    say("CAKE ASSEMBLY COMPLETE [OK]", GREEN)

    art(r"""
                     |  |  |  |  |
                  .----------------.
                  |  *  *  *  *   |
                  |________________|
                .--------------------.
                |    .  .  .  .      |
                |____________________|
              .--------------------------.
              |  .   .   .   .   .       |
              |__________________________|
    """, PINK)

    say("\nFive candles. One birthday girl.", YELLOW)

    pause("\nPress ENTER to blow out the candles...")

    clear()
    say("CANDLE POWER: OFF", GREEN)

    art(r"""
                       ~   ~
                        ~ ~
                     .--------.
                     |        |
                     |  MIMI  |
                     |________|
    """, CYAN)

    wait(0.7)
    clear()

    art(r"""
              _   _   _   _   _
             | | | | | | | | | |
             |_|_|_|_|_|_|_|_|_|

               HAPPY BIRTHDAY
                     MIMI
    """, PINK, 0.07)

    say("\nMay your days always be full of light.", CYAN)
    pause()


# --------------------------------
# 05 - CONNECT THE STARS
# --------------------------------

def star_game():
    clear()

    say("MINI GAME: CONNECT_THE_STARS", GREEN)
    say("A secret shape is hidden in the sky.", CYAN)
    say("\nConnect the stars in order:", WHITE)

    art(r"""
                (1) *             * (2)


                    (3) *   * (4)


                        (5) *
    """, YELLOW)

    say("\nType: 1 2 3 4 5", PINK)

    while True:
        answer = input(CYAN + "star_sequence > " + RESET)
        answer = answer.replace(" ", "").replace(",", "")

        if answer == "12345":
            say("\n[ACCESS GRANTED] Correct sequence!", GREEN)
            break

        say("Not quite! Try connecting them in order.", YELLOW)

    clear()

    art(r"""
                *               *
             *     *         *     *
           *         *     *         *
             *         * *         *
                *       *       *
                   *       *
                      *
    """, PINK, 0.055)

    say("\nYOU MADE A HEART!", PINK)
    say("The universe looks a little brighter now.", CYAN)

    pause()


# --------------------------------
# 06 - THE OWL DELIVERY
# --------------------------------

def owl_scene():
    clear()

    say("INCOMING DELIVERY...", GREEN)
    wait(0.8)

    art(r"""
                       ___
                     <(o )___
                      ( ._> /
                       `---'
                      /|   |\
                     /_|___|_\
                        / \
                       /___\
    """, YELLOW, 0.04)

    say("\nA little visitor has arrived.", CYAN)
    say("It is carrying something for you.", PINK)

    pause("\nPress ENTER to receive the envelope...")

    clear()

    art(r"""
             ________________________
            /                        \
           /      PRIVATE MESSAGE     \
          /____________________________\
          |                            |
          |         FOR MIMI           |
          |                            |
          |              ♡             |
          |____________________________|
    """, PINK, 0.04)

    pause("\nPress ENTER to open the letter...")


# --------------------------------
# 07 - PERSONAL MESSAGE
# --------------------------------

def final_message():
    clear()

    loading("Decrypting personal message")
    wait(0.5)

    clear()

    art(r"""
                 .         .
             *       _____       *
                    /     \
                   |  ♡ ♡  |
                    \_____/
             .                   .
    """, PINK)

    say("\nDear Mimi,", CYAN, 0.06)
    wait(0.5)

    # Replace these lines with the personal letter later.
    say("I hope life gives you a thousand reasons to smile.", WHITE)
    say("You deserve beautiful things, today and always.", PINK)

    wait(0.5)
    say("\nHAPPY BIRTHDAY, MIMI ♡", YELLOW, 0.07)

    say("\n------------------------------------------", DIM)
    say("END OF PROGRAM", GREEN)
    say("made with love // mimi.exe", DIM)
    say("------------------------------------------", DIM)

    pause("\nPress ENTER to close the universe...")

    clear()

    art(r"""
             .        *         .
                    ✦
                 THANK YOU
                   MIMI
             *        .        *
    """, PINK, 0.06)


# --------------------------------
# RUN PROGRAM
# --------------------------------

def main():
    opening()
    universe()
    arrow_scene()
    cake_scene()
    star_game()
    owl_scene()
    final_message()


if __name__ == "__main__":
    main()
