import pyautogui
import time
from PIL import Image

# --- 1. CONFIGURATION ---
# NOTE: You MUST replace these values with the actual coordinates on your screen.
# Use pyautogui.position() to find the top-left corner of the game and the detection area.

# The region to check for obstacles: (left, top, width, height)
# This box should be right in front of the dinosaur's head.
DETECTION_REGION = (500, 300, 150, 50)

# The color of the background (in RGB). You'll need to sample this from your game.
# (Example: White background)
BACKGROUND_COLOR = (255, 255, 255)

# Threshold: The minimum number of non-background pixels to trigger a jump
OBSTACLE_THRESHOLD = 150


def is_obstacle_present():
    """
    Captures a screenshot of the detection region and analyzes the pixels.
    Returns True if an obstacle is detected.
    """
    # 1. Capture the screenshot of the defined region
    screenshot = pyautogui.screenshot(region=DETECTION_REGION)

    # You can uncomment this line to see the area being scanned for debugging:
    # screenshot.save("debug_detection_area.png")

    # 2. Analyze the pixels
    non_background_pixels = 0

    # screenshot.getdata() returns a sequence of (R, G, B) tuples for every pixel
    for pixel in screenshot.getdata():
        # Check if the pixel is NOT the background color
        if pixel[:3] != BACKGROUND_COLOR:
            non_background_pixels += 1

            # Optimization: If we hit the threshold early, we can jump right away
            if non_background_pixels > OBSTACLE_THRESHOLD:
                return True

    return False


# --- 2. MAIN BOT LOOP ---

print("Starting bot in 3 seconds. Get the game window active!")
time.sleep(3)


def main():
    game_is_running = True
    while game_is_running:

        if is_obstacle_present():
            # 3. Action: Press the space bar to jump
            pyautogui.press('space')

        # Optional: Add a tiny delay to reduce CPU usage (e.g., 0.005 seconds)
        time.sleep(0.005)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nBot stopped by user.")