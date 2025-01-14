from machine_learning_module.Utils import DEFAULT_ROUND_DIGITS as round_digits


class MetricsCalculator:
    @staticmethod
    def last_n_days_avg_metric(data, field, n_days):
        return (float(
            data[field]
            .rolling(window=n_days, min_periods=1)
            .mean()
            .round(round_digits)
            .iloc[-1]
        ))

    @staticmethod
    def before_n_days_metric(data, field, n_days):
        return float(data[field].shift(n_days).iloc[-1])
