import numpy as np
from scipy.signal import butter, filtfilt, hilbert


def am_demodulation(
    received_signal,
    carrier_frequency,
    sampling_rate,
    cutoff_frequency,
    modulation_index=0.5
):
    """Recover the original message using envelope detection."""

    if not 0 < modulation_index <= 1:
        raise ValueError("Invalid modulation index")

    analytic_signal = hilbert(received_signal)
    envelope = np.abs(analytic_signal)

    b, a = butter(
        4,
        cutoff_frequency / (sampling_rate / 2),
        btype="low"
    )

    recovered_signal = filtfilt(b, a, envelope)

    recovered_signal -= np.mean(recovered_signal)

    recovered_signal /= modulation_index

    return recovered_signal


if __name__ == "__main__":
    fs = 100000
    duration = 0.05
    time = np.arange(0, duration, 1 / fs)

    message = np.sin(2 * np.pi * 1000 * time)
    carrier = np.sin(2 * np.pi * 10000 * time)

    modulated = (1 + 0.5 * message) * carrier

    recovered = am_demodulation(
        modulated, 10000, fs, 3000, 0.5
    )

    print("AM Demodulation Completed")
    print("Original Message Recovered")
    print("Recovered Samples:", len(recovered))
