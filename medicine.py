class Medicine:
    def __init__(self, medicine_id, name, unit_price, quantity, status):
        self.medicine_id = medicine_id
        self.name = name
        self.unit_price = float(unit_price)
        self.quantity = int(quantity)
        self.status = status

    def get_availability(self):
        if self.status == "Discontinued":
            return "Discontinued"
        elif self.quantity > 0:
            return "Available"
        else:
            return "Out of stock"

    def display_information(self):
        print(f"""
        Medicine Information
        --------------------
        ID: {self.medicine_id}
        Name: {self.name}
        Unit price: NGN {self.unit_price:,.2f}
        Stock: {self.quantity}
        Availability: {self.get_availability()}
        """)