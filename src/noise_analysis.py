
import numpy as np


def add_awgn(signal, snr_db, seed=42):
    """
    Add Additive White Gaussian Noise (AWGN)
    to a communication signal.
    """

    rng = np.random.default_rng(seed)

    signal_power = np.mean(signal ** 2)

    if signal_power == 0:
        raise ValueError("Input signal power cannot be zero")

    snr_linear = 10 ** (snr_db / 10)

    noise_power = signal_power / snr_linear

    noise = rng.normal(
        0,
        np.sqrt(noise_power),
        size=signal.shape
    )

    noisy_signal = signal + noise

    return noisy_signal


if __name__ == "__main__":

    fs = 100000
    duration = 0.01

    time = np.arange(0, duration, 1 / fs)

    carrier = np.sin(2 * np.pi * 10000 * time)
    message = np.sin(2 * np.pi * 1000 * time)

    am_signal = (1 + 0.5 * message) * carrier

    received_signal = add_awgn(
        am_signal,
        snr_db=20
    )

    print("RF Channel Noise Analysis")
    print("Input Samples:", len(am_signal))
    print("Received Samples:", len(received_signal))
    print("SNR: 20 dB")
    print("AWGN successfully added")
