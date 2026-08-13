import pyautogui
import random
import time
import ctypes

# tohide console window
ctypes.windll.user32.ShowWindow(ctypes.windll.kernel32.GetConsoleWindow(), 0)


def runaway_cursor():
    while True:
        time.sleep(random.uniform(5, 25))  # makes it wait randomly n shiz
        current_x, current_y = pyautogui.position()

        # flicks cursor lolz
        offset = random.randint(50, 200)
        direction = random.choice([(1, 1), (1, -1), (-1, 1), (-1, -1)])
        pyautogui.moveTo(
            current_x + (offset * direction[0]),
            current_y + (offset * direction[1]),
            duration=0.15
        )


runaway_cursor()
