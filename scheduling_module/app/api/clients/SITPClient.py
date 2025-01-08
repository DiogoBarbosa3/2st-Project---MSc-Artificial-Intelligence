import requests
from pydantic import BaseModel, conint

from scheduling_module import Utils
from scheduling_module.domain.Configuration import Configuration

class SITPResponse(BaseModel):
    store_id: str
    weekday: conint(ge=0, le=6)
    slot: conint(ge=0, le=3)
    predicted_items: conint(ge=0)

class SITPClient:
    @staticmethod
    def get_week_prediction(year: int, week: int, stores_id: set[str]) -> list[SITPResponse]:
        """
        Fetch predicts data from the external system.
        :return: The response data from the external system.
        """
        try:
            request_body = {
                "year": year,
                "week": week,
                "stores": list(stores_id)
            }

            machine_learning_url = SITPClient.machine_learning_url()

            response = requests.post(f"{machine_learning_url}/stores/predict-week", json=request_body)

            if response.status_code == 200:
                prediction_data = response.json()
                return SITPClient.assemble_response(prediction_data, year, week)
            else:
                raise Exception(f"External system error: {response.status_code}, {response.text}")

        except requests.exceptions.RequestException as e:
            raise Exception(f"Error connecting to the external service: {str(e)}")

    @staticmethod
    def assemble_response(prediction_data: dict, year: int, week: int) -> list[SITPResponse]:
        weekday_by_date = Utils.get_week_dates_with_weekdays(year, week)

        result = []

        for item in prediction_data['predictions']:
            predicted_items = item['predicted_items'] if item['predicted_items'] is not None else Configuration.FAILED_PREDICTION_ITEMS_NUMBER

            sitp_response = SITPResponse(
                store_id=str(item['store_id']),
                weekday=weekday_by_date[item['day']],
                slot=item['slot'] - 1,
                predicted_items=predicted_items
            )

            result.append(sitp_response)

        return result

    @staticmethod
    def machine_learning_url() -> str:
        configuration = Configuration()
        configuration.load_config()
        return configuration.MACHINE_LEARNING_MODULE_URL
