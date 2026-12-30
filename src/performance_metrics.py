import numpy as np


def calculate_snr(original, noisy):
    """Calculate measured Signal-to-Noise Ratio."""
    noise = noisy - original

    signal_power = np.mean(original ** 2)
    noise_power = np.mean(noise ** 2)

    if noise_power == 0:
        return float("inf")

    return 10 * np.log10(signal_power / noise_power)


def calculate_mse(original, recovered):
    """Calculate Mean Squared Error."""
    return float(np.mean((original - recovered) ** 2))


def calculate_correlation(original, recovered):
    """Calculate signal recovery correlation."""
    return float(np.corrcoef(original, recovered)[0, 1])


if __name__ == "__main__":
    original = np.array([1.0, 2.0, 3.0, 4.0])
    recovered = np.array([1.1, 2.1, 2.9, 4.0])

    print("SNR:", calculate_snr(original, recovered))
    print("MSE:", calculate_mse(original, recovered))
    print(
        "Correlation:",
        calculate_correlation(original, recovered)
    )
