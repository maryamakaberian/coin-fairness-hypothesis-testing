
import numpy as np
from scipy import stats


def choose_coin():
    """Randomly select one of four coins."""
    coin_probabilities = np.array([1/3, 1/4, 1/2, 1/5])
    return np.random.choice(coin_probabilities)


def toss_coin(p, n):
    """Generate n independent Bernoulli observations."""
    return np.random.binomial(1, p, size=n)


def z_test(observations, p0=0.5, alpha=0.05):
    """
    Perform a two-tailed Z-test for a population proportion.

    Parameters
    ----------
    observations : array-like
        Binary observations (1 = heads, 0 = tails).
    p0 : float
        Hypothesized probability under the null hypothesis.
    alpha : float
        Significance level.

    Returns
    -------
    z_score : float
        Standardized test statistic.
    reject_h0 : bool
        True if the null hypothesis is rejected.
    """

    n = len(observations)
    n_heads = np.count_nonzero(observations)

    # Theoretical properties under H0
    mu0 = n * p0
    var0 = n * p0 * (1 - p0)
    sigma0 = np.sqrt(var0)

    # Test statistic and critical value
    z_score = (n_heads - mu0) / sigma0
    z_critical = stats.norm.ppf(1 - alpha / 2)

    # Statistical decision
    reject_h0 = bool(np.abs(z_score) > z_critical)

    return z_score, reject_h0
