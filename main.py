import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def get_info(df: pd.DataFrame) -> None:
    """
    This function takes a DataFrame as input and returns basic information about the DataFrame.

    Parameters:
    df (DataFrame): The input DataFrame to be analyzed.

    Returns:
    None: Just prints a summary of the DataFrame.
    """
    df.info()


def clean_df(df: pd.DataFrame) -> pd.DataFrame:
    """
    This function takes a DataFrame as input and returns a cleaned version of the DataFrame by removing rows where all values are NaN.

    Parameters:
    df (DataFrame): The input DataFrame to be cleaned.

    Returns:
    DataFrame: A cleaned version of the input DataFrame withhout rows where all values are NaN.
    """

    dropped_df = df.dropna(how="all")  # removes rows where all values are NaN
    return dropped_df


def create_dfXt(df: pd.DataFrame, strain: str, t: int) -> pd.DataFrame:
    """This function takes a DataFrame, a strain name, and a temperature value as input, and returns a new DataFrame.

    Parameters:
    df (DataFrame): The input DataFrame.
    strain (str): Name of the strain to filter the DataFrame by.
    t (int): Temperature value to filter the DataFrame by.

    Returns:
    DataFrame: A new DataFrame containing only information for the specified strain and temperature.
    """
    dfXt = df[(df["strain"] == strain) & (df["temperature"] == t)]
    if dfXt.empty:
        raise ValueError(f"No data for strain {strain} and temperature {t}.")
    return dfXt


def plot_growth(dfXt: pd.DataFrame) -> None:
    """
    This function takes a DataFrame as input and creates a plot of OD600 over time for the specified strain and temperature.

    Parameters:
    dfXt (DataFrame): Growth data for a specific strain and temperature.

    Returns:
    None:
    """
    strain = dfXt["strain"].unique()[0]
    t = dfXt["temperature"].unique()[0]

    plt.figure()
    dfXt["od600_interp"] = dfXt["od600"].interpolate(method="linear")
    plt.plot(dfXt["time"], dfXt["od600_interp"], marker="o", linestyle="-")
    plt.xlabel("Time(hours)")
    plt.ylabel("OD600")
    plt.title(f"Growth curve for strain {strain} at {t}°C")
    plt.show()


if __name__ == "__main__":
    df = pd.read_csv("growth_data.csv")

    # basic info about the data
    get_info(df)

    # cleaning data
    cleaned_df = clean_df(df)

    # analysis
    dfXt = create_dfXt(cleaned_df, "C", 37)
    print(dfXt)
    plot_growth(dfXt)

# NaN_values = df.isna()
# NaN_values_sum = NaN_values.sum()  # calculates the null values for each column


# zobrazit statistiky pro každá z kmenů, vybrat kokrétní kmen (možnost zadat) a teplotu (taky možnost zadat) a zobrazit graf od na čase
