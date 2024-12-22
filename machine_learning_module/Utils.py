import pandas as pd

DEFAULT_SEPARATOR = ";"
DEFAULT_ROUND_DIGITS = 3

def save_dataframe_to_csv(output_file_path: str, data, separator: str = DEFAULT_SEPARATOR):
    data.to_csv(output_file_path, sep=separator, index=False)
    print(f"=== Saved file to {output_file_path} ===")


def load_dataframe_from_csv(file_path):
    df = pd.read_csv(file_path, sep=DEFAULT_SEPARATOR)
    print(f"=== Loaded data from {file_path} successfully ===")
    return df
