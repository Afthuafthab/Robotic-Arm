from color_detect import detect_color
from servo_control import move_to_bin
import time

print("Starting robotic arm color-sorting program...")

while True:
    color = detect_color()  # Call color detection function
    print("Detected color:", color)

    if color == "red":
        move_to_bin("red")   # Move to red bin
    elif color == "blue":
        move_to_bin("blue")  # Move to blue bin
    else:
        print("No color detected")

    # Wait a bit before next detection
    time.sleep(2)
