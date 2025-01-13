from machine_learning_module.api.dto.PredictionMetrics.PredictionMetrics import PredictionMetrics
from machine_learning_module.api.providers.metrics.helpers.MetricsCalculator import MetricsCalculator


class FeaturesMetricsHelper:

    @staticmethod
    def five_features_calculate_metrics(filtered_data, slot):
        # Note that this will vary during the Engineering phase of finding the best dataset and model
        metrics_names = [
            "7d_before_total_gross_sum",
            "last_7d_avg_total_items_transacted",
            "6d_before_people_count",
            "last_1d_avg_total_items_transacted",
            "slot",
            "7d_before_total_items_transacted"
        ]

        metrics = [MetricsCalculator.before_n_days_metric(filtered_data, "total_gross_sum", 7),
                   MetricsCalculator.last_n_days_avg_metric(filtered_data, "total_items_transacted", 7),
                   MetricsCalculator.before_n_days_metric(filtered_data, "people_count", 6),
                   MetricsCalculator.last_n_days_avg_metric(filtered_data, "total_items_transacted", 1),
                   float(slot),
                   MetricsCalculator.before_n_days_metric(filtered_data, "total_items_transacted", 7)]

        return PredictionMetrics(metrics_names=metrics_names, metrics=metrics)

    @staticmethod
    def ten_features_calculate_metrics(filtered_data, slot):
        # Note that this will vary during the Engineering phase of finding the best dataset and model
        metrics_names = [
            "last_1d_avg_total_items_transacted",
            "last_30d_avg_total_gross_sum",
            "6d_before_conversion_tax",
            "last_30d_avg_people_count",
            "5d_before_total_gross_sum",
            "last_1d_avg_total_gross_sum",
            "last_1d_avg_conversion_tax",
            "last_14d_avg_total_gross_sum",
            "last_1d_avg_people_count",
            "4d_before_conversion_tax",
            "slot"
        ]

        metrics = [MetricsCalculator.last_n_days_avg_metric(filtered_data, "total_items_transacted", 1),
                   MetricsCalculator.last_n_days_avg_metric(filtered_data, "total_gross_sum", 30),
                   MetricsCalculator.before_n_days_metric(filtered_data, "conversion_tax", 6),
                   MetricsCalculator.last_n_days_avg_metric(filtered_data, "people_count", 30),
                   MetricsCalculator.before_n_days_metric(filtered_data, "total_gross_sum", 5),
                   MetricsCalculator.last_n_days_avg_metric(filtered_data, "total_gross_sum", 1),
                   MetricsCalculator.last_n_days_avg_metric(filtered_data, "conversion_tax", 1),
                   MetricsCalculator.last_n_days_avg_metric(filtered_data, "total_gross_sum", 14),
                   MetricsCalculator.last_n_days_avg_metric(filtered_data, "people_count", 1),
                   MetricsCalculator.before_n_days_metric(filtered_data, "conversion_tax", 4), slot]

        return PredictionMetrics(metrics_names=metrics_names, metrics=metrics)

    @staticmethod
    def fifteen_features_calculate_metrics(filtered_data, slot):
        metrics_names = [
            "last_30d_avg_total_items_transacted",
            "7d_before_people_count",
            "7d_before_total_items_transacted",
            "6d_before_people_count",
            "4d_before_people_count",
            "last_7d_avg_conversion_tax",
            "6d_before_total_items_transacted",
            "1d_before_total_items_transacted",
            "1d_before_total_gross_sum",
            "6d_before_total_gross_sum",
            "last_7d_avg_total_items_transacted",
            "7d_before_total_gross_sum",
            "slot",
            "5d_before_people_count",
            "last_30d_avg_conversion_tax",
            "1d_before_people_count",
            "5d_before_total_gross_sum",
            "2d_before_total_gross_sum"
        ]

        metrics = [MetricsCalculator.last_n_days_avg_metric(filtered_data, "total_items_transacted", 30),
                   MetricsCalculator.past_n_days_metric(filtered_data, "people_count", 7),
                   MetricsCalculator.past_n_days_metric(filtered_data, "total_items_transacted", 7),
                     MetricsCalculator.past_n_days_metric(filtered_data, "people_count", 6),
                     MetricsCalculator.past_n_days_metric(filtered_data, "people_count", 4),
                        MetricsCalculator.last_n_days_avg_metric(filtered_data, "conversion_tax", 7),
                        MetricsCalculator.past_n_days_metric(filtered_data, "total_items_transacted", 6),
                        MetricsCalculator.past_n_days_metric(filtered_data, "total_items_transacted", 1),
                        MetricsCalculator.past_n_days_metric(filtered_data, "total_gross_sum", 1),
                        MetricsCalculator.past_n_days_metric(filtered_data, "total_gross_sum", 6),
                        MetricsCalculator.last_n_days_avg_metric(filtered_data, "total_items_transacted", 7),
                        MetricsCalculator.past_n_days_metric(filtered_data, "total_gross_sum", 7),
                        float(slot),
                        MetricsCalculator.past_n_days_metric(filtered_data, "people_count", 5),
                        MetricsCalculator.last_n_days_avg_metric(filtered_data, "conversion_tax", 30),
                        MetricsCalculator.past_n_days_metric(filtered_data, "people_count", 1),
                        MetricsCalculator.past_n_days_metric(filtered_data, "total_gross_sum", 5),
                        MetricsCalculator.past_n_days_metric(filtered_data, "total_gross_sum", 2)]

        return PredictionMetrics(metrics_names=metrics_names, metrics=metrics)
