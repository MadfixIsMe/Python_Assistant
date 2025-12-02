import pyautogui
import mouse

print("Right-click anywhere to print coordinates. Press CTRL+C to stop.\n")

try:
    while True:
        if mouse.is_pressed(button='right'):
            x, y = pyautogui.position()
            print(f"Right-click at: {x}, {y}")
            while mouse.is_pressed(button='right'):
                pass
except KeyboardInterrupt:
    print("\nStopped.")
