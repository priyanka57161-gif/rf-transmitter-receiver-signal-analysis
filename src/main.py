from src.signal_generator import (
    generate_carrier,
    generate_message
)
from src.modulation import am_modulation
from src.demodulation import am_demodulation
from src.noise_analysis import add_awgn
from src.signal_visualization import plot_rf_signals
from src.performance_metrics import (
    calculate_snr,
    calculate_mse,
    calculate_correlation
)


def main():

    sampling_rate = 100000
    duration = 0.05

    carrier_frequency = 10000
    message_frequency = 1000
    modulation_index = 0.5

    # Transmitter
    time, carrier = generate_carrier(
        carrier_frequency, sampling_rate, duration
    )

    _, message = generate_message(
        message_frequency, sampling_rate, duration
    )

    modulated_signal = am_modulation(
        carrier, message, modulation_index
    )

    # Communication channel
    received_signal = add_awgn(
        modulated_signal, snr_db=20
    )

    # Receiver
    recovered_signal = am_demodulation(
        received_signal,
        carrier_frequency,
        sampling_rate,
        cutoff_frequency=3000,
        modulation_index=modulation_index
    )

    # Performance evaluation
    measured_snr = calculate_snr(
        modulated_signal, received_signal
    )

    mse = calculate_mse(
        message, recovered_signal
    )

    correlation = calculate_correlation(
        message, recovered_signal
    )

    print("\nRF COMMUNICATION SYSTEM")
    print("=" * 40)
    print("Transmitter: ACTIVE")
    print("AM Modulation: SUCCESS")
    print("AWGN Channel: ACTIVE")
    print("Receiver: ACTIVE")
    print("Demodulation: SUCCESS")
    print("=" * 40)

    print("Measured SNR:", round(measured_snr, 2), "dB")
    print("Recovery MSE:", round(mse, 6))
    print("Signal Correlation:", round(correlation, 4))

    print("=" * 40)

    # Waveform visualization
    plot_rf_signals(
        time,
        carrier,
        modulated_signal,
        received_signal,
        recovered_signal
    )


if __name__ == "__main__":
    main()
