# validators.py
from src.exceptions import DataFrameException

def df_validator(expected_cols, df):
    """
    Validate that a DataFrame contains exactly the expected columns
    and is not empty.

    Args:
        expected_cols (list[str]): List of expected column names.
        df (pandas.DataFrame): The DataFrame to validate.

    Raises:
        DataFrameException: If a required column is missing,
            an unexpected column is found, or the DataFrame is empty.
    """
    expected_lower = {col.lower(): col for col in expected_cols}
    for col_lower, original_col in expected_lower.items():
        if col_lower not in [c.lower() for c in df.columns]:
            raise DataFrameException(
                message="coluna esperada não encontrada.",
                column=original_col
            )
        
    for col in df.columns:
        if col.lower() not in expected_lower:
            raise DataFrameException(
                message="coluna não esperada encontrada.",
                column=col
            )

    if df.empty:
        raise DataFrameException(f"A planilha está vazia")
    