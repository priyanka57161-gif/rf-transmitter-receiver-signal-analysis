import matplotlib.pyplot as plt


def plot_rf_signals(
    time,
    carrier,
    modulated,
    noisy_signal,
    recovered
):
    """Visualize RF transmitter and receiver waveforms."""

    signals = [
        (carrier, "RF Carrier Signal"),
        (modulated, "AM Modulated Signal"),
        (noisy_signal, "Noisy Received Signal"),
        (recovered, "Demodulated Signal")
    ]

    fig, axes = plt.subplots(
        4, 1, figsize=(12, 10)
    )

    for ax, (signal, title) in zip(axes, signals):
        ax.plot(time, signal, linewidth=0.8)
        ax.set_title(title)
        ax.set_xlabel("Time (seconds)")
        ax.set_ylabel("Amplitude")
        ax.grid(True)

    plt.tight_layout()
    plt.savefig("rf_signal_analysis.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    print("RF Signal Visualization Module Ready")
