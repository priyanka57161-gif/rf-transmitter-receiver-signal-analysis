
import numpy as np

from src.signal_generator import (
    generate_carrier,
    generate_message
)
from src.modulation import am_modulation
from src.demodulation import am_demodulation
from src.noise_analysis import add_awgn


def test_carrier_generation():
    time, carrier = generate_carrier(
        10000, 100000, 0.01
    )

    assert len(time) == 1000
    assert len(carrier) == 1000
    assert np.max(np.abs(carrier)) <= 1.0


def test_message_generation():
    time, message = generate_message(
        1000, 100000, 0.01
    )

    assert len(time) == 1000
    assert np.max(np.abs(message)) <= 1.0


def test_am_modulation():
    time = np.arange(0, 0.01, 1 / 100000)

    carrier = np.sin(2 * np.pi * 10000 * time)
    message = np.sin(2 * np.pi * 1000 * time)

    modulated = am_modulation(
        carrier, message, 0.5
    )

    assert len(modulated) == len(carrier)
    assert np.max(np.abs(modulated)) <= 1.5


def test_invalid_modulation_index():
    carrier = np.ones(100)
    message = np.ones(100)

    try:
        am_modulation(carrier, message, 1.5)
        assert False, "Expected ValueError"
    except ValueError:
        pass


def test_awgn_noise():
    signal = np.ones(10000)

    noisy = add_awgn(signal, 20)

    assert len(noisy) == len(signal)
    assert not np.array_equal(noisy, signal)


def test_am_demodulation():
    fs = 100000
    duration = 0.1
    time = np.arange(0, duration, 1 / fs)

    message = np.sin(2 * np.pi * 1000 * time)
    carrier = np.sin(2 * np.pi * 10000 * time)

    modulated = (1 + 0.5 * message) * carrier

    recovered = am_demodulation(
        modulated, 10000, fs, 3000
    )

    correlation = np.corrcoef(
        message, recovered
    )[0, 1]

    assert len(recovered) == len(message)
    assert correlation > 0.95
from src.performance_metrics import (
    calculate_snr,
    calculate_mse,
    calculate_correlation
)


def test_mse_calculation():
    original = np.array([1.0, 2.0, 3.0])
    recovered = np.array([1.0, 2.0, 3.0])

    assert calculate_mse(original, recovered) == 0.0


def test_correlation_calculation():
    original = np.array([1.0, 2.0, 3.0, 4.0])
    recovered = np.array([2.0, 4.0, 6.0, 8.0])

    assert calculate_correlation(
        original, recovered
    ) > 0.99


def test_snr_calculation():
    original = np.ones(1000)
    noisy = original + np.full(1000, 0.1)

    snr = calculate_snr(original, noisy)

    assert np.isfinite(snr)
    assert snr > 0

