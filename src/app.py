import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

from monte_carlo import monte_carlo_test
from visualization import (
    plot_statistical_errors,
    plot_statistical_power
)

# Page configuration
st.set_page_config(
    page_title="Coin Fairness Lab",
    page_icon="🪙",
    layout="wide"
)

st.title("Coin Fairness Lab")

st.markdown(
    "Explore hypothesis testing, statistical errors "
    "and statistical power through Monte Carlo simulations."
)

# =====================================
# Sidebar: Experiment parameters
# =====================================

st.sidebar.header("Experiment Parameters")

p0 = 0.5

p_true = st.sidebar.slider(
    "True probability of heads",
    min_value=0.10,
    max_value=0.49,
    value=0.40,
    step=0.01
)

n = st.sidebar.slider(
    "Number of coin tosses",
    min_value=20,
    max_value=500,
    value=100,
    step=20
)

alpha = st.sidebar.selectbox(
    "Significance level",
    options=[0.01, 0.05, 0.10],
    index=1
)

n_experiments = st.sidebar.selectbox(
    "Number of experiments",
    options=[1000, 5000, 10000],
    index=2
)

# =====================================
# Monte Carlo simulations
# =====================================

@st.cache_data
def run_simulation(p_true, n, n_experiments, p0, alpha):

    return monte_carlo_test(
        p_true, n, n_experiments, p0, alpha
    )


z_fair, decisions_fair = run_simulation(
    p0, n, n_experiments, p0, alpha
)

z_biased, decisions_biased = run_simulation(
    p_true, n, n_experiments, p0, alpha
)

# =====================================
# Statistical metrics
# =====================================

type_one_error = np.mean(decisions_fair)

statistical_power = np.mean(decisions_biased)

beta = 1 - statistical_power

col1, col2, col3 = st.columns(3)

col1.metric("Type I Error (α)", f"{type_one_error:.2%}")

col2.metric("Type II Error (β)", f"{beta:.2%}")

col3.metric("Statistical Power", f"{statistical_power:.2%}")

st.divider()

# =====================================
# Distribution visualization
# =====================================

st.header("The Anatomy of Statistical Errors")

fig_errors, ax_errors = plot_statistical_errors(
    z_fair,
    z_biased,
    n=n,
    p0=p0,
    p_true=p_true,
    alpha=alpha
)

st.pyplot(fig_errors)
plt.close(fig_errors)

st.caption(
    "Histograms represent Monte Carlo simulations. "
    "Smooth curves represent normal approximations."
)

# =====================================
# Statistical power analysis
# =====================================

st.divider()

st.header("Statistical Power vs. Sample Size")

if st.button("Calculate Power Curve"):

    sample_sizes = np.arange(20, 501, 20)
    power_values = []

    with st.spinner("Running Monte Carlo simulations..."):

        for sample_n in sample_sizes:

            _, decisions = run_simulation(
                p_true,
                sample_n,
                n_experiments,
                p0,
                alpha
            )

            power_values.append(np.mean(decisions))

    power_values = np.array(power_values)

    fig_power, ax_power = plot_statistical_power(
        sample_sizes,
        power_values,
        target_power=0.90
    )

    st.pyplot(fig_power)
    plt.close(fig_power)

    valid_sizes = sample_sizes[power_values >= 0.90]

    if len(valid_sizes) > 0:

        st.success(
            f"First tested sample size reaching 90% power: "
            f"{valid_sizes[0]} tosses."
        )

    else:

        st.warning(
            "90% power was not reached within "
            "the tested sample sizes."
        )