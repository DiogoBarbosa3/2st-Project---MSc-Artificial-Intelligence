from pandas import DataFrame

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
        if not StoresDataLoader.all_columns_in_data_frame(file_data):
            raise ValueError('The file data does not contain all required columns.')

        stores_id = set()

        for _, row in file_data.iterrows():
            store_ids = row['store_ids']
            store_ids_list = StoresDataLoader.employee_store_ids(store_ids)
            stores_id.update(store_ids_list)

        return stores_id

    @staticmethod
    def all_columns_in_data_frame(file_data: DataFrame) -> bool:
        return 'store_ids' in file_data.columns

    @staticmethod
    def employee_store_ids(store_ids: str) -> list[str]:
        return store_ids.strip().split(',')
