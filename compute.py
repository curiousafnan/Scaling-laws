import math
import argparse


def compute_optimal(C):
    if not math.isfinite(C) or C <= 0:
        raise ValueError('C must be finite and positive')
    N_opt = math.sqrt(C / 120)
    return N_opt, 20 * N_opt


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('C', type=float, help='Training compute in FLOPs')
    args = parser.parse_args()
    n, d = compute_optimal(args.C)
    print(f'N_opt = {n:,.12g}\nD_opt = {d:,.12g}')
