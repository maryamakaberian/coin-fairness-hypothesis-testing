import matplotlib.pyplot as plt
import numpy as np
from scipy import stats


def plot_statistical_power(
    sample_sizes,
    power_values,
    target_power=0.90
):
    fig, ax = plt.subplots(figsize=(10, 6))

    ax.plot(sample_sizes, power_values, marker="o")

    ax.axhline(
        target_power,
        color="red",
        linestyle="--",
        label=f"{target_power:.0%} power"
    )

    ax.set_xlabel("Number of coin tosses")
    ax.set_ylabel("Statistical power")
    ax.set_title("Statistical Power vs. Sample Size")

    ax.legend()

    return fig, ax

def plot_statistical_errors(
    z_fair,
    z_biased,
    n=100,
    p0=0.5,
    p_true=0.4,
    alpha=0.05
):
    # Theoretical distributions
    mu_z = (
        np.sqrt(n) * (p_true - p0)
        / np.sqrt(p0 * (1 - p0))
    )

    sigma_z = np.sqrt(
        p_true * (1 - p_true)
        / (p0 * (1 - p0))
    )

    z_critical = stats.norm.ppf(1 - alpha / 2)

    z = np.linspace(-7, 5, 2000)
    z = np.sort(np.append(z, [-z_critical, z_critical]))

    pdf_fair = stats.norm.pdf(z)
    pdf_biased = stats.norm.pdf(z, mu_z, sigma_z)

    rejection = np.abs(z) >= z_critical
    non_rejection = np.abs(z) <= z_critical

    # Histogram bins
    dz = 1 / np.sqrt(n * p0 * (1 - p0))

    bins = np.arange(
        min(np.min(z_fair), np.min(z_biased)) - dz / 2,
        max(np.max(z_fair), np.max(z_biased)) + dz,
        dz
    )

    fig, ax = plt.subplots(figsize=(12, 7))

    # Monte Carlo distributions
    ax.hist(
        z_fair, bins=bins, density=True,
        color="#315A80", alpha=0.15
    )

    ax.hist(
        z_biased, bins=bins, density=True,
        color="#B98539", alpha=0.15
    )

    # Statistical power
    ax.fill_between(
        z, pdf_biased,
        where=rejection,
        color="#278578", alpha=0.35,
        label="Statistical power (1 − β)"
    )

    # Type II error
    ax.fill_between(
        z, pdf_biased,
        where=non_rejection,
        color="#B98539", alpha=0.35,
        label="Type II error (β)"
    )

    # Type I error
    ax.fill_between(
        z, pdf_fair,
        where=rejection,
        color="#C0392B", alpha=0.40,
        label="Type I error (α)"
    )

    # Theoretical curves
    ax.plot(
        z, pdf_fair,
        color="#315A80", linewidth=3,
        label=f"Fair coin (p = {p0})"
    )

    ax.plot(
        z, pdf_biased,
        color="#B98539", linewidth=3,
        label=f"Biased coin (p = {p_true})"
    )

    # Critical values
    for critical in [-z_critical, z_critical]:

        ax.axvline(
            critical,
            color="gray",
            linestyle="--"
        )

        ax.text(
            critical, 0.98,
            f"{critical:.2f}",
            transform=ax.get_xaxis_transform(),
            ha="center", va="top"
        )

    # Figure styling
    ax.set_xlabel("Standardized test statistic (Z)")
    ax.set_ylabel("Probability density")
    ax.set_title(
        "The Anatomy of Statistical Errors",
        fontsize=20,
        fontweight="bold"
    )

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)

    ax.legend(loc="upper left")

    fig.tight_layout()

    return fig, ax