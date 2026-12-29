



from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Optional
from datetime import datetime




app = FastAPI(title="CENIVIEW Cancer Prediction API")




# SCHEMAS

class Patient(BaseModel):
    
    name: str
    age: int
    gender: str

class Scan(BaseModel):
    patient_id: int
    disease_target: str
    image_url: str
    
class PredictionRequest(BaseModel):
    scan_id: int
    
class DoctorReview(BaseModel):
    doctor_id: int
    verdict: str
    notes: Optional[str] = None
    

patients_db = {}
scans_db = {}
predictions_db = {}

doctors_db = {
    1: {"id": 1,  "name": "Dr. Ade", "specialty": "Oncology"},
    2: {"id": 2, "name": "Dr. Chika", "specialty": "Radiology"},
    
}

disease_info = {
    
    "breast_cancer": {"description": "Cancer forming in breast tissue"},
    "lung_cancer": {"description": "Cancer forming in the lungs"},
    
}


patient_counter = 1
scan_counter = 1
prediction_counter = 1




@app.get("/")
def home():
    
    return {"message": "CENIVIEW Cancer Prediction API is running"}


@app.get("/patients")
def get_all_patients():
    
    return list(patients_db.values())



@app.get("/patient/{patient_id}")
def get_patient(patient_id: int):
    
    
    if patient_id not in patients_db:
        raise HTTPException(status_code=404, detail="Patient not found")
    
    else:
        return patients_db[patient_id]
    
@app.post("/patient")
def create_patient(patient: Patient):
    
    global patient_counter
    new_patient = patient.dict()
    new_patient["id"] = patient_counter
    patients_db[patient_counter] = new_patient
    patient_counter += 1
    return new_patient



@app.put("/patient/{patient_id}")
def update_patient(patient_id: int, patient: Patient):
    if patient_id not in patients_db:
        raise HTTPException(status_code=404, detail="Patient not Found")
    
    updated = patient.dict()
    
    updated["id"] = patient_id
    
    patients_db[patient_id] = updated
    
    return updated
