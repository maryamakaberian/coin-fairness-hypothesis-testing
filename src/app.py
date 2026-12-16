
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

from monte_carlo import monte_carlo_test


# ==========================================
# 1. Page configuration
# ==========================================

st.set_page_config(
    page_title="Coin Fairness Lab",
    page_icon="🪙",
    layout="wide"
)

# Color palette
NAVY = "#315A80"
GOLD = "#B98539"
RED = "#C0392B"
TEAL = "#278578"
GRAY = "#64748B"


st.title("🪙 Coin Fairness Lab")

st.markdown(
    """
    ### How many observations do we need to detect a genuine bias?

    Explore hypothesis testing, statistical errors,
    and statistical power through interactive
    Monte Carlo simulations.
    """
)


# ==========================================
# 2. Sidebar: Experiment parameters
# ==========================================

st.sidebar.header("Experiment Parameters")

p0 = 0.5

p_true = st.sidebar.slider(
    "True probability of heads",
    min_value=0.10,
    max_value=0.90,
    value=0.40,
    step=0.01
)

n = st.sidebar.slider(
    "Number of coin tosses per experiment",
    min_value=20,
    max_value=1000,
    value=100,
    step=20
)

alpha = st.sidebar.selectbox(
    "Significance level (α)",
    options=[0.01, 0.05, 0.10],
    index=1
)

n_experiments = st.sidebar.selectbox(
    "Number of Monte Carlo experiments",
    options=[1000, 5000, 10000],
    index=2
)

target_power = st.sidebar.selectbox(
    "Target statistical power",
    options=[0.80, 0.90, 0.95],
    index=1
)

is_fair = np.isclose(p_true, p0)

effect_size = abs(p_true - p0)

z_critical = stats.norm.ppf(1 - alpha / 2)

st.sidebar.divider()

st.sidebar.metric(
    "Effect size |p − p₀|",
    f"{effect_size:.2f}"
)

st.sidebar.metric(
    "Critical Z-values",
    f"±{z_critical:.3f}"
)

st.sidebar.caption(
    "Increasing the number of tosses generally "
    "increases statistical power. Increasing the "
    "number of Monte Carlo experiments improves "
    "the precision of our estimates."
)


# ==========================================
# 3. Statistical framework
# ==========================================

with st.expander("Understanding the hypothesis test"):

    st.markdown("**Null hypothesis:**")
    st.latex(r"H_0: p = 0.5")

    st.markdown("**Alternative hypothesis:**")
    st.latex(r"H_1: p \neq 0.5")

    st.markdown("**Standardized test statistic:**")

    st.latex(
        r"Z = \frac{S_n-np_0}"
        r"{\sqrt{np_0(1-p_0)}}"
    )

    st.markdown("**Decision rule:**")

    st.latex(
        r"\mathrm{Reject}\ H_0"
        r"\quad \mathrm{if}\quad"
        r"|Z| > z_{1-\alpha/2}"
    )

    st.markdown(
        "The same test statistic and decision rule "
        "are used regardless of whether the actual "
        "coin is fair or biased."
    )


# ==========================================
# 4. Monte Carlo simulations
# ==========================================

@st.cache_data(show_spinner=False)
def run_simulation(
    p_true,
    n,
    n_experiments,
    p0,
    alpha
):

    return monte_carlo_test(
        p_true,
        n,
        n_experiments,
        p0,
        alpha
    )


with st.spinner("Running Monte Carlo simulations..."):

    z_fair, decisions_fair = run_simulation(
        p0,
        n,
        n_experiments,
        p0,
        alpha
    )

    if is_fair:

        z_biased = z_fair
        decisions_biased = decisions_fair

    else:

        z_biased, decisions_biased = run_simulation(
            p_true,
            n,
            n_experiments,
            p0,
            alpha
        )


# ==========================================
# 5. Statistical metrics
# ==========================================

type_one_error = np.mean(decisions_fair)

rejection_rate = np.mean(decisions_biased)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Nominal significance level",
    f"{alpha:.1%}"
)

col2.metric(
    "Estimated Type I Error",
    f"{type_one_error:.2%}"
)

if is_fair:

    col3.metric("Type II Error", "N/A")
    col4.metric("Statistical Power", "N/A")

    st.info(
        "The selected coin is fair. Rejecting the "
        "null hypothesis represents a Type I error. "
        "Type II error and power against a biased "
        "alternative are not applicable here."
    )

else:

    statistical_power = rejection_rate
    beta = 1 - statistical_power

    col3.metric(
        "Type II Error (β)",
        f"{beta:.2%}"
    )

    col4.metric(
        "Statistical Power (1 − β)",
        f"{statistical_power:.2%}"
    )


# ==========================================
# 6. Theoretical distributions
# ==========================================

mu_z = (
    np.sqrt(n) * (p_true - p0)
    / np.sqrt(p0 * (1 - p0))
)

sigma_z = np.sqrt(
    p_true * (1 - p_true)
    / (p0 * (1 - p0))
)

# Dynamic plotting range
z_min = min(
    -5,
    mu_z - 5 * sigma_z,
    np.min(z_fair),
    np.min(z_biased)
)

z_max = max(
    5,
    mu_z + 5 * sigma_z,
    np.max(z_fair),
    np.max(z_biased)
)

z = np.linspace(z_min, z_max, 3000)

# Include exact critical values
z = np.sort(
    np.append(z, [-z_critical, z_critical])
)

pdf_fair = stats.norm.pdf(z, 0, 1)

pdf_biased = stats.norm.pdf(
    z,
    mu_z,
    sigma_z
)

rejection = np.abs(z) >= z_critical

non_rejection = np.abs(z) <= z_critical


# ==========================================
# 7. Distribution visualization
# ==========================================

st.divider()

st.header("The Anatomy of Statistical Errors")

fig, ax = plt.subplots(figsize=(12, 6))

# Histogram bin width
dz = 1 / np.sqrt(n * p0 * (1 - p0))

bins = np.arange(
    min(np.min(z_fair), np.min(z_biased)) - dz / 2,
    max(np.max(z_fair), np.max(z_biased)) + dz,
    dz
)

# Fair coin histogram
ax.hist(
    z_fair,
    bins=bins,
    density=True,
    color=NAVY,
    alpha=0.15,
    edgecolor="white"
)

# Biased coin histogram
if not is_fair:

    ax.hist(
        z_biased,
        bins=bins,
        density=True,
        color=GOLD,
        alpha=0.15,
        edgecolor="white"
    )

    # Statistical power
    ax.fill_between(
        z,
        pdf_biased,
        where=rejection,
        color=TEAL,
        alpha=0.35,
        label="Statistical power (1 − β)"
    )

    # Type II error
    ax.fill_between(
        z,
        pdf_biased,
        where=non_rejection,
        color=GOLD,
        alpha=0.35,
        label="Type II error (β)"
    )

else:

    # Correct non-rejection for a fair coin
    ax.fill_between(
        z,
        pdf_fair,
        where=non_rejection,
        color=NAVY,
        alpha=0.15,
        label="Correct non-rejection"
    )

# Type I error
ax.fill_between(
    z,
    pdf_fair,
    where=rejection,
    color=RED,
    alpha=0.40,
    label="Type I error"
)

# Fair coin theoretical curve
ax.plot(
    z,
    pdf_fair,
    color=NAVY,
    linewidth=3,
    label=f"Fair coin (p = {p0:.2f})"
)

# Biased coin theoretical curve
if not is_fair:

    ax.plot(
        z,
        pdf_biased,
        color=GOLD,
        linewidth=3,
        label=f"Biased coin (p = {p_true:.2f})"
    )

# Critical values
for critical in [-z_critical, z_critical]:

    ax.axvline(
        critical,
        color=GRAY,
        linestyle="--",
        linewidth=1.5
    )

    ax.text(
        critical,
        0.98,
        f"{critical:.2f}",
        transform=ax.get_xaxis_transform(),
        ha="center",
        va="top",
        color=GRAY
    )

# Figure styling
ax.set_xlabel(
    "Standardized test statistic (Z)",
    fontsize=12
)

ax.set_ylabel(
    "Probability density",
    fontsize=12
)

ax.set_title(
    f"p = {p_true:.2f}  |  n = {n}  |  α = {alpha:.0%}",
    fontsize=15,
    fontweight="bold",
    pad=20
)

ax.set_xlim(z_min, z_max)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

ax.grid(axis="y", alpha=0.2)
ax.set_axisbelow(True)

ax.legend(
    loc="upper center",
    bbox_to_anchor=(0.5, -0.15),
    ncol=2,
    frameon=False,
    fontsize=10
)

fig.tight_layout()

st.pyplot(fig)

plt.close(fig)

st.caption(
    "Histograms represent Monte Carlo simulations. "
    "Smooth curves and shaded regions represent "
    "normal approximations. The reported error "
    "rates are empirical Monte Carlo estimates."
)


# ==========================================
# 8. Interpretation of results
# ==========================================

st.subheader("What do these results mean?")

if is_fair:

    st.markdown(
        f"""
        The coin is genuinely fair.

        Approximately **{type_one_error:.2%}** of
        experiments incorrectly reject the null
        hypothesis.

        This is our estimated Type I error probability.
        """
    )

else:

    st.markdown(
        f"""
        The coin has a true probability of heads
        of **{p_true:.2f}**, compared with **0.50**
        under the null hypothesis.

        With **{n} coin tosses** per experiment:

        - **{statistical_power:.2%}** of experiments
          correctly detect the bias.

        - **{beta:.2%}** of experiments fail to
          detect the existing bias.

        Smaller biases generally require larger
        sample sizes to achieve the same statistical
        power.
        """
    )


# ==========================================
# 9. Statistical power versus sample size
# ==========================================

st.divider()

st.header("How many coin tosses do we need?")

if is_fair:

    st.info(
        "Select a probability different from 0.50 "
        "to investigate the power of detecting a bias."
    )

else:

    st.markdown(
        "Explore how the probability of detecting "
        "a genuine bias changes with sample size."
    )

    calculate_power = st.checkbox(
        "Calculate statistical power curve"
    )

    if calculate_power:

        sample_sizes = np.arange(20, 1001, 20)

        power_values = []

        progress_bar = st.progress(0)

        with st.spinner("Calculating statistical power..."):

            for i, sample_n in enumerate(sample_sizes):

                _, decisions = run_simulation(
                    p_true,
                    sample_n,
                    n_experiments,
                    p0,
                    alpha
                )

                power_values.append(
                    np.mean(decisions)
                )

                progress_bar.progress(
                    (i + 1) / len(sample_sizes)
                )

        progress_bar.empty()

        power_values = np.array(power_values)

        valid_sizes = sample_sizes[
            power_values >= target_power
        ]

        # Create power figure
        fig_power, ax_power = plt.subplots(
            figsize=(12, 5)
        )

        ax_power.plot(
            sample_sizes,
            power_values,
            color=NAVY,
            linewidth=2.5,
            marker="o",
            markersize=4,
            label="Estimated statistical power"
        )

        # Target power
        ax_power.axhline(
            target_power,
            color=RED,
            linestyle="--",
            linewidth=1.5,
            label=f"{target_power:.0%} target power"
        )

        # Current sample size
        ax_power.scatter(
            n,
            statistical_power,
            color=GOLD,
            s=100,
            zorder=5,
            label=f"Current sample size: {n}"
        )

        # First successful sample size
        if len(valid_sizes) > 0:

            required_n = valid_sizes[0]

            ax_power.axvline(
                required_n,
                color=TEAL,
                linestyle="--",
                linewidth=1.5,
                label=f"First successful n = {required_n}"
            )

        ax_power.set_xlabel(
            "Number of coin tosses",
            fontsize=12
        )

        ax_power.set_ylabel(
            "Statistical power",
            fontsize=12
        )

        ax_power.set_title(
            f"Detecting a biased coin with p = {p_true:.2f}",
            fontsize=15,
            fontweight="bold"
        )

        ax_power.set_ylim(0, 1.05)

        ax_power.spines["top"].set_visible(False)
        ax_power.spines["right"].set_visible(False)

        ax_power.grid(alpha=0.2)

        ax_power.legend(frameon=False)

        fig_power.tight_layout()

        st.pyplot(fig_power)

        plt.close(fig_power)

        if len(valid_sizes) > 0:

            st.success(
                f"The first tested sample size reaching "
                f"{target_power:.0%} estimated statistical "
                f"power is {required_n} coin tosses."
            )

        else:

            st.warning(
                f"The target power of {target_power:.0%} "
                "was not reached within 1,000 tosses. "
                "This bias may require a much larger "
                "sample size."
            )

        st.caption(
            "Sample sizes are tested in increments of 20. "
            "The first successful sample size is an estimate, "
            "not an exact mathematical minimum."
        )


# ==========================================
# 10. Real-world applications
# ==========================================

st.divider()

st.header("Beyond Coin Tossing")

col_medical, col_ab = st.columns(2)

with col_medical:

    st.subheader("Medical Research")

    st.markdown(
        """
        Imagine comparing a new medication
        with a control treatment.

        - **Type I error:** concluding that a treatment
          has an effect when it does not.

        - **Type II error:** failing to detect a
          genuine treatment effect.

        - **Statistical power:** the probability
          of detecting a specified genuine effect.

        Smaller treatment effects generally require
        larger groups of participants.
        """
    )

with col_ab:

    st.subheader("A/B Testing")

    st.markdown(
        """
        Imagine comparing two versions of a website.

        Does the new design genuinely improve
        conversion rates, or is the observed
        improvement simply random fluctuation?

        Statistical hypothesis testing helps
        distinguish genuine effects from noise.

        Statistical power helps determine how many
        observations are needed.
        """
    )

st.caption(
    "These applications illustrate the same statistical "
    "principles. Comparing two groups may require a "
    "two-sample test rather than the one-sample "
    "proportion Z-test implemented here."
)


# ==========================================
# 11. Footer
# ==========================================

st.divider()

st.markdown(
    """
    **Coin Fairness Lab**

    Developed by **Maryam Akaberian, PhD**

    Statistical inference · Monte Carlo simulations ·
    Scientific visualization · Python · Streamlit
    """
)
