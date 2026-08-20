import pandas as pd

def remove_duplicates(
    df: pd.DataFrame,
    subset: str | list[str] | None = None
) -> tuple[pd.DataFrame, int]:

    if not isinstance(df, pd.DataFrame):

        raise TypeError(
            "The parameter must be a pandas DataFrame."
        )

    if isinstance(subset, str):
        if subset not in df.columns:
            raise ValueError(f"The column '{subset}' does not exist.")

    elif isinstance(subset, list):
        missing_columns = []

        for col in subset:
            if col not in df.columns:
                missing_columns.append(col)

        if missing_columns:
            raise ValueError(
                f"The following column(s) are missing: {', '.join(missing_columns)}"
            )

    elif subset is not None:
        raise TypeError(
            "The subset parameter must be str, list[str], or None."
        )

    before = len(df)
    df = df.drop_duplicates(subset=subset,keep="first")
    after = len(df)

    removed_count = before - after

    return df, removed_count