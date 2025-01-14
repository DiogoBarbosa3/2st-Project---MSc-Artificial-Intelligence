from enum import Enum

class EPredictionMetricsStrategy(Enum):
    """
    Enum class for prediction metrics strategy
    """
    FIVE_FEATURES = 5
    TEN_FEATURES = 10
    FIFTEEN_FEATURES = 15