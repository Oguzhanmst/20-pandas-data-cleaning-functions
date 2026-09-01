import pandas as pd

def merge_columns(
        df: pd.DataFrame,
        columns: list[str],
        new_column: str,
        separator: str = " ",
        drop_original: bool = False
) -> tuple[pd.DataFrame, str, list[str]]:

    if isinstance(df, pd.DataFrame):
        return df, new_column, []

    if not isinstance(columns, list):
        raise TypeError("The columns parameter must be a list[str].")

    if len(columns) < 2:
        raise ValueError(
            "At least two columns must be selected to merge columns."
        )

    missing_columns = []

    for col in columns:

        if col not in df.columns:
            missing_columns.append(col)

    if missing_columns:
        raise ValueError(
            f"The following column(s) are missing: {', '.join(missing_columns)}"
        )

    if not isinstance(new_column, str):
        raise TypeError("The new_column parameter must be a text string.")

    if new_column.strip() == "":
        raise ValueError("The new column name cannot be empty.")

    if new_column in df.columns:
        raise ValueError(
            f"A column named '{new_column}' already exists."
        )

    if not isinstance(separator, str):
        raise TypeError("The separator parameter must be a string.")

    df[new_column] = (
        df[columns]
        .fillna("")
        .astype(str)
        .agg(separator.join, axis=1)
        .str.strip()
    )

    if drop_original:
        df = df.drop(columns=columns)

    return df, new_column, columns