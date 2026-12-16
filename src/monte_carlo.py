import numpy as np

from z_test import toss_coin, z_test


def monte_carlo_test(
    p_true,
    n,
    n_experiments=10_000,
    p0=0.5,
    alpha=0.05
):
    """Perform repeated independent Z-test experiments."""

    z_scores = []
    decisions = []

    for _ in range(n_experiments):

        observations = toss_coin(p_true, n)

        z_score, reject_h0 = z_test(
            observations, p0, alpha
        )

        z_scores.append(z_score)
        decisions.append(reject_h0)

    return np.array(z_scores), np.array(decisions)