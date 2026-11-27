
import csv
import math
import matplotlib.pyplot as plt

from pathlib import Path

ROOT = Path(__file__).resolve().parent


def plot_runs():

    fig, ax = plt.subplots(figsize=(10, 6))

    groups = {}

    with (ROOT / "training_runs.csv").open(
        newline="", encoding="utf-8-sig"
    ) as f:

        for row in csv.DictReader(f):

            required = [
                "parameters",
                "unique_tokens",
                "train_loss",
                "val_loss",
                "train_chars_per_token",
                "val_chars_per_token"
            ]

            # Skip runs with missing measurements
            if not all(row.get(key) for key in required):
                continue

            N = float(row["parameters"])
            D = float(row["unique_tokens"])

            train_loss = float(row["train_loss"])
            val_loss = float(row["val_loss"])

            train_cpt = float(row["train_chars_per_token"])
            val_cpt = float(row["val_chars_per_token"])

            # Convert both losses to bits per character
            train_bpc = train_loss / (
                math.log(2) * train_cpt
            )

            val_bpc = val_loss / (
                math.log(2) * val_cpt
            )

            ratio = D / N
            gap = val_bpc - train_bpc

            group = row["unit"].upper()

            groups.setdefault(group, []).append((ratio, gap))

    # One legend entry per tokenizer
    for group, points in groups.items():

        ratios, gaps = zip(*points)

        ax.scatter(
            ratios,
            gaps,
            label=group,
            s=65,
            alpha=0.8
        )

    ax.axvline(
        20,
        linestyle="--",
        label="Chinchilla target (20)"
    )

    ax.axhline(0, linestyle=":", alpha=0.5)

    ax.set_xscale("log")

    ax.set_xlabel("Unique training tokens per parameter (log scale)")

    ax.set_ylabel("Validation − training (bits per character)")

    ax.set_title("Tokens per Parameter vs Final-Epoch Generalization Gap")

    ax.legend()
    ax.grid(True, alpha=0.2)

    fig.tight_layout()

    fig.savefig(
        ROOT / "scaling_analysis.png",
        dpi=300
    )

    plt.show()


if __name__ == "__main__":
    plot_runs()
