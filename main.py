from vgamepad import XUSB_BUTTON

from controller import *

def idle(controller) -> None:

    while True:

        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT)
        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_LEFT_THUMB)
        wait(5)


def farm(controller) -> None:

    while True:
        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_A)
        wait(5)
        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_LEFT_THUMB)
        wait(1)
        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_Y)

        wait(2)

        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_A)

        wait(1)

        controller.left_joystick_move(0, -1)
        wait(0.5)

        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_A)
        wait(2)

        controller.left_joystick_move(0, -1)
        wait(0.4)
        controller.left_joystick_move(0, -1)
        wait(0.4)
        controller.left_joystick_move(0, -1)
        wait(0.4)
        controller.left_joystick_move(0, -1)
        wait(0.4)
        controller.left_joystick_move(0, -1)
        wait(0.4)
        controller.left_joystick_move(0, -1)
        wait(0.4)
        controller.left_joystick_move(0, -1)
        wait(0.4)
        controller.left_joystick_move(0, -1)
        wait(0.5)

        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_A)
        wait(0.4)
        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_B)
        wait(2)

        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_Y)
        wait(1)

        controller.left_joystick_move(0, -1)
        wait(1)

        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_A)

        wait(100)

        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_A)
        wait(1)

        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_A)
        """
        controller.left_joystick_move(-1, 0)
        wait(0.1)
        controller.left_joystick_move(-1, 0)
        wait(0.1)
        controller.left_joystick_move(-1, 0)
        wait(0.1)
        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_A)
        """
        wait(30)

        controller.left_joystick_move(0, 1)
        wait(1)
        controller.left_joystick_move(0, 1)
        wait(1)
        controller.left_joystick_move(0, 1)
        wait(1)

        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_A)
        wait(2)

        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_SHOULDER)
        wait(1)
        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_A)
        wait(1)

        controller.right_joystick_move(0, -1, duration=6)
        wait(1)

        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_A)
        wait(1)
        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_A)
        wait(1)
        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_B)
        wait(2)
        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_A)

        wait(50)

        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_X)

        controller._start_button(XUSB_BUTTON.XUSB_GAMEPAD_LEFT_SHOULDER)
        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_B)
        controller._stop_button(XUSB_BUTTON.XUSB_GAMEPAD_LEFT_SHOULDER)

        wait(4)

        #####

        controller._start_button(XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_THUMB)
        wait(0.1)
        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)
        wait(0.1)
        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)
        wait(0.1)
        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)
        wait(0.1)
        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)
        wait(0.1)
        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)
        wait(0.1)
        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)
        wait(0.1)
        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)
        wait(0.1)
        controller._stop_button(XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)

        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_START)

        wait(1)

        controller.left_joystick_move(0, -1)
        wait(0.5)
        controller.left_joystick_move(0, -1)
        wait(0.5)

        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_A)
        wait(1)

        controller.left_joystick_move(0, -1)
        wait(0.5)
        controller.press_button(XUSB_BUTTON.XUSB_GAMEPAD_A)

        wait(15)

if __name__ == "__main__":

    c = Controller(0.15)
    wait(5)

    idle(c)



