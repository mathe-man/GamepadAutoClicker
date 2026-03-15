import time
import vgamepad as vg

# Create a virtual Xbox 360 gamepad
# This device will appear in Windows as a real controller
gamepad = vg.VX360Gamepad()

while True:
    # Press the Y button on the Xbox controller
    gamepad.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT)
    # Send the state update to Windows
    gamepad.update()
    print("DLeft pressed")

    # Wait a short moment to simulate a real press
    time.sleep(0.1)

    # Release the Y button
    gamepad.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT)
    gamepad.update()

    time.sleep(1)

    gamepad.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_THUMB)
    gamepad.update()
    time.sleep(0.1)
    gamepad.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_THUMB)
    # Send the state update again
    gamepad.update()



    # Wait 5 seconds before pressing again
    time.sleep(5)
