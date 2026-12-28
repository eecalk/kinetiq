"""Synthetic data demonstration; not a pump diagnostic."""
import argparse
import csv
import math
import random
from pathlib import Path


def rms_ac(values):
    if not values:
        raise ValueError("empty window")
    mean = sum(values) / len(values)
    return math.sqrt(sum((v - mean) ** 2 for v in values) / len(values))


def peak_hz(values, sample_rate):
    """Hann-windowed DFT, for small uniformly sampled demo windows."""
    n = len(values)
    if n < 4 or sample_rate <= 0:
        raise ValueError("invalid sample window or sample rate")
    mean = sum(values) / n
    x = [(v - mean) * (0.5 - 0.5 * math.cos(2 * math.pi * i / (n - 1)))
         for i, v in enumerate(values)]
    if max(map(abs, x)) < 1e-12:
        return None
    def power(k):
        angle = 2 * math.pi * k / n
        re = sum(v * math.cos(angle * i) for i, v in enumerate(x))
        im = sum(v * math.sin(angle * i) for i, v in enumerate(x))
        return re * re + im * im
    return max(range(1, n // 2 + 1), key=power) * sample_rate / n


def synthetic_run(condition, rate=200, seconds=2, seed=42):
    """Illustrative conditions with invented signals and a stationary gravity offset."""
    rng = random.Random(seed)
    amp, freq = {"stationary": (0.0, 0.0), "running_demo": (0.12, 25.0)}[condition]
    for i in range(rate * seconds):
        t = i / rate
        wave = amp * math.sin(2 * math.pi * freq * t)
        yield i, t, wave + rng.gauss(0, 0.008), 0.4 * wave + rng.gauss(0, 0.008), 1 + rng.gauss(0, 0.008)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("demo.csv"))
    args = parser.parse_args()
    with args.output.open("x", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["sample_index", "time_s", "ax_g", "ay_g", "az_g", "condition", "run_id"])
        for condition in ("stationary", "running_demo"):
            rows = list(synthetic_run(condition))
            writer.writerows((*row, condition, f"synthetic-{condition}") for row in rows)
            x = [row[2] for row in rows]
            y = [row[3] for row in rows]
            z = [row[4] for row in rows]
            print(f"SYNTHETIC {condition}: RMS x/y/z = {rms_ac(x):.4f}/{rms_ac(y):.4f}/{rms_ac(z):.4f} g; x peak = {peak_hz(x, 200)} Hz")
    print(f"Wrote synthetic data to {args.output}")


if __name__ == "__main__":
    main()
