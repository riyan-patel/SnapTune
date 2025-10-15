import csv
import math
import re
from typing import List, Dict, Any

import pandas as pd


FINAL_COLUMNS: List[str] = [
    "Drink Name",
    "Brand",
    "Flavor",
    "Calories",
    "Caffeine (mg)",
    "Sugar (g)",
    "Price (USD)",
    "Carbonated",
    "Color",
    "Artificial Sweeteners",
    "Taurine (mg)",
    "Sodium (mg)",
    "Vegan Friendly",
    "Popularity Score",
    "Notes",
]


_POSITIVE_FLAGS = {"1", "y", "yes", "true", "t"}
_NEGATIVE_FLAGS = {"0", "n", "no", "false", "f"}


def _parse_numeric(value: Any) -> float:
    """Extract the first numeric value from a cell and convert to float.

    Returns math.nan if no numeric value is found or the value is missing.
    This removes units like mg, g, kcal, dollar signs, etc.
    """
    if value is None:
        return math.nan
    s = str(value).strip()
    if s == "" or s == "?":
        return math.nan
    s = s.replace(",", "")
    match = re.search(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", s)
    if not match:
        return math.nan
    try:
        return float(match.group(0))
    except ValueError:
        return math.nan


def _normalize_bool_flag(value: Any) -> str:
    """Normalize a variety of truthy/falsey values to 'TRUE'/'FALSE'."""
    if isinstance(value, bool):
        return "TRUE" if value else "FALSE"
    s = str(value).strip()
    if s == "?" or s == "":
        # Caller should have dropped rows with '?' in these columns already
        # Default to FALSE if somehow reached
        return "FALSE"
    lowered = s.lower()
    if lowered in _POSITIVE_FLAGS:
        return "TRUE"
    if lowered in _NEGATIVE_FLAGS:
        return "FALSE"
    # Already normalized?
    if s.upper() in {"TRUE", "FALSE"}:
        return s.upper()
    # Fallback: treat any non-zero numeric as TRUE, zero as FALSE
    num = _parse_numeric(s)
    if math.isnan(num):
        return "FALSE"
    return "TRUE" if num != 0.0 else "FALSE"


def csv_module_energy_drink_cleaner(input_file: str) -> List[List[Any]]:
    """
    Clean the energy drinks CSV using only the csv module and return list of lists.

    Steps implemented per specification:
    1) Drop 'Cals' and 'Caffeine Content' columns
    2) Drop rows with '?' in Drink Name, Brand, Flavor, Carbonated, Artificial Sweeteners, Vegan Friendly
    3) Fill missing Color -> 'Clear', Notes -> 'None'
    4) For numeric columns, strip units, convert to float, fill missing with column average (2 decimals)
    5) Normalize Carbonated/Artificial Sweeteners/Vegan Friendly to 'TRUE'/'FALSE'
    6) Write cleaned CSV to 'cleaned_energy_drinks_2.csv' and return data as list of lists
    """
    with open(input_file, newline="") as f:
        reader = csv.DictReader(f)
        rows: List[Dict[str, Any]] = list(reader)

    # Step 1: drop extra columns if present
    cols_to_drop = {"Cals", "Caffeine Content"}

    # Step 2: filter invalid rows (with '?') in required columns
    required_cols = [
        "Drink Name",
        "Brand",
        "Flavor",
        "Carbonated",
        "Artificial Sweeteners",
        "Vegan Friendly",
    ]
    filtered_rows: List[Dict[str, Any]] = []
    for row in rows:
        ok = True
        for col in required_cols:
            val = row.get(col, "")
            if val is None:
                ok = False
                break
            if str(val).strip() == "?":
                ok = False
                break
        if ok:
            filtered_rows.append(row)

    # Step 3: fill Color and Notes
    for row in filtered_rows:
        color_val = row.get("Color", "")
        notes_val = row.get("Notes", "")
        if str(color_val).strip() in {"", "?"}:
            row["Color"] = "Clear"
        if str(notes_val).strip() in {"", "?"}:
            row["Notes"] = "None"

    # Step 4: numeric columns - compute means from recorded numeric values
    numeric_cols = [
        "Calories",
        "Caffeine (mg)",
        "Sugar (g)",
        "Price (USD)",
        "Taurine (mg)",
        "Sodium (mg)",
        "Popularity Score",
    ]
    values_by_col: Dict[str, List[float]] = {c: [] for c in numeric_cols}
    for row in filtered_rows:
        for col in numeric_cols:
            val = _parse_numeric(row.get(col))
            if not math.isnan(val):
                values_by_col[col].append(val)
    means: Dict[str, float] = {}
    for col in numeric_cols:
        col_vals = values_by_col[col]
        means[col] = round(sum(col_vals) / len(col_vals), 2) if col_vals else math.nan

    # Apply numeric conversion and fillna with means
    for row in filtered_rows:
        for col in numeric_cols:
            val = _parse_numeric(row.get(col))
            if math.isnan(val):
                val = means[col]
            row[col] = round(val, 2) if not math.isnan(val) else val

    # Step 5: normalize boolean-like columns
    bool_cols = ["Carbonated", "Artificial Sweeteners", "Vegan Friendly"]
    for row in filtered_rows:
        for col in bool_cols:
            row[col] = _normalize_bool_flag(row.get(col))

    # Step 1 (cont): assemble final rows/headers, excluding dropped columns and reordering
    cleaned_rows: List[List[Any]] = []
    for row in filtered_rows:
        # Remove the dropped columns from row dict to avoid confusion
        for c in cols_to_drop:
            if c in row:
                row.pop(c, None)
        cleaned_rows.append([row.get(col, None) for col in FINAL_COLUMNS])

    # Write to CSV
    with open("cleaned_energy_drinks_2.csv", "w", newline="") as f2:
        writer = csv.writer(f2)
        writer.writerow(FINAL_COLUMNS)
        writer.writerows(cleaned_rows)

    return [FINAL_COLUMNS] + cleaned_rows


def pandas_energy_drink_cleaner(input_file: str) -> pd.DataFrame:
    """
    Clean the energy drinks dataset using pandas and return a DataFrame.

    - Drops 'Cals' and 'Caffeine Content'
    - Drops rows with '?' in key categorical columns
    - Fills 'Color' with 'Clear' and 'Notes' with 'None' for missing/'?'
    - Strips units and converts numeric columns to float; fills missing with column mean (rounded to 2 decimals)
    - Normalizes boolean-like columns to 'TRUE'/'FALSE'
    - Writes to 'pandas_cleaned_energy_drinks.csv' without resetting index
    """
    df = pd.read_csv(input_file)

    # Step 1: drop unnecessary columns
    df = df.drop(columns=["Cals", "Caffeine Content"], errors="ignore")

    # Step 2: drop rows with '?' in required columns
    required_cols = [
        "Drink Name",
        "Brand",
        "Flavor",
        "Carbonated",
        "Artificial Sweeteners",
        "Vegan Friendly",
    ]
    for col in required_cols:
        if col in df.columns:
            df = df[df[col].astype(str).str.strip() != "?"]

    # Step 3: fill Color and Notes
    for col, default in [("Color", "Clear"), ("Notes", "None")]:
        if col in df.columns:
            series = df[col]
            mask_missing = series.isna() | series.astype(str).str.strip().isin(["", "?"])
            df.loc[mask_missing, col] = default

    # Step 4: numeric processing
    numeric_cols = [
        "Calories",
        "Caffeine (mg)",
        "Sugar (g)",
        "Price (USD)",
        "Taurine (mg)",
        "Sodium (mg)",
        "Popularity Score",
    ]
    for col in numeric_cols:
        if col in df.columns:
            parsed = df[col].map(_parse_numeric)
            mean_val = round(parsed.dropna().mean(), 2) if not parsed.dropna().empty else math.nan
            df[col] = parsed.fillna(mean_val).round(2)

    # Step 5: normalize boolean-like columns
    bool_cols = ["Carbonated", "Artificial Sweeteners", "Vegan Friendly"]
    for col in bool_cols:
        if col in df.columns:
            df[col] = df[col].map(_normalize_bool_flag)

    # Step 6: reorder columns to final schema if all present; otherwise keep existing order
    missing_cols = [c for c in FINAL_COLUMNS if c not in df.columns]
    if not missing_cols:
        df = df[FINAL_COLUMNS]

    # Write output without resetting index
    df.to_csv("pandas_cleaned_energy_drinks.csv", index=True)

    return df
