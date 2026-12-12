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
    return mo, np, pd, plt


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""# Question 1""")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md(r"""

    ### Question

    I've generated a `simple_nonlinear_data` dataset below. This is _pseudo-data_ (I made it up).

    1. **Inspect** the `simple_nonlinear_data` function below. Write a formula in $\LaTeX$  for the formula of the ith target datapoint $y^{(i)}$, as a function of $x^{(i)}$, _ignoring_ the Gaussian noise,

    _You can use the internet to help and I won't expect you to remember $\LaTeX$ notation in the exam. But it's a useful skill_

    2. What is the _variance_ of the Gaussian random noise I added to the data?
    """),kind='warn')
    return


@app.cell
def _(np, pd):
    def simple_nonlinear_data(n): #n is the number of data points
        X = np.linspace(-5, 8, n) # evenly spaced numbers between -5 and 8
        y = 0.2*X**3 - 2*X**2 + 4*X + 5 + (np.random.randn(len(X)) * 10) # target variable pseudo data. remember ** is "to the power of". randn samples a gaussian with mean 0 and variance 1
        df = pd.DataFrame({'x' : X, 'y': y})
        return df
    return (simple_nonlinear_data,)


@app.cell
def _(simple_nonlinear_data):
    simple_nonlinear_data(30).head() #head shows the top 5 rows
    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({"### Answer" : mo.md(r"""



    $y^{(i)} = 0.2 (x^{(i)})^3 - 2 (x^{(i)})^2 + 4 x^{(i)} + 5$




    With the Gaussian noise you could write

    $y^{(i)} = 0.2 (x^{(i)})^3 - 2 (x^{(i)})^2 + 4 x^{(i)} + 5 + \eta^{(i)}$, where $\eta^{(i)} \sim \mathcal{N}(0, 100)$. 

    The variance of the noise is $\sigma^2 = 100$. Because we multiplied a standard random variable (`numpy.random.randn`) by 10. The original random variable has $\sigma^2=1$ by default. Multiplying a random variable by $c$ multiplies its variance by $c^2$. 
    """)})
    return


@app.cell
def _(plt, simple_nonlinear_data):
    def plot_simple_data():
        df = simple_nonlinear_data(30)
        plt.scatter(df['x'], df['y'] )
        plt.xlabel('x (independent variable)')
        plt.ylabel('y (target variable)')
        plt.show()
    plot_simple_data()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md(r"""
    Now I'm going to add a _dummy_ variable $x_0$ to the dataframe. I'll rename $x$ to $x_1$. See code below:
    """),kind='info')
    return


@app.cell
def _(simple_nonlinear_data):
    simple_df = simple_nonlinear_data(30)
    simple_df.insert(0, 'x0', 1) # add a new column in the 0th column. Set all the values in the column to 1
    simple_df.rename(columns={"x": "x1"}, inplace=True)
    simple_df
    return (simple_df,)


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md(r"""
    ### Question

    1. I want to build a linear regression with two parameters ($w_0$ and $w_1$). I've done most of the code. However, the formula for `y_predictions` in the function `linear_prediction` is wrong. Correct it

    _Hint: `np.matmul(A,b)` does matrix multiplication of a matrix $A$ with a vector $b$_

    2. What's the point of the dummy variable $x_0$? What do the parameters $w_0$ and $w_1$ represent?

    3. Fill in the missing `mse` function below, which should calculate the mean square error of your linear regression predictions against the targets in `simple_df`

    4. Change the plot below so that it shows the value of the mse in the title. Moving the sliders below should change the mse

    5. What is the effect of changing $w_0$ and $w_1$ on the predictions?

    *Hint:* ```f"mean squared error is {xx}"``` *is an f-string. It will display the value of the python variable `xx`*. So if `xx=4`, then

    `plt.title(f"xx = {xx}")` will display as `xx=4`

    """), kind='warn')
    return


@app.cell
def _(mo):
    mo.callout(mo.md(r"""
    ### You've done training

    - Moving around the sliders to minimise the MSE is the most basic form of training (/optimisation).
    - Gradient descent and other such training algorithms are just automated ways to do that 

    """), kind='info')
    return


@app.cell
def _(mo):
    w0 = mo.ui.slider(-5,5,0.1, show_value=True, label='$w_0$')
    w1 = mo.ui.slider(-5,5,0.1, show_value=True, label='$w_1$')
    (w0, w1)
    return w0, w1


@app.cell
def _(np, simple_df, w0, w1):
    def linear_prediction():
        X = simple_df[['x0', 'x1']].values   # extract feature matrix 
        w = [w0.value, w1.value]
        y_predictions = np.zeros(len(simple_df)) #CHANGE THIS LINE
        return y_predictions
    return (linear_prediction,)


@app.cell
def _(linear_prediction, mm, plt, simple_df):
    def plot_target_vs_prediction():
        y_preds = linear_prediction()
        #plt.scatter(y_preds, simple_df['y'].values)
        plt.scatter(simple_df['x1'].values, simple_df['y'].values)
        plt.scatter(simple_df['x1'].values, y_preds)
        plt.title(f"mean squared error is {mm}")
        plt.show()
    plot_target_vs_prediction()
    return


@app.cell
def _(linear_prediction, simple_df):
    def mse(preds):
        n = len(simple_df)
        residuals = preds - simple_df['y']
        return (residuals**2).sum() / n
    mm = mse(linear_prediction())
    return (mm,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""# Question 2: using a real dataset""")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md(r"""

    Below is a classic diabetes dataset. 

    - Info on the column variables is [here](https://scikit-learn.org/stable/datasets/toy_dataset.html#diabetes-dataset)
    - The target variable is a score that indicates how much the diabetes progressed in a year. Higher score = faster progression (bad)
    - Notice the varibles look weird. Who has an age of 0.03807 and a gender of -0.0446?!
    """))
    return


@app.cell
def _():
    from sklearn.datasets import load_diabetes
    from sklearn.linear_model import LinearRegression # useful for later
    from sklearn.metrics import mean_squared_error # useful for later

    health_df = load_diabetes(as_frame=True).frame # I just google these commands as I never remember them and it doesn't hurt me
    health_df #show first 5 rows (above)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md(r"""
    ### Questions

    1. Use pandas commands to query the mean and variance of each column. What do you notice? See dropdown below for an explanation
    2. Why do you think gender is a fraction? How is this possible?

    """), kind='warn')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({"### Reason for weird columns": mo.md(r"""

    Each column has been _normalised_. This is a common part of cleaning data. This means 
    - The mean was substracted from each column
    - The column was then divided by some number to make entries across columns of similar size.

    What number and why? 

    1. `health_df.mean() = 0`. So if a number is greater than zero, it means it's greater than the mean. Also this means that $var(X_{\bullet, i}) = \mathbb{E}[X_{\bullet, i}^2]$ (where $X_{\bullet, i}$ is the ith column of features)
    2. `health_df.var()` yields a weird number: 0.0022... for _every column_. Interesting!
    3. So I try `1 / health_df.var()` and get 442. Which is the number of rows! So $\mathbb{E}[X_{\bullet, i}^2] = \frac{1}{\text{number of rows}}$. 

    Clearly, they have done some weird normalisation so that the sum of the squared values in each column equals 1

    Usually, data is normalised so that the standard deviation and variance equal 1. But finding weirdinesses in the data is an important part of data science!

    Also, note that the mean is at numerical zero (not exactly zero due to arithmetic errors called floating point errors that computers always make).

    Overall, if we see that `bmi = 0.05`:
    - that doesn't mean that the bmi is _actually_ 0.05. It means it's slightly bigger than average. By $\frac{0.05}{\text{number of rows}}$ standard deviations. Which is about 1 standard deviation. 

    """), "### Reason why gender is a fraction" : mo.md(r"""

    - Gender is a _categorical_ variable, not a quantitative variable. It is therefore _not_ suitable for regressions, which predict continuous outputs based on continuous inputs (see cheatsheet)

    - However, modellers _often_ make quantitative variables categorical in a hacky way. Here they probably used female = 1 and male = -1, and then normalised the data. _Pretending_ it is a continuous variable when that's not reflected in the measurements

    _(Note philosophically gender might be continuous, but in this dataset there are only two values for gender, so it's been measured as binary. An assumption in the data and the measurement process that you can disagree with. Data and measurement often has lots of hidden assumptions that are ignored by the data scientist!)_

    These type of hacks are _common_ in regression / machine learning / neural networks. Get used to them!
    """)})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md(r"""
    ### Questions

    1. Do a linear regression on the data using the `sklearn` package. Looking at the companion notebook from the lectures might help! 

    2. Plot the actual targets against the predictions of the model
    3. Use the `mean_squared_error` function imported above (from scikitlearn) to evaluate the mse of your prediction
    """),kind='warn')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({"### Answer" : mo.md(r"""

    ```python
    X = health_df.drop(columns=['target'])
    y = health_df['target']

    model = LinearRegression()
    model.fit(X, y)

    y_pred = model.predict(X)

    print("Intercept (bias):", model.intercept_)
    print("Coefficients:", model.coef_)

    coefs = pd.DataFrame({
        'feature': X.columns,
        'weight': model.coef_
    })
    ```
    Plotting:
    ```python
    plt.scatter(y, y_pred, color='blue', label='Actual')
    plt.plot([y.min(), y.max()], [y.min(), y.max()], 'r--', label='Ideal')
    plt.xlabel("Actual Target (y)")
    plt.ylabel("Predicted Target (ŷ)")
    plt.title("Diabetes Dataset: Actual vs Predicted")
    plt.legend()
    plt.show()
    ```
    MSE:

    ```python
    mean_squared_error(y_pred, y)
    ```
    """
                                  
                                      )})
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md(r"""
    ### Questions

    1. Which independent variables are _positively_ correlated with diabetes regression. Which are _negatively_ correlated?

    *Hint: `model.intercept_` and `model.coef_` are your friends*
    2. Do a nonlinear regression: augment the independent variables with extra polynomial features. 

    (*You can see a template in the linear regression companion notebook*)

    3. Is the mean square error lower for the polynomial? Could it ever be higher?

    4. Which independent variables are positively / negatively correlated now? Do you find the model coefficients (weights) as easily interpretable?

    """), kind='warn')
    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({"### Example polynomial regression code" : mo.md(r"""

    ```python
    from sklearn.preprocessing import PolynomialFeatures


    poly = PolynomialFeatures(degree=2, include_bias=False)
    X_poly = poly.fit_transform(X)

    # Fit a linear regression model on the expanded features
    polymodel = LinearRegression()
    polymodel.fit(X_poly, y)

    # Make predictions
    y_pred_poly = polymodel.predict(X_poly)

    # Get feature names for the polynomial terms
    feature_names = poly.get_feature_names_out(X.columns)

    # Create a DataFrame for the coefficients
    polycoefs = pd.DataFrame({
        'feature': feature_names,
        'weight': polymodel.coef_
    })
    ```
    """), "### Answers" : mo.md(r"""

    1. Anything of the features for which the model weights were positive are positively correlated with diabetes progression. Vice versa for negative.

    So BMI and blood pressure are positively correlated (increasing these increases predicted pace of progression). And age is negatively correlated.

    3. My MSE was about 20% lower. It has to be lower! Trivially, a polynomial regression can recreate a linear regression by setting the weights for the extra augmented independent variables as zero. The regression will only set them as non zero if they improve predictions.

    4. It's quite hard to interpret weights now. For instance, the weight associated with age flipped (for me) from negative to positive. So is age^2. But presumably some relationships (e.g. age times s1) that involve age and are strongly negative account for the fact that old people in the linear regression have slower progression.

    """)

                 })
    return


@app.cell(hide_code=True)
def _(mo):
    _src = (
        "https://imgs.xkcd.com/comics/curve_fitting.png"
    )
    mo.image(src=_src, width="680px", rounded=True)
    return


if __name__ == "__main__":
    app.run()
