class StoreReportInformation:
    def __init__(self):
        self.store_slots_overfitting: int = 0
        self.store_slots_underfitting: int = 0
        self.store_slots_total: int = 0

    def increase_store_slots_overfitting(self):
        self.store_slots_overfitting += 1

    def increase_store_slots_underfitting(self):
        self.store_slots_underfitting += 1

    def set_store_slots_total(self, store_slots_total: int):
        self.store_slots_total = store_slots_total
