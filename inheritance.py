class Patient:
    def __init__(self,name,gender,amount_to_pay):
        self.name = name
        self.gender = gender
        self.amount_to_pay = amount_to_pay
class Inpatient(Patient):
    def __init__(self,name,gender,amount_to_pay,days_admitted):
        super().__innit__(name, gender, amount_to_pay)
        self.days_admitted = days_admitted
patient1 = Patient('Alex','Male', 2000)
patient2 = Inpatient('Esther','Female', 2000,2)

class Guest:
    def __init__(self,name,gender,room_type,bill_amount):
        self.name = name
        self.gender = gender
        self.room_type = room_type
class regularguest(Guest):
    def __init__(self,name,gender,room_type,bill_amount):
        super().__innit__(self,name,gender,room_type,bill_amount)
class corporateguest(Guest):
    def __init__(self,name,gender,room_type,bill_amount):
        super().__innit__(self,name,gender,room_type,bill_amount)
class longstayguest(Guest):
    def __init__(self,name,gender,room_type,bill_amount):
        super().__innit__(self,name,gender,room_type,bill_amount)
