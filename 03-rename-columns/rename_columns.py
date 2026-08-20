import pandas as pd

def rename_columns(
    df: pd.DataFrame,
    mapping: dict[str, str]
) -> tuple[pd.DataFrame, dict[str, str]]:

    if not isinstance(df, pd.DataFrame):
        raise TypeError(
            "The parameter must be a pandas DataFrame."
        )

    if not isinstance(mapping, dict):
        raise TypeError(
            "The mapping parameter must be a dict[str, str]."
        )

    missing_columns = []

    for old_name in mapping.keys():

        if old_name not in df.columns:
            missing_columns.append(old_name)

    if missing_columns:
        raise ValueError(
            f"The following column(s) are missing: "
            f"{', '.join(missing_columns)}"
        )

    for new_name in mapping.values():

        if not isinstance(new_name, str):
            raise TypeError(
                "New column names must be strings."
            )

        if new_name.strip() == "":
            raise ValueError(
                "The new column name cannot be empty."
            )

    future_columns = list(df.columns)

    for old_name, new_name in mapping.items():

        index = future_columns.index(old_name)
        future_columns[index] = new_name

    if len(future_columns) != len(set(future_columns)):
        raise ValueError(
            "Duplicate column names are created as a result of renaming."
        )

    df = df.rename(columns=mapping)

    return df, mapping