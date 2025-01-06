from scheduling_module import Utils
from scheduling_module.app.api.clients.EmployeesByItems import EmployeesByItems
from scheduling_module.app.api.clients.SITPClient import SITPResponse
from scheduling_module.domain.StoresIdealEmployeeNumber import StoresIdealEmployeeNumber


class SIPTtoStoresIdealEmployeeNumber:
    @staticmethod
    def convert_sitp_to_ideal_employee_number(sitp_response: list[SITPResponse]) -> StoresIdealEmployeeNumber:
        """
        Converts SITP response to an ideal employee number.
        :param sitp_response: The response to process into an ideal employee number.
        :return: The ideal employee number.
        """
        result = StoresIdealEmployeeNumber()

        for sitp in sitp_response:
            key = Utils.assemble_store_slot_identifier(sitp.store_id, sitp.weekday, sitp.slot)

            employees_ideal_number = SIPTtoStoresIdealEmployeeNumber.employee_number_by_transacted_items(sitp)

            result.add_value(key, employees_ideal_number)

        return result

    @staticmethod
    def employee_number_by_transacted_items(sitp_response: SITPResponse) -> int:
        return EmployeesByItems.get_employees_number_by_items_number(sitp_response.predicted_items)
