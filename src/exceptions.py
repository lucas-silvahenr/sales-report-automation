# exceptions.py

class DataFrameException(Exception):
    """
    Raised when an error occurs in a specific DataFrame column.

    Args:
        message (str): Custom error message.
        column (str, optional): Name of the column that contains the error.
    """
    def __init__(self, message, column=None):
        self.col = column.lower() if column else None
        self.msg = message

        if self.col:
            super().__init__(f"Erro na coluna '{column}': {message}")
        else:
            super().__init__(message)
