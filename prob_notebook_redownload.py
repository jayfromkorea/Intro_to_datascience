import marimo

__generated_with = "0.25.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt


    return mo, np, plt


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Week 3 lab: Probability and Statistics

    ## Goal

    - The lectures gave you probability as **maths**. This lab gives you probability as something you can **run**.
    - Getting a feel for the central limit theorem is particularly important in this course. We help you get it by interactive, practical example

    ## How this lab works

    - marimo is **reactive**: cells re-run when their inputs change. This means we can use sliders, checkboxes, etc for easy interactivity. Your TAs should give you some help on getting a feel for Marimo during the practical. **All** labs on my (Dhruva's) side of the course run in Marimo.
    - Some cells are marked **TODO**: a variable set to `None`, and a comment telling you what to compute.
    - **Predict first.** Every section has a **predict** part which asks you to guess *before* you run it. A prediction you noticed being wrong teaches more than blindly accepting what happens.
    - Keep your cheatsheet open while you work. It will help.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Warm-up: PMF of dice rolls

    Roll a die. The **experiment** is the roll. An **outcome** $\omega$ is one of six faces. The **random variable** $X$ maps a face to its number. The **PMF** specifies $f_X(k) = \frac{1}{6}$ for every $k$.

    But if you're given a real die. How would you know that it is truly fair, i.e. the PMF is as stated?

    > **Predict**: with only 10 rolls, what will the empirical frequencies look like? Sketch the bar chart on paper/ in your head. Now the same for 10,000.
    """)
    return


@app.cell(hide_code=True)
def _(mo, np):
    n_rolls = mo.ui.slider(
        steps=np.array([10, 30, 100, 300, 1000, 3000, 10000]),
        value=10000, show_value=True,
        label="Number of rolls of the (virtual) die",
    )
    return (n_rolls,)


@app.cell
def _(mo, n_rolls, np, plt):
    rng_warmup = np.random.default_rng(42) 
    rolls = rng_warmup.integers(1, 7, size=n_rolls.value)

    faces, counts = np.unique(rolls, return_counts=True)
    fig1, ax1 = plt.subplots(figsize=(7, 3.5))
    ax1.bar(faces, counts / len(rolls), label="empirical PMF")
    ax1.axhline(1 / 6, color="red", ls="--", lw=2, label="true PMF: 1/6")
    ax1.set_xticks([1, 2, 3, 4, 5, 6])
    ax1.set_xlabel("face")
    ax1.set_ylabel("probability")
    ax1.legend()
    mo.vstack([n_rolls, fig1])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md(r"""
    **Exercise.** Compute your first sample statistics: the empirical mean and variance of `rolls`. (Keep the slider at 10,000 until you finish the exercise. The move it to 10 to see how your estimates look with fewer samples.)

    """))
    return


@app.cell
def _():
    # Sample statistics of the die, from the data in the array `rolls` (one line each):
    #   empirical_mean = ...   → np.mean
    #   empirical_var  = ...   → np.var
    sample_mean = None
    sample_var = None

    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "### What's the point": mo.md(r"""
        - As $n$ grows, empirical frequencies tend to true probabilities and sample statistics tend to population statistics. This is the **law of large numbers**, which is the foundation of statistics.
        - `default_rng(42)` is a **seed**: it freezes the random outcomes before we run anything. This is important if you want to use randomness but you also want reproducibility. 
        """)
    })

    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2.  Digesting linearity

    Two cheatsheet facts (with $X$ a die and $Y = X^2$):

    - **Linearity**: $\mathbb{E}[4X + 6Y] = 4\,\mathbb{E}[X] + 6\,\mathbb{E}[Y] = 4(3.5) + 6(91/6) = 105$
    - **Scaling**: $\mathrm{var}(2X) = 4\,\mathrm{var}(X) = 35/3$

    Random variables are *functions of outcomes*. You already hold 10,000 die outcomes in `rolls`. So you can manufacture $Z = 4X + 6X^2$ and $2X$ from the **same data**, without any new experiments. Random variable, I repeat, are neither random, nor variables.
    """)
    return


@app.cell
def _():
    # Same 10,000 outcomes as before. New random variables on a finished experiment
    #   samplemean_z      = ...   # sample mean of Z = 4X + 6X², one line
    #   sample_var_2x  = ...   # sample variance of 2X, one line
    samplemean_z = None
    sample_var_2x = None

    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({"### What's the point?" : mo.md(r"""
    - You verified the algebra of expectations **on data**, and never needed the distribution of $Z$.
    - Recall the warning from the lecture  : $\mathbb{E}[X^2] = 91/6 \approx 15.17 \neq 3.5^2 = 12.25$. **Squares do not pass through expectations.** Only constants do, which is literally what linearity means.

        """)})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. Continuous random variables: mass vs density

    Recall the cheatsheet example on tomorrow's rain: $X \sim U[0, 100]$ mm. Every value is plausible, and yet $\mathbb{P}(X = x) = 0$ for *every single* $x$.  Meanwhile the PDF $f_X(x) = 1/100$ everywhere. What is the height of a histogram bar if no single value has positive probability?

    > **Predict**: a histogram of 10 rainfall measurements, then 10,000. Where does the flat expected bar height end up, and why is it around $\frac{1}{100}$ and not $1$?
    """)
    return


@app.cell
def _(mo):
    n_rain = mo.ui.slider(
        steps=[10, 30, 100, 300, 1000, 3000, 10000, 30000, 100000],
        value=10000, show_value=True,
        label="Number of (simulated) rainy days",
    )

    return (n_rain,)


@app.cell(hide_code=True)
def _(mo, n_rain, np, plt):

    rng_uniform = np.random.default_rng(7)
    rains = rng_uniform.uniform(0, 100, size=n_rain.value)

    fig2, ax2 = plt.subplots(figsize=(7, 3.5))
    ax2.hist(rains, bins=50, density=True, color="steelblue", label="empirical density")
    ax2.axhline(1 / 100, color="red", ls="--", lw=2, label="true PDF: f(x) = 1/100")
    ax2.axvspan(30, 60, color="orange", alpha=0.15, label="the range [30, 60] (exercise below)")
    ax2.set_xlabel("rainfall (mm)")
    ax2.set_ylabel("density")
    ax2.legend()
    mo.vstack([n_rain, fig2])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md("""
    ### **Exercise.** 
    How would you use the PDF to calculate (on pen and paper, using integrals), that $\mathbb{P}(30 \le X \le 60) = 0.3$?. Verify it by using the law-of-large-numbers to see what fraction of `rains` landed in $[30, 60]$? 

    """))
    return


@app.cell
def _():
    # Assign this variable so it gives the fraction described above
    frac_30_60 = None

    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({ "### What did we learn" :
        mo.md(r"""
    - Your frequency should be about 0.3 which is also the value of the integral you did on paper. The frequencies of **ranges** converge to their probabilities.
    - With `density=True`, the histogram is scaled so its bars have **total area 1**. As such, the flat truth-line sits at $y=1/100$, not $1$. A histogram of a continuous variable is a *sampled PDF*: bars give probabilities for **ranges**, never single values. $\mathbb{P}(X = 180.000\ldots\text{mm}) = 0$, remeber.
 
        """)
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. The Central Limit Theorem

    The cheatsheet's CLT statement: let $X_1, \dots, X_n$ be i.i.d. samples of **any** random variable with mean $\mu$ and variance $\sigma^2$. Then, as $n$ grows,

    $$\bar{X}_n \;\to_d\; \mathcal{N}\left(\mu, \; \sigma^2/n\right)$$

    Read it as a description of **two experiments**:

    - **Outcome experiment**: pick one person → measure their height. (Random: the person.)
    - **n-sample experiment**: pick $n$ people → measure their *average* height. (Random: the group.) $\bar{X}_n$ is a function of the outcome, so **the average is itself a random variable**.

    Below, the slider marked *repetitions* is the outer loop; the slider marked $n$ is the inner one.

    > **Predict**: the outcome of a coin flip is binary: 0 (tails) or 1 (heads). If I average $n = 60$ flips, repeating the experiment thousands of times, is the distribution of the averages **binary**, **Gaussian**, or **something else**? Why?
    """)
    return


@app.cell(hide_code=True)
def _(np):
    # We've made fake pseudo-data from four distributions, each with its TRUE (μ, σ).
    # We know the ground truth because we made it up. In real life you never get this luxury.

    def sample_heights(rng, size):
        """Sussex heights: 50/50 mix of two Gaussians (bio female / bio male)."""
        is_male = rng.random(size) < 0.5
        return np.where(is_male, rng.normal(180, 8.5, size), rng.normal(164, 8.5, size))

    def sample_coin(rng, size):
        """A fair coin: 1 heads, 0 tails."""
        return (rng.random(size) < 0.5).astype(float)

    def sample_rain(rng, size):
        """Tomorrow's rain, uniform on [0, 100] mm."""
        return rng.uniform(0, 100, size)

    def sample_expo(rng, size):
        """Waiting times: exponential, mean 1 — pleasingly skewed."""
        return rng.exponential(1.0, size)


    PARENTS = {
        "Sussex heights": {"sampler": sample_heights, "mu": 172.0, "sigma": np.sqrt(136.25)},
        "Fair coin (Bernoulli 0.5)": {"sampler": sample_coin, "mu": 0.5, "sigma": 0.5},
        "Uniform rain": {"sampler": sample_rain, "mu": 50.0, "sigma": 100 / np.sqrt(12)},
        "Exponential (mean 1)": {"sampler": sample_expo, "mu": 1.0, "sigma": 1.0},
    }
    print("parents loaded:", ", ".join(PARENTS))

    return (PARENTS,)


@app.cell
def _(PARENTS, mo):
    clt_parent_dd = mo.ui.dropdown(
        options=list(PARENTS),
        value="Sussex heights",
        label="Parent distribution X (the individuals)",
    )
    clt_n = mo.ui.slider(start=1, stop=200, value=30, show_value=True, label="Sample size n")
    clt_reps = mo.ui.slider(start=1, stop=2000, step=10, value=200, show_value=True,
                            label="Repetitions of the n-sample experiment")
    clt_show = mo.ui.checkbox(value=True, label="Overlay the CLT's prediction N(μ, σ²/n)")
    return clt_n, clt_parent_dd, clt_reps, clt_show


@app.cell(hide_code=True)
def _(PARENTS, clt_n, clt_parent_dd, clt_reps, clt_show, mo, np, plt):

    clt_choice = clt_parent_dd.value or "Sussex heights"
    clt_par = PARENTS[clt_choice]
    clt_mu, clt_sigma = clt_par["mu"], clt_par["sigma"]

    rng_clt_parent = np.random.default_rng(7)   # the population picture (stable across slider moves)
    rng_clt = np.random.default_rng(0)        # the experiment (stable across slider moves)
    parent_show = clt_par["sampler"](rng_clt_parent, 200000)
    clt_means = clt_par["sampler"](rng_clt, (clt_reps.value, clt_n.value)).mean(axis=1)
    clt_se = clt_sigma / np.sqrt(clt_n.value)

    fig3, (ax3a, ax3b) = plt.subplots(1, 2, figsize=(12, 3.8))
    ax3a.hist(parent_show, bins=80, density=True, color="lightsteelblue")
    ax3a.set_title(f"the individuals: {clt_choice}")
    ax3a.set_ylabel("density")

    ax3b.hist(clt_means, bins=60, density=True, color="navajowhite")
    if clt_show.value:
        xs = np.linspace(clt_mu - 4.5 * clt_se, clt_mu + 4.5 * clt_se, 400)
        ax3b.plot(xs, np.exp(-(xs - clt_mu) ** 2 / (2 * clt_se ** 2)) / (np.sqrt(2 * np.pi) * clt_se),
                  "r--", lw=2, label="CLT: N(μ, σ²/n)")
        ax3b.legend()
    ax3b.axvspan(clt_mu - 2 * clt_se, clt_mu + 2 * clt_se, color="red", alpha=0.12)
    ax3b.set_title(f"the average of {clt_n.value} of them ({clt_reps.value:,} experiments)")

    clt_readout = mo.md(f"""
    mean of the means: **{clt_means.mean():.4g}** (CLT says μ = {clt_mu:.4g}) ·
    spread of the means: **{clt_means.std():.4g}** (CLT says σ/√n = {clt_se:.4g}) ·
    inside μ ± 2σ/√n: **{np.mean(np.abs(clt_means - clt_mu) <= 2 * clt_se):.1%}** (a perfect Gaussian gives 95.4%)
    """)
    mo.vstack([mo.hstack([clt_parent_dd, clt_n, clt_reps, clt_show]), fig3, clt_readout])

    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({ "### Description: " :
        mo.md(r"""
    1. **Any example, n = 1.** The right panel is the population itself. For heights, it looks quite Gaussian but is fatter at the head than an average Gaussian due to the spread of two biological sexes ( a wider spread in the lecture slides makes the distribution fully bimodal there) . At n = 1, "the average" is just an individual.
    2. Now take **n = 30.** You get a Gaussian because of CLT. It's the _average_ of i.i.d samples of a random variable.
    3. Move n and watch how the spread of the sampled means tracks the theory (σ/√n).
    4. **Exponential, n = 1**. This is a highly skewed distribution. But like any distribution it still follows CLT and the averages end up looking Gaussian
    6. Overlay **off**, then **on**, at n = 1. The CLT becomes more true as $n$ increases. It is an _asymptotic statement*, and thus very uninformative/misleading for small $n$.

        """)
    })
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### The $\frac{1}{\sqrt{n}}$ law
    Note that the CLT suggests that uncertainty around the mean (i.e. standard deviation of the sample mean, also known as standard error) shrinks with $\frac{1}{\sqrt{n}}$. So to halve the uncertainty, how much more data do you need?
    """)
    return


@app.cell(hide_code=True)
def _(PARENTS, np, plt):
    rng_shrink = np.random.default_rng(11)
    shrink_ns = [1, 2, 3, 5, 8, 12, 20, 30, 50, 80, 120, 200]
    shrink_sds = []
    for n_s in shrink_ns:
        means_s = PARENTS["Sussex heights"]["sampler"](rng_shrink, (3000, n_s)).mean(axis=1)
        shrink_sds.append(means_s.std())

    ns_dense = np.linspace(1, 200, 400)
    fig4, ax4 = plt.subplots(figsize=(7, 3.8))
    ax4.plot(ns_dense, PARENTS["Sussex heights"]["sigma"] / np.sqrt(ns_dense), "r--", lw=2,
             label="CLT: σ/√n")
    ax4.plot(shrink_ns, shrink_sds, "o", label="simulated SD of X̄ₙ")
    ax4.set_xlabel("n (group size)")
    ax4.set_ylabel("spread of the average")
    ax4.legend()
    fig4

    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 5. The Sussex height claim

    In the lectures we (pretended to) measure $n = 100$ Sussex heights and got $\bar{x} = 172$ cm.

    **Claim A**: *the true Sussex mean $\mu$ lies within $172 \pm 2.4$ cm.*

    The derivation was through CLT: $\bar{X}_{100} \sim \mathcal{N}(\mu, \frac{\sigma^2}{100})$, so $\mu$ is within two standard errors of $\bar{x}$ about 95% of the time. Guesstimate $\sigma \approx 12$ cm from the 68-95-99.7 rule (cheatsheet table) to get a spread of $\pm 2 \times 12/\sqrt{100} = \pm 2.4$ cm.

    Lets go through the reasoning properly with code. Here is the **entire population** of 20000 Sussex heights. Something you'd never get in real life. Note it's not quite Gaussian: the head is fatter than a Gaussian due to the overlapping spread of common male/female heights
    """)
    return


@app.cell
def _(PARENTS, np, plt):
    rng_pop = np.random.default_rng(21)
    population = PARENTS["Sussex heights"]["sampler"](rng_pop, 20_000)

    fig5, ax5 = plt.subplots(figsize=(8, 3.8))
    ax5.hist(population, bins=120, density=True, color="thistle")
    ax5.axvline(172, color="black", ls="--", lw=2, label="true μ = 172 (unknowable for mortals)")
    ax5.set_xlabel("height (cm)")
    ax5.set_ylabel("density")
    ax5.legend()
    fig5

    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Exercise — the σ guesstimate.** The 68-95-99.7 rule says ~68% of the population lies within $\sigma$ of $\mu$. Squint at the histogram and **eyeball σ**.
    """)
    return


@app.cell
def _():
    my_sigma = None

    return (my_sigma,)


@app.cell
def _(PARENTS, mo, my_sigma):
    true_sigma_hs = PARENTS["Sussex heights"]["sigma"]
    if my_sigma is None:
        print("⏳ eyeball a σ in the cell above, then re-run me.")
    else:
        print(f"your eyeball: σ ≈ {my_sigma} cm   |   the truth: σ = {true_sigma_hs:.2f} cm")
        print(f"your 95% window for X̄₁₀₀: 172 ± {2 * my_sigma / 10:.2f} cm"
              f"   |   the non-eyeballed window: 172 ± {2 * true_sigma_hs / 10:.2f} cm")

    mo.accordion({
        "Reveal of the lecture's $\pm$ 2.4cm": mo.md(rf"""
        The true populatin $\sigma$ here is {true_sigma_hs:.2f} cm, so the actual 95% window is $172 \pm {2 * true_sigma_hs / 10:.2f}$ cm. The lecture's ±2.4 came from a $\sigma$-guesstimate of 12.
        """)
    })

    return


@app.cell
def _(PARENTS, np, plt):
    # The full claim-A experiment, 5000 times: measure 100 people, record the average.
    rng_claim = np.random.default_rng(5)
    claim_means = PARENTS["Sussex heights"]["sampler"](rng_claim, (5000, 100)).mean(axis=1)
    claim_window = 2 * PARENTS["Sussex heights"]["sigma"] / np.sqrt(100)
    claim_inside = np.mean(np.abs(claim_means - 172) <= claim_window)

    fig6, ax6 = plt.subplots(figsize=(8, 3.8))
    ax6.hist(claim_means, bins=60, density=True, color="thistle")
    ax6.axvspan(172 - claim_window, 172 + claim_window, color="red", alpha=0.15, label="Claim A's window")
    ax6.axvline(172, color="black", ls="--", lw=2, label="true μ = 172")
    ax6.set_xlabel("X̄ when you measure 100 people (cm)")
    ax6.set_ylabel("density")
    ax6.legend()

    print(f"spread of X̄₁₀₀: {claim_means.std():.3f} cm (CLT says σ/√n = "
          f"{PARENTS['Sussex heights']['sigma'] / 10:.3f} cm)")
    print(f"sample means inside the window: {claim_inside:.1%}")
    fig6

    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Thoughts on Claim A.**  About 95% of 100-person averages land in the window. We got claim A without knowing the actual true distribution of heights (which are not Gaussian).
    But Claim A hides one more assumption in "i.i.d.": that your 100 people were drawn from the population you're making claims *about*. Suppose you took the measurements **outside the basketball court** and thus picked disproportionately tall people.

    > **Predict**: does the Gaussian survive? Does the window survive? Are those the same question?
    """)
    return


@app.cell
def _(mo, np):
    court_toggle = mo.ui.checkbox(value=False,
        label="Oops: the sample came from outside the basketball court")
    rng_court = np.random.default_rng(9)
    return court_toggle, rng_court


@app.cell
def _(PARENTS, court_toggle, mo, np, plt, rng_court):


    if court_toggle.value:
        big_pool = PARENTS["Sussex heights"]["sampler"](rng_court, 400_000)
        pool = big_pool[big_pool > 185]
        court_draws = rng_court.choice(pool, size=(2000, 100))
    else:
        court_draws = PARENTS["Sussex heights"]["sampler"](rng_court, (2000, 100))
    court_means = court_draws.mean(axis=1)
    court_window = 2 * PARENTS["Sussex heights"]["sigma"] / np.sqrt(100)

    fig7, ax7 = plt.subplots(figsize=(8, 3.8))
    ax7.hist(court_means, bins=60, density=True, color="sandybrown")
    ax7.axvspan(172 - court_window, 172 + court_window, color="red", alpha=0.15,
                label="Claim A's window (about Sussex)")
    ax7.axvline(172, color="black", ls="--", lw=2, label="true Sussex μ = 172")
    ax7.set_xlabel("X̄₁₀₀ (cm)")
    ax7.set_ylabel("density")
    ax7.legend()

    print(f"mean of the sample means: {court_means.mean():.1f} cm")
    print(f"fraction inside Claim A's window: {np.mean(np.abs(court_means - 172) <= court_window):.1%}")
    mo.vstack([court_toggle, fig7])

    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    No  amount of data or maths can rescue a bad assumption. The most common and necessary assumption in Statistics is that the samples you collect are representative of the population you are reasoning about. It's rarely completely true. And ascertaining whether it is true is fundamentally subjective. Statistics therefore relies on subjectivity.

    >To what extent could data collected at Sussex inform our beliefs on the average height in the UK?

    Make a markdown cell and write your thoughts in it.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
 
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Extension: Bessel's correction. The case of the missing 1

    **Note the discrepancy between the formulae for** the variance of a random variable,

    $$\mathrm{var}(X) = \mathbb{E}\left[(X - \mathbb{E}[X])^2\right]$$

    and the sample variance of data,

    $$s^2_n = \frac{1}{n-1}\sum_{i=1}^n (X_i - \bar{X}_n)^2$$

    The second is a pragmatic tool to estimate the first from finite data: you replace the true expectation (average over the whole population) with an average over your data, and replace the true mean with the sample mean. But that yields $\frac{1}{n}\sum_i (X_i - \bar{X}_n)^2$. Which divides by $n$.

    However, the sample variance formaula divides by $n - 1$!

    The lectures/cheatsheet never said why. Your goal is to figure out why for yourself!
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## The question

    **Part (a)** Prove that the expected value of the sample mean is the true mean of a random variable using linearity of expectation. I.e.

    $$\mathbb{E}[\bar{X}_n] = \mu$$

    The sample mean is *unbiased*: it's expected value is the same as the quantity it's trying to approximate.

    **Part (b).** Prove

    $$\mathrm{var}(\bar{X}_n) = \frac{\sigma^2}{n}$$

    **Part (c)** Prove

    $$\mathbb{E}\left[\sum_{i=1}^n \left(X_i - \bar{X}_n\right)^2\right] = (n-1)\,\sigma^2$$

    and conclude that:

    1. $s^2_n$ - with its $n - 1$ denominator- is unbiased, in that its expected value is exactly the population variance
    2. the naive $\frac{1}{n}$ version returns exactly $\frac{n-1}{n}\sigma^2$ on average. Evaluate this at $n = 2$.

    Hints below. The identity in Hint 1 is basically the entire trick of the exercise. It involves some slick algebraic manipulation you might not independently figure out. But it helps learning to fail first  a few times before you look at the hint.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({
        "Hint 1 — the identity ": mo.md(r"""
        Prove the algebraic identity

         $\sum_i (X_i - \bar{X}_n)^2 \;=\; \sum_i (X_i - \mu)^2 \;-\; n(\bar{X}_n - \mu)^2$

        by expanding **both** sides and watching the cross-terms cancel. This step is just algebra,
        no probability. Notice what it does: it converts *distances from your own sample centre*
        into *distances from the truth*, which is the only thing you know how to take expectations of.
        """),
        "Hint 2 — take expectations": mo.md(r"""
        Take $\mathbb{E}$ of both sides of the identity.

        - First term: $\mathbb{E}\left[\sum_i (X_i - \mu)^2\right] = \sum_i \mathbb{E}[(X_i - \mu)^2] = n\sigma^2$.
        - Second term: $\mathbb{E}\left[n(\bar{X}_n - \mu)^2\right] = n\,\mathrm{var}(\bar{X}_n)$ , which you computed in part (b).
        """),
        "Hint 3 — why *must* the naive version be biased?": mo.md(r"""
        $\bar{X}_n$ is the sample's centre of mass. It is *more* faithful to your data than the true $\mu$
        as it is *chosen* to make the squared distances from your data small. So squared distances measured
        from your own centre are systematically too small. 
        """),
    })
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
