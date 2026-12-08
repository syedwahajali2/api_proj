from pydantic import BaseModel, ValidationError


class Appointment(BaseModel):
    patient_name: str
    treatment: str
    day: str


ok = Appointment(patient_name="Ali", treatment="scaling", day="Kal")
print(ok)

try:
    Appointment(patient_name="Sara", treatment="filling")
except ValidationError as error:
    print(error)

try:
    Appointment(patient_name="Sara", treatment="filling", day=5)
except ValidationError as error:
    print(error)