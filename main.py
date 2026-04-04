import time
import vgamepad as vg
from vgamepad.lin.virtual_gamepad import VGamepad

# Create a virtual Xbox 360 gamepad
# This device will appear in Windows as a real controller
gamepad = vg.VX360Gamepad()

# Short for time.sleep, to make the code more readable
def wait(duration: float):
    time.sleep(duration)

def press_button(button: vg.XUSB_BUTTON, duration: float = 0.05, controller: VGamepad.VX360Gamepad = gamepad):
    controller.press_button(button)  # Press
    controller.update() # Send the 'button pressed' state

    wait(duration) # Simulate the button being held down for a (short) moment

    controller.release_button(button) # Release
    controller.update() # Send the 'button released' state

    print(f"Pressed {button} for {duration} seconds")


gamepad.

while True:

    press_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_Y)
    press_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT)
    wait(0.9)