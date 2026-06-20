import time
import vgamepad as vg


def wait(duration: float):
    time.sleep(duration)


class Controller:
    def __init__(self, default_duration: float = 0.05):
        self.gamepad = vg.VX360Gamepad()
        self.default_duration = default_duration

    # ==================== BUTTON CONTROL ====================
    def _start_button(self, button: vg.XUSB_BUTTON):
        """Start pressing a button"""
        self.gamepad.press_button(button)
        self.gamepad.update()
        print(f"Button pressed: {button}")

    def _stop_button(self, button: vg.XUSB_BUTTON):
        """Stop pressing a button"""
        self.gamepad.release_button(button)
        self.gamepad.update()
        print(f"Button released: {button}")

    def press_button(self, button: vg.XUSB_BUTTON, duration: float = None):
        """Press a button for a duration"""
        if duration is None:
            duration = self.default_duration

        self._start_button(button)
        wait(duration)
        self._stop_button(button)

        print(f"Pressed {button} for {duration} seconds")

    # ==================== LEFT JOYSTICK CONTROL ====================
    def _start_left_joystick(self, x: float, y: float):
        """Start moving left joystick"""
        self.gamepad.left_joystick(x_value=int(x * 32767), y_value=int(y * 32767))
        self.gamepad.update()
        print(f"Left joystick moved to ({x}, {y})")

    def _stop_left_joystick(self):
        """Stop left joystick (return to neutral)"""
        self.gamepad.left_joystick(x_value=0, y_value=0)
        self.gamepad.update()
        print(f"Left joystick released (neutral)")

    def left_joystick_move(self, x: float, y: float, duration: float = None):
        """Move left joystick for a duration"""
        if duration is None:
            duration = self.default_duration

        self._start_left_joystick(x, y)
        wait(duration)
        self._stop_left_joystick()

        print(f"Moved left joystick to ({x}, {y}) for {duration} seconds")

    # ==================== RIGHT JOYSTICK CONTROL ====================
    def _start_right_joystick(self, x: float, y: float):
        """Start moving right joystick"""
        self.gamepad.right_joystick(x_value= int(x * 32767), y_value= int(y * 32767))
        self.gamepad.update()
        print(f"Right joystick moved to ({x}, {y})")

    def _stop_right_joystick(self):
        """Stop right joystick (return to neutral)"""
        self.gamepad.right_joystick(x_value=0, y_value=0)
        self.gamepad.update()
        print(f"Right joystick released (neutral)")

    def right_joystick_move(self, x: float, y: float, duration: float = None):
        """Move right joystick for a duration"""
        if duration is None:
            duration = self.default_duration

        self._start_right_joystick(x, y)
        wait(duration)
        self._stop_right_joystick()

        print(f"Moved right joystick to ({x}, {y}) for {duration} seconds")

    # ==================== LEFT TRIGGER CONTROL ====================
    def _start_left_trigger(self, value: float):
        """Start pressing left trigger"""
        self.gamepad.left_trigger(value=value)
        self.gamepad.update()
        print(f"Left trigger pressed to {value}")

    def _stop_left_trigger(self):
        """Stop pressing left trigger (return to neutral)"""
        self.gamepad.left_trigger(value=0)
        self.gamepad.update()
        print(f"Left trigger released (neutral)")

    def left_trigger(self, value: float, duration: float = None):
        """Press left trigger for a duration"""
        if duration is None:
            duration = self.default_duration

        self._start_left_trigger(value)
        wait(duration)
        self._stop_left_trigger()

        print(f"Moved left trigger to {value} for {duration} seconds")

    # ==================== RIGHT TRIGGER CONTROL ====================
    def _start_right_trigger(self, value: float):
        """Start pressing right trigger"""
        self.gamepad.right_trigger(value=value)
        self.gamepad.update()
        print(f"Right trigger pressed to {value}")

    def _stop_right_trigger(self):
        """Stop pressing right trigger (return to neutral)"""
        self.gamepad.right_trigger(value=0)
        self.gamepad.update()
        print(f"Right trigger released (neutral)")

    def right_trigger(self, value: float, duration: float = None):
        """Press right trigger for a duration"""
        if duration is None:
            duration = self.default_duration

        self._start_right_trigger(value)
        wait(duration)
        self._stop_right_trigger()

        print(f"Moved right trigger to {value} for {duration} seconds")