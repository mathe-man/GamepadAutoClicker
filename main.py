import time
import vgamepad as vg
from vgamepad.lin.virtual_gamepad import VGamepad

# Create a virtual Xbox 360 gamepad
# This device will appear in Windows as a real controller
gamepad = vg.VX360Gamepad()

# Short for time.sleep, to make the code more readable
def wait(duration: float):
    time.sleep(duration)

def press_button(button: vg.XUSB_BUTTON, duration: float = 0.05, controller: vg.VX360Gamepad = gamepad):
    controller.press_button(button)  # Press
    controller.update() # Send the 'button pressed' state

    wait(duration) # Simulate the button being held down for a (short) moment

    controller.release_button(button) # Release
    controller.update() # Send the 'button released' state

    print(f"Pressed {button} for {duration} seconds")


def left_joystick_move(x: float, y: float, duration: float = 0.05, controller: vg.VX360Gamepad = gamepad):
    controller.left_joystick(x_value=x, y_value=y) # Move the left joystick to the specified position
    controller.update() # Send the 'joystick moved' state

    wait(duration) # Simulate the joystick being held in that position for a moment

    controller.left_joystick(x_value=0, y_value=0) # Return the joystick to the neutral position
    controller.update() # Send the 'joystick released' state

    print(f"Moved left joystick to ({x}, {y}) for {duration} seconds")

def right_joystick_move(x: float, y: float, duration: float = 0.05, controller: vg.VX360Gamepad = gamepad):
    controller.right_joystick(x_value=x, y_value=y) # Move the right joystick to the specified position
    controller.update() # Send the 'joystick moved' state

    wait(duration) # Simulate the joystick being held in that position for a moment

    controller.right_joystick(x_value=0, y_value=0) # Return the joystick to the neutral position
    controller.update() # Send the 'joystick released' state

    print(f"Moved right joystick to ({x}, {y}) for {duration} seconds")

while True:

    press_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_Y)
    press_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT)
    wait(0.9)