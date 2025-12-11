import pyautogui
import time

print("Move your mouse over the game window to find coordinates.")
print("Press Ctrl+C to stop.")

try:
    while True:
        # Get and print the current position of the mouse
        x, y = pyautogui.position()
        print(f"X: {x}, Y: {y}", end='\r')
        time.sleep(0.1) # Wait 100 milliseconds
except KeyboardInterrupt:
    print("\nCalibration script stopped.")
