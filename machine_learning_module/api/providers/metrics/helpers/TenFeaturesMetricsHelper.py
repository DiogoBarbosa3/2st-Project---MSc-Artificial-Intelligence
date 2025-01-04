from machine_learning_module.api.providers.metrics.helpers.MetricsCalculator import MetricsCalculator


class TenFeaturesMetricsHelper:

    @staticmethod
    def calculate_metrics(filtered_data, slot):
        metrics = []

        # Metric 1: last_1d_avg_total_items_transacted
        metrics.append(MetricsCalculator.last_n_days_avg_metric(filtered_data, "total_items_transacted", 1))

        # Metric 2: last_30d_avg_total_gross_sum
        metrics.append(MetricsCalculator.last_n_days_avg_metric(filtered_data, "total_gross_sum", 30))

        # Metric 3: 6d_before_conversion_tax
        metrics.append(MetricsCalculator.past_n_days_metric(filtered_data, "conversion_tax", 6))

        # Metric 4: last_30d_avg_people_count
        metrics.append(MetricsCalculator.last_n_days_avg_metric(filtered_data, "people_count", 30))

        # Metric 5: 5d_before_total_gross_sum
        metrics.append(MetricsCalculator.past_n_days_metric(filtered_data, "total_gross_sum", 5))

        # Metric 6: last_1d_avg_total_gross_sum
        metrics.append(MetricsCalculator.last_n_days_avg_metric(filtered_data, "total_gross_sum", 1))

        # Metric 7: last_1d_avg_conversion_tax
        metrics.append(MetricsCalculator.last_n_days_avg_metric(filtered_data, "conversion_tax", 1))

        # Metric 8: last_14d_avg_total_gross_sum
        metrics.append(MetricsCalculator.last_n_days_avg_metric(filtered_data, "total_gross_sum", 14))

        # Metric 9: last_1d_avg_people_count
        metrics.append(MetricsCalculator.last_n_days_avg_metric(filtered_data, "people_count", 1))

        # Metric 10: 4d_before_conversion_tax
        metrics.append(MetricsCalculator.past_n_days_metric(filtered_data, "conversion_tax", 4))

        # Metric 11: slot (directly passed as input)
        metrics.append(slot)

        return metrics
