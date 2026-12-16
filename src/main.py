import numpy as np
import matplotlib.pyplot as plt

from monte_carlo import monte_carlo_test
from visualization import plot_statistical_power
from visualization import (
    plot_statistical_power,
    plot_statistical_errors
)


def main():

    # Experiment parameters
    p0 = 0.5
    p_true = 0.4
    alpha = 0.05
    n = 100
    n_experiments = 10_000

    # Fair coin simulation
    z_fair, decisions_fair = monte_carlo_test(
        p0, n, n_experiments, p0, alpha
    )

    # Biased coin simulation
    z_biased, decisions_biased = monte_carlo_test(
        p_true, n, n_experiments, p0, alpha
    )

    # Statistical errors
    type_one_error = np.mean(decisions_fair)
    power = np.mean(decisions_biased)
    beta = 1 - power

    print(f"Type I error: {type_one_error:.2%}")
    print(f"Type II error: {beta:.2%}")
    print(f"Statistical power: {power:.2%}")

    # Statistical power versus sample size
    sample_sizes = np.arange(20, 501, 20)
    power_values = []

    for n in sample_sizes:

        _, decisions = monte_carlo_test(
            p_true, n, n_experiments, p0, alpha
        )

        power_values.append(np.mean(decisions))

    power_values = np.array(power_values)

    # Find the required sample size
    target_power = 0.90
    valid_sizes = sample_sizes[power_values >= target_power]

    if len(valid_sizes) > 0:
        print(f"First successful sample size: {valid_sizes[0]}")

    # Visualization
    fig, ax = plot_statistical_power(
        sample_sizes, power_values, target_power
    )


    fig_errors, ax_errors = plot_statistical_errors(
        z_fair,
        z_biased,
        n=100,
        p0=p0,
        p_true=p_true,
        alpha=alpha
    )

    fig.savefig(
        "statistical_power.png",
        dpi=300,
        bbox_inches="tight"
    )

    fig_errors.savefig(
        "statistical_errors.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()


if __name__ == "__main__":
    main()