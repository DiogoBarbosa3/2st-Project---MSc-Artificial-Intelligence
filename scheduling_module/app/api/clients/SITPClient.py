import requests

from scheduling_module import Utils
from scheduling_module.domain.Configuration import Configuration

class SITPResponse:
    def __init__(self, store_id: str, weekday: int, slot: int, transacted_items: int):
        self.store_id = store_id
        self.weekday = weekday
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
                return SITPClient.assemble_response(prediction_data, year, week)
            else:
                raise Exception(f"External system error: {response.status_code}, {response.text}")

        except requests.exceptions.RequestException as e:
            raise Exception(f"Error connecting to the external service: {str(e)}")

    @staticmethod
    def assemble_response(prediction_data: any, year: int, week: int) -> list[SITPResponse]:
        weekday_by_date = Utils.get_week_dates_with_weekdays(year, week)

        result = []

        for item in prediction_data:
            sitp_response = SITPResponse(
                item.store_id,
                weekday_by_date[item.weekday],
                item.slot,
                item.transacted_items
            )

            result.append(sitp_response)

        return result
