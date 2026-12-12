import marimo

__generated_with = "0.17.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    plt.style.use("seaborn-v0_8")
    mo.outline()
    np.random.seed(42)
    return mo, np, pd, plt


@app.cell
def _(mo):
    mo.md(
        r"""
    # Overfitting and regularisation lab 
    Dhruva V. Raman
    """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md("""
    ### Functional coding style

    - Learning to write your code as lots of small functions makes you a _much_ better coder. And more employable. Your code becomes lots of modular building blocks, which you can swap in and out to do different workflows with very few lines of code.

    - You never learn this by using AI, which generally has a mediocre coding style returning long scripts when you ask it to generate code from scratch
    - In this notebook I'd encourage you to inspect the existing code, and the code in the answers, for inspiration on how to organise your code as lots of small functions that can be chained to make custom workflows easily

    ### Purpose of notebook

    - A lot of the difficulty in this notebook is unpacking somebody else's (my ) python. This is a useful skill. En route you will practice and improve understanding of regularisation.
    """),kind='success')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""

    This notebooks starts similarly to the linear regression notebook.

    We build a *ground-truth* model that generates data. This models the _actual_ process that generates uncertain observations (e.g. the weather).

    Inspect the code below:
    """
    )
    return


@app.cell
def _(np):
    def ground_truth_function(x):
        return 0.03*x**2 - 2*x + 4*x + 5

    def noise_model(x):
        return 15*np.random.randn(len(x))

    def fig_xlims():
        return (-4,1)
    return fig_xlims, ground_truth_function, noise_model


@app.cell
def _(fig_xlims, ground_truth_function, noise_model, np, pd):
    def simple_nonlinear_data(n): #n is the number of data points
        X = np.linspace(*fig_xlims(), n) # evenly spaced numbers between -5 and 8
        y = ground_truth_function(X) + noise_model(X) 
        df = pd.DataFrame({'x' : X, 'y': y})
        return df
    return (simple_nonlinear_data,)


@app.cell
def _(simple_nonlinear_data):
    def generate_dataset(n):
        return simple_nonlinear_data(n)

    training_data = generate_dataset(50)
    test_data = generate_dataset(20)
    return test_data, training_data


@app.cell
def _(ground_truth_function, np, plt):
    def generate_empty_plot():
        fig, ax = plt.subplots()
        ax.set_xlabel('x (independent variable)')
        ax.set_ylabel('y (target variable)')
        return fig, ax

    def annotate_with_ground_truth(fig, ax, xlims):
        xs = np.linspace(xlims[0],xlims[1])
        ys = [ground_truth_function(x) for x in xs]
        ax.plot(xs, ys, label = "ground truth", color="red")
        ax.legend()
        return fig, ax

    def annotate_with_extra_data(fig,ax,df, label):
        ax.scatter(df['x'], df['y'], label=label)
        ax.legend()
        return fig, ax
    return (
        annotate_with_extra_data,
        annotate_with_ground_truth,
        generate_empty_plot,
    )


@app.cell
def _(training_data):
    training_data.head()
    return


@app.cell
def _(
    annotate_with_extra_data,
    annotate_with_ground_truth,
    fig_xlims,
    generate_empty_plot,
    training_data,
):
    training_fig, ax = generate_empty_plot()
    training_fig, ax = annotate_with_ground_truth(training_fig, ax, fig_xlims())
    training_fig, ax = annotate_with_extra_data(training_fig, ax, training_data, "training data")

    training_fig
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md(
        r"""
    ### Question: 

    Write a function that returns the ground truth probability of an observation $y | (x=5)$ being between 12 and 19

    _This is not the probability that a statistician builds! A statistician only has access to their imperfect model, not the ground truth!_
    """
    ), kind='warn')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({"### Answer" : mo.md(r"""
    `ground_truth_function(5) = 68.75` 

    The noise model means that the probability density of observations is distributed as $$(y | x=5)  \sim \mathcal{N}(\mu = 68.75, \sigma = 15)$$

    The following code gives $18.5%$:

    ```python
    from scipy.stats import norm

    def prob_ground_truth_between(x,lower,upper):
        mean = ground_truth_function(x)
        sigma = 15 # standard deviation of noise model
        p1 = norm.cdf(lower, mean, sigma) #norm.cdf is cumulative density function of normal distribution
        p2 = norm.cdf(upper, mean, sigma)
        return p2 - p1

    prob_ground_truth_between(5,12,19)
    ```

    """)})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md("""
    ### Fitting a model to the data 

    (pretending we don't know the ground truth function, as in real life)

    - A linear regression would the easiest way to fit a model to the data. A polynomial regression is a type of linear regression...you just augment the features to include $x^2, x^3, \dots$ as well as $x$ itself. But that's old news from week 7!

    - Instead, we do elastic regression, where the objective is to minimise the sum of squared residuals _and_ the l1/l2 norms of the weights. This is the objective function taken from the 'ElasticNet' documentation [here](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.ElasticNet.html)

    ```python
    1 / (2 * n_samples) * ||y - Xw||^2_2
    + alpha * l1_ratio * ||w||_1
    + 0.5 * alpha * (1 - l1_ratio) * ||w||^2_2
    ```

    I've provided sliders below that change the regularisation strength of the elastic regression (i.e. `alpha` and `l1_ratio` above). Check where they interact with the regression code.



    """),kind='info')
    return


@app.cell
def _(mo):
    total_regularisation_strength = mo.ui.slider(0.1,30, 0.1, show_value=True, label = "total regularisation strength")
    l1_ratio = mo.ui.slider(0,1, 0.1, show_value=True, label = "Ratio of l1 to l2 regularisation")
    (total_regularisation_strength, l1_ratio)

    return l1_ratio, total_regularisation_strength


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md(r"""
    ### Questions

    Interpret the pseudocode equation for the objective function from the ElasticNet documentation above. It uses pseudo-$\LaTeX$ notation. Lots of documentation is similar.

    In particular:

    1. What is the length of the weight vector? 
    2. Would the division by `2 * n samples` change the final weights?
    3. Increasing which parameter/s would encourage $w$  to have lots of zero entries? 
    4. What would a zero entry in the w vector mean for the polynomial prediction?

    Bonus if you rewrite it to look like proper maths using dollar signs and LaTeX notation


    """) ,kind='warn')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({"### Answer" : mo.md(r"""
    1. Same the order of the polynomial you choose in the `add_polynomial_features` function. Since the polynomial prediction will be:

    $$p(x) = w_0 + w_1x + w_2x^2 + \dots w_nx^n$$

    2. No. This multiplies the objective function by a constant that is _independent_ of how well the regression is fitting the data. So a minimiser of the objective when multiplied by this constant factor will be the same as the minimiser of the objective when not multiplied with it.

    3. Increasing the $\mathcal{L}_1$ regularisation is responsible for making the regression vector sparse (i.e. encouraging zero entries). So you'd want to increase `alpha` and `l1_ratio`.

    4. It means the corresponding coefficient of the polynomial is zero. So if the $w_1$ entry was zero, the predicting polynomial would be:

    $$p(x) = w_0 + 0x + w_2x^2 + \dots w_nx^n$$

    Maths: 

    - Let  $\lambda_1$ = `alpha * l1_ratio`
    - Let  $\lambda_2$ = `alpha * (1-l1_ratio)`

    The loss function $L(\underline{w})$ is 

    $$ 
    L(\underline{w}) = \| \hat{\underline{y}} - X \underline{w} \|_2^2 + \lambda_1 \| \underline{w} \|_1 + \lambda_2 \| \underline{w} \|_2^2
    $$ 


    """)})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md("""
    ### Questions

    Carefully inspect all the code below. Play with it so you're happy how it works. Then:

    1. The `ElasticNet` model type needs a whole row of dataframe to make a prediction from. But essentially it's just a fancy wrapper around a standard polynomial function.
    I extracted the polynomial from the `model` returned by `ElasticNet`, using the `make_polynomial_from_model` function below. But it's missing something: `results += x-x` is wrong. Change this to what it should be!

    *Notice that `make_polynomial_from_model` is a _function_ that itself returns a function: the polynomial. This is possible in Python and often results in clean code!*

    2. The variable `pp` is a plot, which you can inspect by typing `pp` in a fresh marimo cell anywhere. I'd like you to augment it by making it show the test data and the ground truth model. This should take _only two lines_ of code, using functions defined previously in the notebook.


    """),kind='warn')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({"### Answers" : mo.md(r"""


    You're trying to make a polynomial, where the weights are the coefficients multiplying each power of x. So:

    ```python
    def make_polynomial_from_model(model):
        weights = model.coef_
        intercept = model.intercept_

        def polynomial(x):
            x = np.array(x)
            result = intercept
            for i, w in enumerate(weights):
                result += w * x**(i+1)  
            return result
        return polynomial
    ```


    ```python
    pp, axp = annotate_with_extra_data(pp,axp, test_data, "test_data")
    pp, axp = annotate_with_ground_truth(pp,axp, (-4,4))
    ```
    """)})
    return


@app.function
def add_polynomial_features(df, n):
    if 'x' not in df.columns or 'y' not in df.columns:
        raise ValueError("DataFrame must contain 'x' and 'y'")
    poly_df = df.copy(deep=True)

    # Add x^1 explicitly so ordering is clean
    poly_df['x^1'] = poly_df['x']

    # Add x^2 ... x^n
    for power in range(2, n + 1):
        poly_df[f'x^{power}'] = poly_df['x'] ** power # ** is power of in Python. not ^
        # notice the string interpolation above: f'x^{power}' makes a string where {power} is evaluated as a number

    # Reorder columns: x^0, x^1, x^2, ..., x^n, y
    feature_cols = [f'x^{p}' for p in range(1, n + 1)]
    poly_df = poly_df[feature_cols + ['y']]
    return poly_df


@app.cell
def _(l1_ratio, pd, total_regularisation_strength):
    from sklearn.linear_model import ElasticNet

    def elastic_regression(df):
        X = df.drop(columns=['y'])
        num_features = X.shape[1] # = number of columns of X
        y = df['y']
        model = ElasticNet(alpha=total_regularisation_strength.value, l1_ratio=l1_ratio.value)
        model.fit(X, y)

        y_pred = model.predict(X)

        print("Intercept (bias):", model.intercept_)
        print("Coefficients:", model.coef_)

        coefs = pd.DataFrame({
            'feature': X.columns,
            'weight': model.coef_
        })
        return model
    return (elastic_regression,)


@app.cell
def _(np):
    def make_polynomial_from_model(model):
        weights = model.coef_
        intercept = model.intercept_

        def polynomial(x):
            x = np.array(x)
            result = intercept
            for i, w in enumerate(weights):
                result += x- x# this is wrong, you have to change it!!!
            return result
        return polynomial
    return (make_polynomial_from_model,)


@app.cell
def _(
    annotate_with_extra_data,
    elastic_regression,
    generate_empty_plot,
    make_polynomial_from_model,
    np,
    training_data,
):
    def polynomial_regression(scalar_data, n):
        polynomial_data = add_polynomial_features(scalar_data, n)
        return elastic_regression(polynomial_data)

    def annotate_plot_with_polynomial_predictions(fig,ax, polynom, xgrid):
        # xgrid is the grid of x values to plot the polynomial over. eg xgrid = np.linspace(-4,4,100)
        ax.plot(xgrid, polynom(xgrid),label="inferred model")
        ax.set_xlim(xgrid[0], xgrid[-1])
        ax.legend()
        return fig, ax

    polymodel = polynomial_regression(training_data, 5)
    my_polynomial = make_polynomial_from_model(polymodel)

    pp, axp = generate_empty_plot()
    pp, axp = annotate_plot_with_polynomial_predictions(pp,axp,my_polynomial, np.linspace(-5,4,100))
    pp, axp = annotate_with_extra_data(pp,axp, training_data, "training_data")
    pp
    return polymodel, pp


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md(r"""
    ### Questions

    1. Use the function below to evaluate mse on the test and training data, respectively. This should only take two lines of code


    2. Fill in the `regularised_mse_on_dataframe` function. 

    - *Hint 1: the value of a slider variable `x` can be taken by calling `x.value`*
    - *Hint 2: `np.linalg.norm(x,1)` and `np.linalg.norm(x,2)` get the L1 and L2 norms of a vector `x`*

    3. Can the regularised training error ever be lower than the unregularised training error?
    4. Can the regularised test error ever be lower than the unregularised training error?

    5. What happens if you move the sliders to have high L1 regularisation? Why?

    6. In principle, what would it take to recover the ground truth model?



    """), kind='warn')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({"### Answers" : mo.md("""

    1.
    ```python
    mse = mse_on_dataframe(polymodel, test_data)
    mse = mse_on_dataframe(polymodel, training_data)
    ```

    2. 

    Same as the normal MSE, but have to add terms  for the l1 and l2 norms of the weights: 

    ```python
    def regularised_mse_on_dataframe(model, _data):
        n = len(model.coef_)
        polynomial_data = add_polynomial_features(_data, n)
        X = polynomial_data.drop(columns=['y'])
        y = polynomial_data['y']
        y_pred = polymodel.predict(X)
        alpha = total_regularisation_strength
        w = np.append(polymodel.coef_, polymodel.intercept_)
    
        mse = mean_squared_error(y, y_pred) + alpha.value*l1_ratio.value*np.linalg.norm(w, 1) + alpha.value*(1 - l1_ratio.value)*np.linalg.norm(w, 2)**2
        return mse
    ```

    3. No: you're adding nonnegative terms to the unregularised mse error. And evaluating on the same data

    4. Any un/regularised test/training error can be lower/higher than any other. Because you're evaluating on a different dataset, so you could get lucky and the data could really well match the predictions. 

    In general, the test error will be higher than the training error for an unregularised mse because of the likelihood of overtraining.

    5. High L1 regularisation encourages sparisty in the weights. So you end up with a polynomial prediction that has lots of zero weights: the polynomial has no linear or quadratic or cubic component.

    6. If you had unlimited training data (and you can change this in the code above!), your model would get closer to the ground truth. With less data, a more regularised model will make better predictions. It's very difficult for a predictive model to extrapolate here, as the x values of the training data are very limited. We'd need to have a wider range of training data over more x values to get better predictions
    """)})
    return


@app.cell
def _(polymodel, test_data):
    from sklearn.metrics import mean_squared_error

    def mse_on_dataframe(model, _data):
        n = len(model.coef_)
        polynomial_data = add_polynomial_features(_data, n)
        X = polynomial_data.drop(columns=['y'])
        y = polynomial_data['y']
        y_pred = polymodel.predict(X)
        mse = mean_squared_error(y, y_pred)
        return mse

    mse = mse_on_dataframe(polymodel, test_data)
    mse
    return (mse,)


@app.cell
def _(mse, polymodel, test_data):
    def regularised_mse_on_dataframe(model, _data):
        mse = 0 #fill this in!!!
        return mse

    mse_reg = regularised_mse_on_dataframe(polymodel, test_data)
    (mse, mse_reg)
    return


@app.cell
def _(l1_ratio, total_regularisation_strength):
    (total_regularisation_strength, l1_ratio)
    return


@app.cell
def _(pp):
    pp
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
