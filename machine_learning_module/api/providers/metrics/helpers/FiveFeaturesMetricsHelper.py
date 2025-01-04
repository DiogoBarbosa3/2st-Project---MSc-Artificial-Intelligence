from machine_learning_module.api.dto.PredictionMetrics.PredictionMetrics import PredictionMetrics
from machine_learning_module.api.providers.metrics.helpers.MetricsCalculator import MetricsCalculator


class FiveFeaturesMetricsHelper:

    @staticmethod
    def calculate_metrics(filtered_data, slot):
        # Note that this will vary during the Engineering phase of finding the best dataset and model
        metrics_names = [
            "7d_before_total_gross_sum",
            "last_7d_avg_total_items_transacted",
            "6d_before_people_count",
            "last_1d_avg_total_items_transacted",
            "slot",
            "7d_before_total_items_transacted"
        ]

        metrics = [MetricsCalculator.past_n_days_metric(filtered_data, "total_gross_sum", 7),
                   MetricsCalculator.last_n_days_avg_metric(filtered_data, "total_items_transacted", 7),
                   MetricsCalculator.past_n_days_metric(filtered_data, "people_count", 6),
                   MetricsCalculator.last_n_days_avg_metric(filtered_data, "total_items_transacted", 1),
                   float(slot),
                   MetricsCalculator.past_n_days_metric(filtered_data, "total_items_transacted", 7)]

        return PredictionMetrics(metrics_names=metrics_names, metrics=metrics)
