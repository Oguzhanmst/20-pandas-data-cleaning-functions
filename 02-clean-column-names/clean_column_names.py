import pandas as pd

def clean_column_names( df: pd.DataFrame ) -> tuple[pd.DataFrame, dict[str, str]]:

    if not isinstance(df, pd.DataFrame):
        raise TypeError("The parameter must be a pandas DataFrame.")

    if df.empty:
        return df, {}

    old_columns = list(df.columns)

    new_columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(r"\s+", "_", regex=True)
    )

    if len(set(new_columns)) != len(new_columns):
        raise ValueError(
            "Duplicate column names emerged after the column names were cleaned."
        )

    df.columns = new_columns

    names = dict(zip(old_columns, new_columns))

    return df, names