# RF Transmitter and Receiver Signal Analysis

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Testing](https://img.shields.io/badge/Tests-Passing-brightgreen)
![Communication](https://img.shields.io/badge/Domain-RF%20Communication-orange)
![License](https://img.shields.io/badge/License-MIT-green)

## Overview

A Python-based simulation of an RF communication
system demonstrating signal generation, amplitude
modulation, channel noise, demodulation and
signal performance evaluation.

## Features

- RF carrier and message signal generation
- Amplitude Modulation (AM)
- AM envelope detection and demodulation
- Additive White Gaussian Noise (AWGN) simulation
- Signal-to-Noise Ratio (SNR) measurement
- Mean Squared Error (MSE) calculation
- Signal recovery correlation analysis
- CRO-style waveform visualization
- Automated unit testing using Pytest
- GitHub Actions CI integration

## System Architecture

Message Signal
      |
      v
Signal Generator
      |
      v
AM Modulation
      |
      v
AWGN Channel
      |
      v
AM Demodulation
      |
      v
Performance Evaluation
      |
      v
Signal Visualization

See [Architecture Documentation](docs/architecture.md).

## Technology Stack

- Python 3.11
- NumPy
- SciPy
- Matplotlib
- Pytest
- GitHub Actions

## Project Structure

```text
rf-transmitter-receiver-signal-analysis/
|
|-- src/
|   |-- signal_generator.py
|   |-- modulation.py
|   |-- demodulation.py
|   |-- noise_analysis.py
|   |-- performance_metrics.py
|   |-- signal_visualization.py
|   |-- main.py
|
|-- tests/
|   |-- test_rf_system.py
|
|-- docs/
|   |-- architecture.md
|
|-- .github/
|   |-- workflows/
|       |-- rf-system-ci.yml
|
|-- requirements.txt
|-- README.md
```

## Installation

```bash
git clone https://github.com/priyanka57161-gif/rf-transmitter-receiver-signal-analysis.git

cd rf-transmitter-receiver-signal-analysis

pip install -r requirements.txt
```

## Run the Project

```bash
python -m src.main
```

## Run Tests

```bash
python -m pytest tests/ -v
```

## Performance Evaluation

The system evaluates:

- Measured SNR in dB
- Mean Squared Error
- Signal recovery correlation

## Learning Outcomes

- Understanding RF communication fundamentals
- AM modulation and demodulation
- Communication channel noise simulation
- Signal processing using Python
- Automated testing and CI workflows

## Disclaimer

This is a software-based RF communication
simulation. It does not represent a physical
RF hardware transmitter or receiver.

## Author

Priyanka Erla

GitHub: https://github.com/priyanka57161-gif
