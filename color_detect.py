import cv2
import numpy as np

def detect_color():
    cap = cv2.VideoCapture(0)
    color_detected = "none"

    if not cap.isOpened():
        print("❌ Webcam not found.")
        return color_detected

    ret, frame = cap.read()
    cap.release()

    if not ret:
        print("❌ Failed to capture frame.")
        return color_detected

    # Resize frame
    frame = cv2.resize(frame, (640, 480))

    # Convert BGR to HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Define red range
    lower_red = np.array([0, 120, 70])
    upper_red = np.array([10, 255, 255])
    mask_red = cv2.inRange(hsv, lower_red, upper_red)

    # Define blue range
    lower_blue = np.array([100, 150, 0])
    upper_blue = np.array([140, 255, 255])
    mask_blue = cv2.inRange(hsv, lower_blue, upper_blue)

    # Count non-zero pixels
    red_pixels = cv2.countNonZero(mask_red)
    blue_pixels = cv2.countNonZero(mask_blue)

    if red_pixels > 3000:
        color_detected = "red"
    elif blue_pixels > 3000:
        color_detected = "blue"
    else:
        color_detected = "none"

    return color_detected

