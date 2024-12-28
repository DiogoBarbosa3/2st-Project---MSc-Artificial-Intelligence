from scheduling_module import Utils
from scheduling_module.app.api.clients.SITPClient import SITPResponse
from scheduling_module.domain.StoresIdealEmployeeNumber import StoresIdealEmployeeNumber


class SIPTtoStoresIdealEmployeeNumber:
    @classmethod
    def convert_sitp_to_ideal_employee_number(cls, sitp_response: list[SITPResponse]) -> StoresIdealEmployeeNumber:
        """
        Converts a SITP response to an ideal employee number.
        :param sitp_response: The response to process into an ideal employee number.
        :return: The ideal employee number.
        """
        result = StoresIdealEmployeeNumber()

        for sitp in sitp_response:
            key = Utils.assemble_store_slot_identifier(sitp.store_id, sitp.weekday, sitp.slot)
            result.add_value(key, sitp.transacted_items)

        return result
