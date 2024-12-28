import requests

from scheduling_module.domain.Configuration import Configuration

class SITPResponse:
    def __init__(self, store_id: str, day: str, slot: int, transacted_items: int):
        self.store_id = store_id
        self.day = day
        self.slot = slot
        self.transacted_items = transacted_items

class SITPClient:
    @staticmethod
    def get_week_prediction(year: int, week: int) -> list[SITPResponse]:
        """
        Fetch predicts data from the external system.
        :return: The response data from the external system.
        """
        try:
            request_body = {
                "year": year,
                "week": week
            }

            response = requests.post(f"{Configuration.MACHINE_LEARNING_MODULE_URL}/predict-week", json=request_body)

            if response.status_code == 200:
                prediction_data = response.json()
                # Unpack item dictionary as a keyword argument to the constructor
                return [SITPResponse(**item) for item in prediction_data]
            else:
                raise Exception(f"External system error: {response.status_code}, {response.text}")

        except requests.exceptions.RequestException as e:
            raise Exception(f"Error connecting to the external service: {str(e)}")
