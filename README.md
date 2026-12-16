# Coin Fairness: Hypothesis Testing and Statistical Power

An interactive statistical investigation of coin fairness using hypothesis testing, Monte Carlo simulations, Python, and Streamlit.

## 1. Project Overview

Imagine that we are given a coin without knowing whether it is fair or biased. We can toss the coin several times and estimate the probability of observing heads. However, even a perfectly fair coin does not necessarily produce exactly 50% heads in a finite number of tosses.

How can we distinguish a genuine bias from random statistical fluctuations?

This project investigates this question through statistical hypothesis testing and Monte Carlo simulations, with a particular focus on the relationship between sample size, statistical errors, effect size, and statistical power.

An interactive Streamlit dashboard allows users to explore these relationships by changing the underlying experimental parameters.

## 2. Research Questions

The main questions addressed in this project are:

- How can we statistically determine whether a coin is biased?
- What is the probability of incorrectly rejecting a true null hypothesis?
- What is the probability of failing to detect an existing bias?
- How does increasing the sample size affect statistical power?
- How does the magnitude of the bias influence our ability to detect it?
- How many coin tosses are required to achieve a target statistical power of 90%?

## 3. Statistical Framework

### 3.1. Mathematical Model

Each coin toss is modeled as a Bernoulli random variable:

$$
X_i \sim \mathrm{Bernoulli}(p)
$$

where:

- $X_i=1$ represents heads.
- $X_i=0$ represents tails.
- $p$ is the true probability of observing heads.

For $n$ independent coin tosses, the total number of heads follows a binomial distribution:

$$
S_n=\sum_{i=1}^{n}X_i
$$

$$
S_n\sim\mathrm{Binomial}(n,p)
$$

The expected value and variance are:

$$
\mathbb{E}[S_n]=np
$$

$$
\mathrm{Var}(S_n)=np(1-p)
$$

### 3.2. Null and Alternative Hypotheses

We formulate a two-sided hypothesis test:

$$
H_0:p=0.5
$$

$$
H_1:p\neq0.5
$$

The null hypothesis assumes that the coin is fair, while the alternative hypothesis assumes that the coin is biased.

### 3.3. Z-Test

Using the normal approximation to the binomial distribution, the standardized test statistic is defined as:

$$
Z=\frac{S_n-np_0}{\sqrt{np_0(1-p_0)}}
$$

where $p_0=0.5$ is the probability of observing heads under the null hypothesis.

Under the null hypothesis, the standardized statistic approximately follows a standard normal distribution:

$$
Z\approx\mathcal{N}(0,1)
$$

For a two-sided test with a nominal significance level of $\alpha=0.05$, the critical values are approximately:

$$
Z_{\mathrm{critical}}=\pm1.96
$$

The decision rule is:

- Reject the null hypothesis if $|Z|>Z_{\mathrm{critical}}$.
- Otherwise, fail to reject the null hypothesis.

Failing to reject the null hypothesis does not prove that the coin is fair. It only indicates that the available observations do not provide sufficient evidence against fairness.

## 4. Statistical Errors and Statistical Power

Hypothesis testing involves two possible types of statistical errors.

### Type I Error — False Positive

A Type I error occurs when the coin is genuinely fair, but the statistical test incorrectly rejects the null hypothesis.

$$
\alpha=P(\mathrm{Reject}\ H_0\mid H_0\ \mathrm{true})
$$

### Type II Error — False Negative

A Type II error occurs when the coin is genuinely biased, but the statistical test fails to detect the bias.

$$
\beta=P(\mathrm{Fail\ to\ reject}\ H_0\mid p=p_{\mathrm{true}})
$$

### Statistical Power

Statistical power measures the probability of correctly detecting an existing bias.

$$
\mathrm{Power}=1-\beta
$$

$$
1-\beta=P(\mathrm{Reject}\ H_0\mid p=p_{\mathrm{true}})
$$

The possible outcomes of hypothesis testing can be summarized as follows:

| Actual condition | Fail to reject H₀ | Reject H₀ |
|---|---|---|
| Fair coin | Correct non-rejection (1 − α) | Type I error (α) |
| Biased coin | Type II error (β) | Statistical power (1 − β) |

Here, α denotes the actual Type I error probability. The nominal significance level used to construct the approximate Z-test may differ slightly from this probability.

## 5. Monte Carlo Simulation

Monte Carlo simulations are used to estimate statistical error probabilities and statistical power numerically.

For each experiment:

1. Generate $n$ independent coin tosses.
2. Count the number of heads.
3. Calculate the standardized Z-score.
4. Apply the hypothesis-testing decision rule.
5. Store the Z-score and the Boolean decision.
6. Repeat the procedure for a large number of independent experiments.

The default simulation parameters are:

| Parameter | Value |
|---|---:|
| Null hypothesis probability | 0.50 |
| Biased coin probability | 0.40 |
| Coin tosses per experiment | 100 |
| Number of experiments | 10,000 |
| Nominal significance level | 0.05 |
| Target statistical power | 0.90 |

The Type I error is estimated using experiments generated with a fair coin, while the Type II error and statistical power are estimated using experiments generated with a biased coin.

Since the hypothesis test returns Boolean decisions, the mean of these decisions gives the empirical rejection probability.

## 6. The Anatomy of Statistical Errors

![Distributions of fair and biased coins](statistical_errors.png)

The figure compares the distributions of standardized test statistics for a fair coin and a biased coin.

- Blue curve: fair-coin distribution.
- Gold curve: biased-coin distribution.
- Red shaded regions: Type I error.
- Gold shaded region: Type II error.
- Green shaded regions: statistical power.
- Dashed vertical lines: critical values defining the rejection regions.

The histograms are obtained from Monte Carlo simulations, while the smooth curves represent normal approximations.

For a biased coin, the mean and standard deviation of the standardized test statistic are:

$$
\mu_Z=\frac{\sqrt{n}(p-p_0)}{\sqrt{p_0(1-p_0)}}
$$

$$
\sigma_Z=\sqrt{\frac{p(1-p)}{p_0(1-p_0)}}
$$

For $p=0.4$, $p_0=0.5$, and $n=100$:

$$
\mu_Z=-2
$$

$$
\sigma_Z=\sqrt{0.96}
$$

The overlap between the fair and biased distributions illustrates why detecting a genuine bias is not always possible with a limited number of observations.

## 7. Statistical Power and Sample Size

![Statistical power versus sample size](statistical_power.png)

To investigate the influence of sample size, the Monte Carlo simulation is repeated for different numbers of coin tosses, ranging from 20 to 500 in increments of 20.

For each sample size, statistical power is estimated as the fraction of experiments in which the null hypothesis is correctly rejected for the biased coin.

Representative simulation results are:

| Number of coin tosses | Approximate statistical power |
|---:|---:|
| 20 | 12% |
| 100 | 54% |
| 200 | 83% |
| 260 | 91% |
| 300 | 94% |
| 500 | 99% |

These results demonstrate that increasing the sample size generally improves our ability to distinguish a genuine bias from random fluctuations.

For a coin with a true probability of heads of 0.40, approximately 260 tosses were required to reach the target statistical power of 90% in the demonstrated simulation.

This is the first successful tested sample size, rather than an exact minimum.

## 8. Effect Size and Detectability

The magnitude of the coin bias can be expressed as:

$$
\Delta p=|p-p_0|
$$

Consider three biased coins:

| True probability | Effect size | Expected detectability |
|---:|---:|---|
| 0.20 | 0.30 | High |
| 0.30 | 0.20 | Intermediate |
| 0.40 | 0.10 | Lower |

For a fixed sample size and significance level, a larger effect size generally results in higher statistical power.

A coin with a probability of heads close to 0.50 is more difficult to distinguish from a fair coin. Detecting a smaller bias therefore requires a larger number of observations.

This relationship is also reflected in the mean of the standardized test statistic:

$$
|\mu_Z|=\frac{\sqrt{n}\Delta p}{\sqrt{p_0(1-p_0)}}
$$

Both increasing the sample size and increasing the effect size lead to greater separation between the distributions.

## 9. Interactive Streamlit Dashboard

The project includes an interactive dashboard that allows users to investigate statistical hypothesis testing without modifying the Python source code.

### Adjustable Parameters

- True probability of observing heads
- Number of coin tosses per experiment
- Significance level
- Number of Monte Carlo experiments

### Dashboard Features

- Interactive estimation of Type I error
- Interactive estimation of Type II error
- Statistical power calculation
- Comparison of fair and biased distributions
- Visualization of rejection and non-rejection regions
- Statistical power versus sample size
- Identification of the first tested sample size achieving 90% power

The dashboard reuses the statistical and visualization functions developed for the main Python application.

Simulation results are cached to avoid unnecessary repeated calculations. The power curve is calculated on demand to reduce computational overhead.

## 10. Project Structure

The project follows a modular structure that separates statistical calculations, simulations, visualization, and application execution.

    coin-fairness-hypothesis-testing/
    |
    |-- src/
    |   |-- z_test.py
    |   |-- monte_carlo.py
    |   |-- visualization.py
    |   |-- main.py
    |   |-- app.py
    |
    |-- coin_fairness.ipynb
    |-- statistical_errors.png
    |-- statistical_errors.svg
    |-- statistical_power.png
    |-- requirements.txt
    |-- README.md
    |-- LICENSE
    |-- .gitignore

| File | Description |
|---|---|
| `z_test.py` | Coin-toss simulation and hypothesis-testing functions |
| `monte_carlo.py` | Repeated independent statistical experiments |
| `visualization.py` | Reusable statistical visualization functions |
| `main.py` | Execution of the complete statistical analysis |
| `app.py` | Interactive Streamlit dashboard |
| `coin_fairness.ipynb` | Exploratory analysis and step-by-step statistical investigation |
| `requirements.txt` | Required Python packages and their versions |

## 11. Technologies and Libraries

| Technology | Application |
|---|---|
| Python | Scientific programming and application development |
| NumPy | Random sampling, numerical operations, and statistical calculations |
| SciPy | Probability distributions and critical values |
| Matplotlib | Scientific data visualization |
| Streamlit | Interactive dashboard development |
| Jupyter Notebook | Exploratory analysis |
| Git and GitHub | Version control and project documentation |

## 12. Installation and Usage

### Prerequisites

- Python 3
- Git
- pip

### Clone the Repository

Clone this repository using its GitHub URL and navigate to the project directory.

    cd coin-fairness-hypothesis-testing

### Create a Virtual Environment

    python -m venv .venv

Activate the environment on Linux, macOS, or WSL:

    source .venv/bin/activate

On Windows PowerShell:

    .venv\Scripts\Activate.ps1

### Install Dependencies

    python -m pip install -r requirements.txt

### Run the Statistical Analysis

    python src/main.py

This executes the Monte Carlo simulations, calculates the statistical error probabilities, and generates the statistical visualizations.

### Launch the Interactive Dashboard

    python -m streamlit run src/app.py

The dashboard can normally be accessed at:

http://localhost:8501

## 13. Representative Results

One execution of the simulation with 10,000 experiments and 100 coin tosses per experiment produced the following results:

| Statistical quantity | Estimated value |
|---|---:|
| Type I error | 5.21% |
| Type II error | 46.10% |
| Statistical power | 53.90% |
| First tested sample size achieving 90% power | 260 |

The results illustrate that a biased coin with a probability of heads of 0.40 cannot always be reliably identified using only 100 observations.

Increasing the sample size substantially improves the probability of detecting the bias.

## 14. Assumptions and Limitations

- Coin tosses are assumed to be independent and identically distributed.
- The true probability of heads remains constant within each experiment.
- The hypothesis test uses a normal approximation to the binomial distribution.
- Because the number of heads is discrete, the actual Type I error may differ from the nominal significance level.
- Monte Carlo estimates contain sampling uncertainty and may vary between executions.
- Statistical power generally increases with sample size, although small fluctuations can occur due to the discrete distribution and simulation uncertainty.
- The sample-size search uses increments of 20 and is limited to 500 tosses. Consequently, smaller biases may not reach the target power within the investigated range.
- The current distribution visualization uses a fixed plotting range, which may truncate distributions for strongly biased coins and large sample sizes.

## 15. Key Findings

This project demonstrates several fundamental principles of statistical inference:

- Statistical significance and statistical power describe different properties of a hypothesis test.
- Failing to reject the null hypothesis does not establish that it is true.
- Increasing the sample size generally reduces the probability of missing a genuine effect.
- Smaller effects require more observations to be detected reliably.
- Monte Carlo simulations provide an intuitive numerical approach to understanding statistical errors.
- Interactive visualizations help explain the relationship between probability distributions and statistical decisions.

Although coin tossing is a simple example, these principles are relevant to many real-world applications, including scientific research, clinical studies, experimental design, A/B testing, and data analysis.

## 16. Possible Future Extensions

- Exact binomial hypothesis testing
- Comparison between exact and approximate statistical tests
- P-value analysis
- Confidence intervals for estimated statistical power
- Analytical sample-size estimation
- Comparison of one-sided and two-sided hypothesis tests

## 17. Author

**Maryam Akaberian**

PhD in Physics — Statistical Mechanics  
University of Göttingen, Germany

My background is in statistical physics, mathematical modeling, and the analysis of complex systems. Through this project, I explore how statistical concepts can be translated into practical computational tools using Python, Monte Carlo methods, and interactive data visualization.

## 18. License

See the LICENSE file included in this repository.