"""Reusable cleaning functions for messy tabular data."""
import pandas as pd


def clean_text(df, columns):
    """Strip spaces and use Title Case in text columns."""
    for col in columns:
        df[col] = df[col].str.strip().str.title()
    return df


def clean_dates(df, columns):
    """Convert columns to datetime. Bad values become NaT."""
    for col in columns:
        df[col] = pd.to_datetime(df[col], errors="coerce")
    return df


def clean_numbers(df, columns):
    """Convert columns to numbers. Bad values become NaN."""
    for col in columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


def fill_missing(df, numeric_cols, text_cols, text_fill="Unknown"):
    """Fill numeric gaps with the median and text gaps with a label."""
    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].median())
    for col in text_cols:
        df[col] = df[col].fillna(text_fill)
    return df


def clean_data(df, text_cols, date_cols, number_cols):
    """Run all cleaning steps and return a clean copy."""
    df = df.drop_duplicates().copy()
    df = clean_text(df, text_cols)
    df = clean_dates(df, date_cols)
    df = clean_numbers(df, number_cols)
    df = fill_missing(df, number_cols, text_cols)
    return df


if __name__ == "__main__":
    messy = pd.DataFrame({
        "name":   ["Ali", "Sara", "Sara", "  zara ", None],
        "age":    ["25", "31", "31", "N/A", "22"],
        "city":   ["Peshawar", "lahore", "lahore", "Karachi", None],
        "salary": ["50000", "62000", "62000", None, "55000"],
        "joined": ["2024-01-15", "2023-06-01", "2023-06-01", "bad date", "2024-05-05"],
    })
    clean = clean_data(messy,
                       text_cols=["name", "city"],
                       date_cols=["joined"],
                       number_cols=["age", "salary"])
    print(clean)
    print(clean.dtypes)