import pandas as pd
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import seaborn as sns

import warnings
warnings.filterwarnings("ignore")

class EdaPerformer:

    @staticmethod
    def perform_time_series_eda(time_series: pd.DataFrame) -> pd.DataFrame:
        """
        Perform the Exploratory Data Analysis over the time series.
        This process will be dataset agnostic.
        :param time_series: The time series dataframe.
        :return: The modified time series dataframe.
        """
        print(time_series.head())
