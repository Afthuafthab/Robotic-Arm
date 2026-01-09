from adafruit_pca9685 import PCA9685
from board import SCL, SDA
import busio
import time

Initialize I2C bus and PCA9685
i2c = busio.I2C(SCL, SDA)
pca = PCA9685(i2c)
pca.frequency = 50  # Standard for servo motors

# Function to set servo angle (0° to 180°)
def set_servo_angle(channel, angle):
    pulse = int(4096 * ((angle * 11) + 500) / 20000)
    pca.channels[channel].duty_cycle = pulse

# Function to simulate pick and place based on color
def move_to_bin(color):
    print(f"Moving servo for {color} bin")

    # Example: Assume you use 3 servos: base (0), arm (1), gripper (2)
    
    # Pick position
    set_servo_angle(0, 90)   # base straight
    set_servo_angle(1, 45)   # arm down
    set_servo_angle(2, 60)   # open gripper
    time.sleep(1)

    set_servo_angle(2, 10)   # close gripper to pick
    time.sleep(0.5)

    # Move to bin (angles can be adjusted)
    if color == "red":
        set_servo_angle(0, 45)  # base turns left
    elif color == "blue":
        set_servo_angle(0, 135)  # base turns right

    set_servo_angle(1, 70)   # lift object
    time.sleep(1)

    set_servo_angle(2, 60)   # open gripper to drop
    time.sleep(0.5)

    # Reset to default position
    set_servo_angle(0, 90)
    set_servo_angle(1, 45)
    set_servo_angle(2, 10)
    time.sleep(1)

if __name__ == "__main__":
    move_to_bin("red")
