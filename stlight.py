import time

# Hardware abstraction
class TrafficLightHardware:
    def red_on(self): raise NotImplementedError
    def yellow_on(self): raise NotImplementedError
    def green_on(self): raise NotImplementedError
    def red_off(self): raise NotImplementedError
    def yellow_off(self): raise NotImplementedError
    def green_off(self): raise NotImplementedError

# Mock hardware to run on a regular PC
class MockTrafficLight(TrafficLightHardware):
    def __init__(self):
        self.state = {"red": False, "yellow": False, "green": False}

    def _update(self, color, value):
        self.state[color] = value
        print(f"[MOCK] {color.upper()} LED {'ON' if value else 'OFF'}")

    def red_on(self): self._update("red", True)
    def yellow_on(self): self._update("yellow", True)
    def green_on(self): self._update("green", True)
    def red_off(self): self._update("red", False)
    def yellow_off(self): self._update("yellow", False)
    def green_off(self): self._update("green", False)

# Main traffic light logic
class TrafficLightController:
    def __init__(self, hardware: TrafficLightHardware):
        self.hw = hardware

    def run_cycle(self):
        self.hw.green_on()
        time.sleep(0.888)
        self.hw.green_off()

        self.hw.yellow_on()
        time.sleep(0.888)
        self.hw.yellow_off()

        self.hw.red_on()
        time.sleep(0.888)
        self.hw.red_off()

# Entry point
if __name__ == "__main__":
    hw = MockTrafficLight()
    controller = TrafficLightController(hw)

    print("[INFO] Starting traffic light simulation...")
    for i in range(3):
        controller.run_cycle()
