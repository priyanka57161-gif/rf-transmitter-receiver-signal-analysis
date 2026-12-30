
# RF Transmitter and Receiver Architecture

## System Overview

This project simulates an RF communication system
using Python.

## Communication Flow

```text
Message Signal
      |
      v
Signal Generator
      |
      v
RF Carrier Generation
      |
      v
AM Modulation
      |
      v
AWGN Communication Channel
      |
      v
AM Demodulation
      |
      v
Recovered Message Signal
      |
      v
Performance Evaluation
      |
      v
Signal Visualization
```

## Main Modules

| Module | Responsibility |
|---|---|
| signal_generator.py | Carrier and message generation |
| modulation.py | AM modulation |
| demodulation.py | Message recovery |
| noise_analysis.py | AWGN channel simulation |
| performance_metrics.py | SNR, MSE and correlation |
| signal_visualization.py | Signal waveform plots |
| main.py | Complete system integration |

## Technologies

- Python 3.11
- NumPy
- SciPy
- Matplotlib
- Pytest
- GitHub Actions

## Testing

Automated unit tests validate signal generation,
modulation, demodulation, noise and performance metrics.
