import pandas as pd


df = pd.DataFrame({
    "sales": [100, 150, 200, 300, 250],
    "cost": [60, 80, 120, 150, 140],
    "advertising": [10, 15, 20, 40, 30]
})


def inspect_dataset() -> dict:
    return {
        "rows": len(df),
        "columns": df.columns.tolist(),
        "dtypes": df.dtypes.astype(str).to_dict(),
        "missing_values": df.isna().sum().to_dict()
    }


def calculate_statistics(column: str) -> dict:

    if column not in df.columns:
        raise ValueError(f"Unknown column: {column}")

    values = df[column]

    return {
        "column": column,
        "mean": float(values.mean()),
        "median": float(values.median()),
        "std": float(values.std()),
        "min": float(values.min()),
        "max": float(values.max())
    }


def calculate_correlation(
    column1: str,
    column2: str
) -> dict:

    for column in [column1, column2]:
        if column not in df.columns:
            raise ValueError(f"Unknown column: {column}")

    correlation = df[column1].corr(df[column2])

    return {
        "column1": column1,
        "column2": column2,
        "correlation": float(correlation)
    }