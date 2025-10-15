from __future__ import annotations

import numpy as np
import pandas as pd
from typing import Dict, Iterable


def _strip_to_numeric(series: pd.Series) -> pd.Series:
    """
    Convert a string-typed Series containing numbers with possible units/symbols
    into floats by stripping non-numeric characters, coercing to numeric,
    and rounding to two decimals.
    """
    # Preserve NaNs, strip everything except digits, minus and decimal point
    cleaned = series.astype(str).str.replace(r"[^0-9.\-]", "", regex=True)
    numeric = pd.to_numeric(cleaned, errors="coerce")
    return numeric.round(2)


def _fill_with_rounded_mean(series: pd.Series) -> pd.Series:
    """
    Fill NaNs in a numeric Series with the rounded (2dp) mean of non-null values.
    """
    if series.dropna().empty:
        # Nothing to compute; just return series as-is
        return series
    mean_val = round(series.mean(skipna=True), 2)
    return series.fillna(mean_val).round(2)


def _normalize_true_false(series: pd.Series) -> pd.Series:
    """
    Normalize a boolean-like column to the strings "TRUE" or "FALSE".
    Accepts values like 1/Y/Yes/True and 0/N/No/False (any case, with whitespace).
    """
    truthy = {"1", "Y", "YES", "TRUE", "T"}
    falsy = {"0", "N", "NO", "FALSE", "F"}

    def to_tf(value: object) -> object:
        if pd.isna(value):
            return value
        s = str(value).strip()
        if s == "" or s == "?":
            return np.nan
        su = s.upper()
        if su in truthy:
            return "TRUE"
        if su in falsy:
            return "FALSE"
        # Fallback: preserve existing normalized TRUE/FALSE
        if su == "TRUE":
            return "TRUE"
        if su == "FALSE":
            return "FALSE"
        # Unknown tokens default to FALSE per strict normalization
        return "FALSE"

    return series.map(to_tf)


def pandas_energy_drink_cleaner(input_file: str) -> pd.DataFrame:
    """
    Clean the messy energy drinks dataset using Pandas.

    Steps applied:
      1) Drop columns: "Cals" and "Caffeine Content" (if present)
      2) Drop rows with missing ("?" or blank) in required columns:
         "Drink Name", "Brand", "Flavor", "Carbonated",
         "Artificial Sweeteners", "Vegan Friendly"
      3) Fill missing in "Color" with "Clear" and in "Notes" with "None"
      4) Strip units and convert to float for numeric columns, filling NaNs
         with the rounded mean (2 dp):
         "Calories", "Caffeine (mg)", "Sugar (g)", "Price (USD)",
         "Taurine (mg)", "Sodium (mg)", "Popularity Score"
      5) Normalize boolean-like columns ("Carbonated", "Artificial Sweeteners",
         "Vegan Friendly") to strings "TRUE" or "FALSE"
      6) Write to CSV: "pandas_cleaned_energy_drinks.csv" (do not reset index)

    Returns the cleaned DataFrame.
    """
    # Read all data as strings to safely handle units and custom missing tokens
    df = pd.read_csv(input_file, dtype=str, keep_default_na=False)

    # Treat "?" and all-whitespace cells as missing
    df.replace("?", np.nan, inplace=True)
    df = df.replace(r"^\s*$", np.nan, regex=True)

    # 1) Drop specified columns if they exist
    df = df.drop(columns=[c for c in ["Cals", "Caffeine Content"] if c in df.columns], errors="ignore")

    # 2) Drop rows missing in required columns
    required_columns: Iterable[str] = (
        "Drink Name",
        "Brand",
        "Flavor",
        "Carbonated",
        "Artificial Sweeteners",
        "Vegan Friendly",
    )
    required_present = [c for c in required_columns if c in df.columns]
    if required_present:
        df = df.dropna(subset=required_present)

    # 3) Fill missing Color/Notes
    if "Color" in df.columns:
        df["Color"] = df["Color"].fillna("Clear")
    if "Notes" in df.columns:
        df["Notes"] = df["Notes"].fillna("None")

    # 4) Numeric conversions with unit stripping and mean imputation
    numeric_columns: Iterable[str] = (
        "Calories",
        "Caffeine (mg)",
        "Sugar (g)",
        "Price (USD)",
        "Taurine (mg)",
        "Sodium (mg)",
        "Popularity Score",
    )
    for col in numeric_columns:
        if col not in df.columns:
            continue
        numeric_series = _strip_to_numeric(df[col])
        df[col] = _fill_with_rounded_mean(numeric_series)

    # 5) Normalize boolean-like columns to TRUE/FALSE strings
    boolean_columns: Iterable[str] = (
        "Carbonated",
        "Artificial Sweeteners",
        "Vegan Friendly",
    )
    for col in boolean_columns:
        if col in df.columns:
            df[col] = _normalize_true_false(df[col])

    # 6) Write output without resetting the index
    df.to_csv("pandas_cleaned_energy_drinks.csv", index=True)

    return df
