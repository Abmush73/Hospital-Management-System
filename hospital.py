import database
import auth

class Hospital:
    def __init__(self):
        database.create_tables()

    # ------ patients -------
    def register_patient(self, name, age, gender, phone_number, address):
        patient = database.register_patient(name, age, gender, phone_number, address)
        return patient

    def view_patients(self):
        registered_patients = database.get_all_patients()
        return registered_patients

    def search_patient(self, patient_id):
        check = database.search_patient(patient_id)
        return check

    def update_patient(self, patient_id, new_name, new_age, new_gender, new_phone_number, new_address):
        update = database.update_patient(patient_id, new_name, new_age, new_gender, new_phone_number, new_address)
        return update
        
    def delete_patient(self, patient_id):
        delete = database.delete_patient(patient_id)
        return delete

    def clear_all_patients(self):
        clear = database.clear_all_patients()
        return clear

    # ------- doctors ------
    def register_doctor(self, name, specialization, department, phone_number, email):
        doctor = database.register_doctor(name, specialization, department, phone_number, email)
        return doctor

    def get_all_doctors(self):
        registered_doctors = database.get_all_doctors()
        return registered_doctors

    def search_doctor(self, doctor_id):
        check = database.search_doctor(doctor_id)
        return check

    def update_doctor(self, doctor_id, new_name, new_specialization, new_department, new_phone_number, new_email):
        update = database.update_doctor(doctor_id, new_name, new_specialization, new_department, new_phone_number, new_email)
        return update

    def delete_doctor(self, doctor_id):
        delete = database.delete_doctor(doctor_id)
        return delete

    # ------ appointments -----
    def book_appointment(self, patient_id, doctor_id, appointment_date, appointment_time):
        appointment = database.book_appointment(patient_id, doctor_id, appointment_date, appointment_time)
        return appointment

    def get_all_appointments(self):
        appointments = database.get_all_appointments()
        return appointments

    def get_doctor_appointments(self, doctor_id):
        appointments = database.get_doctor_appointments(doctor_id)
        return appointments

    def search_appointment(self, appointment_id):
        check = database.search_appointment(appointment_id)
        return check

    def cancel_appointment(self, appointment_id):
        cancel = database.cancel_appointment(appointment_id)
        return cancel

    def complete_appointment(self, appointment_id, diagnosis, notes, items=None):
        consultation = database.complete_appointment(appointment_id, diagnosis, notes, items)
        return consultation

    def get_consultation_items(self, consultation_id):
        items = database.get_consultation_items(consultation_id)
        return items
    
    # ------- billing --------
    def appointment_has_bill(self, appointment_id):
        check = database.appointment_has_bill(appointment_id)
        return check

    def generate_bill(self, appointment_id, consultation_fee, medication_cost):
        bill = database.generate_bill(appointment_id, consultation_fee, medication_cost)
        return bill

    def get_all_bills(self):
        bills = database.get_all_bills()
        return bills

    def search_bill(self, bill_id):
        check = database.search_bill(bill_id)
        return check

    def pay_bill(self, bill_id):
        pay = database.pay_bill(bill_id)
        return pay

    # ---------- users ----------
    def has_users(self):
        if database.count_users() > 0:
            return True
        else:
            return False

    def create_user(self, username, password, role, doctor_id, security_question=None, security_answer=None):
        password_hash = auth.hash_password(password)
        answer_hash = None
        if security_answer:
            answer_hash = auth.hash_answer(security_answer)
        user = database.create_user(username, password_hash, role, doctor_id, security_question, answer_hash)
        return user

    def get_all_users(self):
        users = database.get_all_users()
        return users

    def search_user(self, username):
        check = database.search_user(username)
        return check

    def delete_user(self, username):
        delete = database.delete_user(username)
        return delete

    def set_security_question(self, username, security_question, security_answer):
        answer_hash = auth.hash_answer(security_answer)
        update = database.set_security_question(username, security_question, answer_hash)
        return update

    def get_security_question(self, username):
        info = database.get_security_info(username)
        if info is None:
            return None
        return info[0]

    def verify_security_answer(self, username, answer):
        info = database.get_security_info(username)
        if info is None or info[1] is None:
            return False
        return auth.verify_answer(answer, info[1])

    def reset_password(self, username, new_password):
        password_hash = auth.hash_password(new_password)
        update = database.update_password(username, password_hash)
        return update

        # ---------- medicines ----------
    def add_medicine(self, name, unit_price, quantity):
        medicine = database.add_medicine(name, unit_price, quantity)
        return medicine

    def get_all_medicines(self):
        medicines = database.get_all_medicines()
        return medicines

    def get_available_medicines(self):
        medicines = database.get_available_medicines()
        return medicines

    def search_medicine(self, medicine_id):
        check = database.search_medicine(medicine_id)
        return check

    def update_medicine_price(self, medicine_id, new_price):
        update = database.update_medicine_price(medicine_id, new_price)
        return update

    def restock_medicine(self, medicine_id, amount):
        restock = database.restock_medicine(medicine_id, amount)
        return restock

    def discontinue_medicine(self, medicine_id):
        discontinue = database.discontinue_medicine(medicine_id)
        return discontinue

    def activate_medicine(self, medicine_id):
        activate = database.activate_medicine(medicine_id)
        return activate

        # ---------- pharmacy ----------
    def get_pending_items(self):
        items = database.get_pending_items()
        return items

    def search_item(self, item_id):
        check = database.search_item(item_id)
        return check

    def dispense_item(self, item_id):
        dispense = database.dispense_item(item_id)
        return dispense

    def get_medication_cost(self, appointment_id):
        cost = database.get_medication_cost(appointment_id)
        return cost

    def count_pending_items(self, appointment_id):
        count = database.count_pending_items(appointment_id)
        return count