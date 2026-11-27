from pathlib import Path
import csv
import math
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent

def number(row, key):
    try:
        value = float(row[key])
        return value if math.isfinite(value) else None
    except (ValueError, TypeError, KeyError):
        return None


def plot_runs():
    with (ROOT / 'training_runs.csv').open(newline='') as f:
        rows = list(csv.DictReader(f))
    fig, ax = plt.subplots(figsize=(9, 5))
    points = 0
    for row in rows:
        n, d, train, val = (number(row, key) for key in ('parameters','unique_tokens','train_loss','val_loss'))
        if n is None or d is None or n <= 0 or d <= 0 or train is None or val is None:
            continue
        ratio, gap = d / n, val - train
        ax.scatter(ratio, gap)
        ax.annotate(f"Day {row['day']} {row['run']}", (ratio, gap), xytext=(5, 6), textcoords='offset points', fontsize=8)
        points += 1
    ax.set_xscale('log')
    ax.axvline(20, linestyle='--', label='Chinchilla heuristic (20)')
    ax.axhline(0, linestyle=':', linewidth=1)
    if not points:
        ax.set_xlim(.001, 100)
        ax.set_ylim(-.1, 1)
        ax.text(.5, .55, 'No complete verified runs available\nFill in the missing metrics to plot observations.', transform=ax.transAxes, ha='center', va='center')
    ax.set(xlabel='Unique training tokens per parameter (log scale)', ylabel='Validation loss − training loss', title='Data-to-parameter ratio vs. generalization gap')
    ax.legend(); ax.grid(alpha=.2); fig.tight_layout()
    fig.savefig(ROOT / 'scaling_analysis.png', dpi=180)
    plt.close(fig)
    print(f'Plotted {points} complete runs; skipped {len(rows)-points} incomplete rows.')

if __name__ == '__main__':
    plot_runs()
