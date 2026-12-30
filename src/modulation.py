import numpy as np


def am_modulation(carrier, message, modulation_index=0.5):
    """
    Perform Amplitude Modulation (AM).
    """
    if not 0 <= modulation_index <= 1:
        raise ValueError(
            "Modulation index must be between 0 and 1"
        )

    normalized_message = message / np.max(
        np.abs(message)
    )

    modulated_signal = (
        1 + modulation_index * normalized_message
    ) * carrier

    return modulated_signal


if __name__ == "__main__":
    sampling_rate = 100000
    duration = 0.01
    time = np.arange(
        0, duration, 1 / sampling_rate
    )

    carrier = np.sin(2 * np.pi * 10000 * time)
    message = np.sin(2 * np.pi * 1000 * time)

    am_signal = am_modulation(
        carrier, message, 0.5
    )

    print("AM Modulation Completed")
    print("Modulation Index: 0.5")
    print("Generated Samples:", len(am_signal))
