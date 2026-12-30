
import numpy as np


def generate_carrier(frequency, sampling_rate, duration):
    """Generate an RF carrier signal."""
    time = np.arange(
        0, duration, 1 / sampling_rate
    )
    carrier = np.sin(2 * np.pi * frequency * time)
    return time, carrier


def generate_message(frequency, sampling_rate, duration):
    """Generate a low-frequency message signal."""
    time = np.arange(
        0, duration, 1 / sampling_rate
    )
    message = np.sin(2 * np.pi * frequency * time)
    return time, message


if __name__ == "__main__":
    fs = 100000
    duration = 0.01

    time, carrier = generate_carrier(
        10000, fs, duration
    )

    _, message = generate_message(
        1000, fs, duration
    )

    print("RF Signal Generator Initialized")
    print("Sampling Rate:", fs, "Hz")
    print("Carrier Samples:", len(carrier))
    print("Message Samples:", len(message))
