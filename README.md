# 🦖 Chrome Dino Bot - Screen Automation

This project is a Python-based bot designed to play the Chrome Dinosaur Game (T-Rex Runner) automatically. It uses screen capture and image processing libraries to "see" obstacles and react by making the dinosaur jump. 

## ✨ Features

* **Screen Analysis:** Uses the `Pillow` library to capture a defined region in front of the dinosaur.
* **Obstacle Detection:** Analyzes the captured pixels to detect the presence of cacti or birds.
* **Automation:** Uses `PyAutoGUI` to simulate keyboard presses ('space') to control the game.

## 🛠️ Installation

### Prerequisites

You need Python 3 installed on your system.

### Dependencies

This project requires two main libraries: `PyAutoGUI` for screen control and `Pillow` for image processing.

Install the necessary libraries using `pip`:

```bash
pip install pyautogui pillow