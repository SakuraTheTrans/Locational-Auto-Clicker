import pyautogui
import time
import keyboard
import os

# Kill keybind logic
def stopClicker() :
    print("Kill key pressed, stopping auto clicker")
    keyboard.clear_all_hotkeys()
    os._exit(1)

keyboard.add_hotkey('ctrl+alt+k', stopClicker)

# Gets the position of your cursor after hitting enter.
input("Press Enter To Select Position (Wherever your mouse is hovered when you click enter will be the position)\n")
savedClickPosition = pyautogui.position()
print("Saved" + str(pyautogui.position()))

# Time interval between each click in milliseconds 
interval = int(input("How many milliseconds between each click?\n"))
print("Auto Clicker Started! (Ctrl + Alt + K to stop)")

# Main loop
while(True):
    time.sleep(interval / 1000)
    priorPosition = pyautogui.position()
    pyautogui.click(savedClickPosition.x,savedClickPosition.y)
    print("Click!")
    if (interval > 5000) :
        pyautogui.moveTo(priorPosition.x,priorPosition.y)