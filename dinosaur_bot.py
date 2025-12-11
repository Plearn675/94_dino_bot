import pyautogui
import time
from PIL import Image

# =================================================================
# --- 1. CONFIGURATION (Based on YOUR successful calibration) ---
# =================================================================

# The region to check for obstacles: (left, top, width, height)
# Top-Left: (225, 526) | Bottom-Right: (287, 619)
# Width = 287 - 225 = 62 | Height = 619 - 526 = 93
DETECTION_REGION = (225, 526, 62, 93)

# The color of the background (in RGB). White background.
BACKGROUND_COLOR = (255, 255, 255)

# Threshold: The minimum number of non-background pixels (i.e., obstacle pixels)
# that must be found to trigger a jump. Adjust this up or down if the bot is too
# sensitive or not sensitive enough.
OBSTACLE_THRESHOLD = 150


def is_obstacle_present():
    """
    Captures a screenshot of the detection region and analyzes the pixels.
    Returns True if an obstacle is detected.
    """
    # 1. Capture the screenshot of the defined region
    # pyautogui relies on PIL (Image) for this.
    screenshot = pyautogui.screenshot(region=DETECTION_REGION)

    # Optional: Uncomment this to save the area being scanned for visual debugging.
    # screenshot.save("debug_detection_area.png")

    # 2. Analyze the pixels
    non_background_pixels = 0

    # Iterate through all pixels in the captured region
    for pixel in screenshot.getdata():
        # Check if the pixel is NOT the background color
        # We use pixel[:3] to ensure we only check RGB values (ignoring Alpha if present)
        if pixel[:3] != BACKGROUND_COLOR:
            non_background_pixels += 1

            # Optimization: If we hit the threshold early, we can stop and jump
            if non_background_pixels > OBSTACLE_THRESHOLD:
                return True

    return False


# =================================================================
# --- 2. MAIN BOT LOOP ---
# =================================================================

print("Starting bot in 3 seconds. Ensure the game window is active!")
time.sleep(3)


def main():
    print("Bot is running. Press Ctrl+C to stop.")

    # Start the game by pressing space (if it hasn't already started)
    pyautogui.press('space')

    game_is_running = True
    while game_is_running:

        if is_obstacle_present():
            # 3. Action: Press the space bar to jump
            pyautogui.press('space')

        # Add a tiny delay to reduce CPU usage and stabilize the loop
        time.sleep(0.005)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nBot stopped by user. Goodbye!")
    except Exception as e:
        print(f"\nAn error occurred: {e}")