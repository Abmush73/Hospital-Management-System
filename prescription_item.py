class PrescriptionItem:
    def __init__(self, item_id, consultation_id, medicine_id, medicine_name, quantity, unit_price, dosage, status, patient_name=None):
        self.item_id = item_id
        self.consultation_id = consultation_id
        self.medicine_id = medicine_id
        self.medicine_name = medicine_name
        self.quantity = int(quantity)
        self.unit_price = float(unit_price)
        self.dosage = dosage
        self.status = status
        self.patient_name = patient_name
    def get_total_cost(self):
        return round(self.quantity * self.unit_price, 2)

    def display_information(self):
        print(f"""
    Prescription Item
    -----------------
    Item ID: {self.item_id}
    Patient: {self.patient_name if self.patient_name else "-"}
    Consultation: {self.consultation_id}
    Medicine: {self.medicine_name} ({self.medicine_id})
    Quantity: {self.quantity}
    Unit price: NGN {self.unit_price:,.2f}
    Total: NGN {self.get_total_cost():,.2f}
    Dosage: {self.dosage}
    Status: {self.status}
    """)