import time

import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np
from sklearn.model_selection import GridSearchCV

DEFAULT_SEPARATOR = ";"
DEFAULT_ROUND_DIGITS = 3


def save_dataframe_to_csv(base_file_name: str, data, separator: str = DEFAULT_SEPARATOR, with_timestamp: bool = False):
    if with_timestamp:
        current_datetime = pd.Timestamp.now().strftime("%Y%m%d_%H%M%S")
        final_file_name = f"{base_file_name}_{current_datetime}.csv"
    else:
        final_file_name = f"{base_file_name}.csv"
    data.to_csv(final_file_name, sep=separator, index=False)
    print(f"=== Saved file to {final_file_name} ===\n")


def load_dataframe_from_csv(file_path):
    df = pd.read_csv(file_path, sep=DEFAULT_SEPARATOR)
    print(f"=== Loaded data from {file_path} successfully ===\n")
    return df


def print_with_identifier(message, identifier=None):
    """
    Custom print function that prepends an identifier to the message if provided.
    If identifier is None, it prints the message normally.
    """
    green_text = lambda text: f"\033[92m{text}\033[0m"
    if identifier:
        print(green_text(f"~{identifier}~ - {message}"))
    else:
        print(green_text(message))
