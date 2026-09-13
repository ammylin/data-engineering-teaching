import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ── Data Loading ──────────────────────────────────────────────────────────────


def load_data(filepath: str) -> pd.DataFrame:
    """Load the weather CSV into a DataFrame."""
    df = pd.read_csv(filepath)
    return df


# ── Data Cleaning ─────────────────────────────────────────────────────────────


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean the raw weather DataFrame.

    Steps performed:
    - Drop rows where avg_temp_f is missing.
    - Drop rows where avg_temp_f is physically unreasonable (outside -60 to 130 °F).
    - Fill missing precipitation_in values with the city's monthly average.
    - Reset the index after dropping rows.
    """
    # 1. Drop rows with no temperature at all — we cannot impute this.
    df = df.dropna(subset=["avg_temp_f"])

    # 2. Remove physically impossible temperature values.
    df = df[df["avg_temp_f"].between(-60, 130)]

    # 3. Impute missing precipitation with city-level mean.
    df["precipitation_in"] = df.groupby("city")["precipitation_in"].transform(
        lambda x: x.fillna(x.mean())
    )

    df = df.reset_index(drop=True)
    return df


# ── Analysis Functions ────────────────────────────────────────────────────────


def compute_annual_averages(df: pd.DataFrame) -> pd.DataFrame:
    """
    Return a DataFrame with each city's mean annual temperature,
    total annual precipitation, and mean sunny days, sorted warmest first.
    """
    annual = (
        df.groupby(["city", "state"])
        .agg(
            avg_annual_temp_f=("avg_temp_f", "mean"),
            total_precip_in=("precipitation_in", "sum"),
            avg_sunny_days=("sunny_days", "mean"),
        )
        .reset_index()
        .sort_values("avg_annual_temp_f", ascending=False)
        .reset_index(drop=True)
    )
    return annual


def compute_temperature_range(df: pd.DataFrame) -> pd.DataFrame:
    """
    Return each city's warmest month, coldest month, and seasonal temperature
    range (warmest – coldest).
    """
    city_range = df.groupby("city")["avg_temp_f"].agg(
        warmest_temp="max", coldest_temp="min"
    )
    city_range["seasonal_range_f"] = (
        city_range["warmest_temp"] - city_range["coldest_temp"]
    )
    return city_range.sort_values("seasonal_range_f", ascending=False).reset_index()


# ── Visualization Functions ───────────────────────────────────────────────────


def plot_annual_temp_bar(annual_df: pd.DataFrame, save_path: str = None):
    """Bar chart of mean annual temperature by city."""
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.barplot(
        data=annual_df,
        x="city",
        y="avg_annual_temp_f",
        hue="city",
        palette="coolwarm",
        legend=False,
        ax=ax,
    )
    ax.set_title("Mean Annual Temperature by City", fontsize=14)
    ax.set_xlabel("City")
    ax.set_ylabel("Avg Annual Temp (°F)")
    ax.tick_params(axis="x", rotation=30)
    plt.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=100)
    return fig


def plot_monthly_temp_lines(df: pd.DataFrame, save_path: str = None):
    """Line chart showing monthly temperature trends for all cities."""
    month_order = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December",
    ]
    df = df.copy()
    df["month"] = pd.Categorical(df["month"], categories=month_order, ordered=True)
    df = df.sort_values("month")

    fig, ax = plt.subplots(figsize=(12, 6))
    for city, group in df.groupby("city"):
        ax.plot(group["month"], group["avg_temp_f"], marker="o", label=city)
    ax.set_title("Monthly Average Temperature by City", fontsize=14)
    ax.set_xlabel("Month")
    ax.set_ylabel("Avg Temp (°F)")
    ax.tick_params(axis="x", rotation=45)
    ax.legend(loc="upper left", fontsize=8)
    plt.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=100)
    return fig


def plot_temp_vs_precip(annual_df: pd.DataFrame, save_path: str = None):
    """Scatter plot: annual temperature vs. annual precipitation."""
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(
        annual_df["avg_annual_temp_f"],
        annual_df["total_precip_in"],
        s=100,
        color="steelblue",
        edgecolors="black",
    )
    for _, row in annual_df.iterrows():
        ax.annotate(
            row["city"],
            (row["avg_annual_temp_f"], row["total_precip_in"]),
            textcoords="offset points",
            xytext=(6, 4),
            fontsize=8,
        )
    ax.set_title("Annual Temperature vs. Precipitation", fontsize=14)
    ax.set_xlabel("Mean Annual Temp (°F)")
    ax.set_ylabel("Total Annual Precipitation (in)")
    plt.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=100)
    return fig


# ── Main: run the full analysis as a script ───────────────────────────────────


def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(base_dir, "data", "us_city_weather.csv")

    print("Loading data...")
    df = load_data(data_path)
    print(f"  Rows loaded: {len(df)}")

    print("Cleaning data...")
    df = clean_data(df)
    print(f"  Rows after cleaning: {len(df)}")

    print("\nAnnual averages (sorted warmest → coolest):")
    annual = compute_annual_averages(df)
    print(annual.to_string(index=False))

    print("\nSeasonal temperature range by city:")
    ranges = compute_temperature_range(df)
    print(ranges.to_string(index=False))

    print("\nGenerating plots...")
    plot_annual_temp_bar(
        annual, save_path=os.path.join(base_dir, "annual_temp_bar.png")
    )
    plot_monthly_temp_lines(
        df, save_path=os.path.join(base_dir, "monthly_temp_lines.png")
    )
    plot_temp_vs_precip(annual, save_path=os.path.join(base_dir, "temp_vs_precip.png"))
    print("  Plots saved.")

    print("\nDone.")


if __name__ == "__main__":
    main()
