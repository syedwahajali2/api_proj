from dataclasses import dataclass


@dataclass
class Appointment:
    patient_name: str
    treatment: str
    day: str


a = Appointment("Ali", "scaling", "Kal")
print(a)
print(a.patient_name)

b = Appointment("Sara", "filling", 5)
print(b)