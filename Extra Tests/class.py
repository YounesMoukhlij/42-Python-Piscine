from abc import ABC, abstractmethod

class BatteryTester(ABC):
    """
    Abstract Class (The Interface)
    Exposes: start_test(), stop_test()
    Hides: Hardware-specific communication protocols
    """

    def __init__(self, model_name):
        self.model_name = model_name

    @abstractmethod
    def _establish_connection(self):
        """Hidden: Each hardware has a different way to connect."""
        pass

    @abstractmethod
    def _send_voltage_signal(self, volts):
        """Hidden: The electrical command varies by manufacturer."""
        pass

    # --- EXPOSED FUNCTIONALITY ---
    def start_test(self, target_voltage):
        """The user only calls this. They don't care how the signal is sent."""
        print(f"--- Initializing {self.model_name} ---")
        self._establish_connection()
        self._send_voltage_signal(target_voltage)
        print("Test is now running.")

class LabCycler(BatteryTester):
    """Hidden Implementation for high-end Ethernet cycler"""

    def _establish_connection(self):
        print("Connecting via TCP/IP Protocol on port p5000...")

    def _send_voltage_signal(self, volts):
        print(f"Sending encrypted HEX command for {volts}V to laboratory hardware.")

class ArduinoTester(BatteryTester):
    """Hidden Implementation for cheap USB/Serial tester"""

    def _establish_connection(self):
        print("Opening Serial Port COM3 at 9600 baud...")

    def _send_voltage_signal(self, volts):
        print(f"Writing raw PWM signal for {volts}V to pin 10.")






if __name__ == "__main__":
    # 1. We have two different types of hardware
    lab_hardware = LabCycler("High-End Biologic Cycler")
    diy_hardware = ArduinoTester("Student Lab Arduino")

    # 2. We use them EXACTLY the same way
    # This is the beauty of abstraction: the command is the same!

    print("ACTION: Starting Lab Test...")
    lab_hardware.start_test(4.2)  # Target 4.2V for Lithium

    print("\n" + "="*30 + "\n")

    print("ACTION: Starting DIY Test...")
    diy_hardware.start_test(3.3)  # Target 3.3V for Sodium
