import matplotlib.pyplot as plt
import seaborn as sns


def plot_correlation(df):
    fig, ax = plt.subplots()
    sns.heatmap(df.corr(), annot=True, ax=ax)
    return fig


def plot_prediction(y_test, y_pred):
    fig, ax = plt.subplots()
    ax.scatter(y_test, y_pred)
    ax.set_xlabel("Actual ELO")
    ax.set_ylabel("Predicted ELO")
    return fig