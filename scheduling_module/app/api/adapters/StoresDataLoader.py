from pandas import DataFrame

from scheduling_module import Utils


class StoresDataLoader:
    @staticmethod
    def load_file_data_into_stores(file_data: DataFrame) -> set[str]:
        """
        Adapt the file data into a set of stores id.
        :param:
            file_data: The file data that will be used to fill employees' preferences and restrictions.

        :return:
            set[str]: The stores mentioned in the file.
        """
        StoresDataLoader.all_columns_in_data_frame(file_data)

        stores_id = set()

        for _, row in file_data.iterrows():
            store_ids = row['store_ids']
            store_ids_list = Utils.employee_store_ids(store_ids)
            stores_id.update(store_ids_list)

        return stores_id

    @staticmethod
    def all_columns_in_data_frame(file_data: DataFrame) -> None:
        missing_columns = [col for col in ['store_ids'] if col not in file_data.columns]
        if missing_columns:
            raise ValueError(f"The file data is missing the following columns: {', '.join(missing_columns)}.")
