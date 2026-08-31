import pandas as pd

def swap_columns(
        df: pd.DataFrame,
        first_column: str,
        second_column: str
) -> tuple[pd.DataFrame, tuple[str, str]]:

    if not isinstance(df, pd.DataFrame):
        raise TypeError(
            "The parameter must be a pandas DataFrame."
        )

    if not isinstance(first_column, str):
        raise TypeError("The first_column parameter must be a string value.")

    if not isinstance(second_column, str):
        raise TypeError("The second_column parameter must be a string value.")

    missing_columns = []

    if first_column not in df.columns:
        missing_columns.append(first_column)

    if second_column not in df.columns:
        missing_columns.append(second_column)

    if missing_columns:
        raise ValueError(
            f"The following column(s) are missing: "
            f"{', '.join(missing_columns)}"
        )

    # Aynı kolon seçilemez.
    if first_column == second_column:
        raise ValueError(
            "Two different selections must be made to change the column."
        )

    columns = list(df.columns)

    first_index = columns.index(first_column)
    second_index = columns.index(second_column)

    columns[first_index], columns[second_index] = (
        columns[second_index],
        columns[first_index]
    )

    df = df[columns]

    return df, (first_column, second_column)