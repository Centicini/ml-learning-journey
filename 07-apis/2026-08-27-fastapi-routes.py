

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

from typing import Optional

import inspect

app = FastAPI(title="Ceniview NTD Diagnostic API",
              description="Learning API for an AI-assisted NTD diagnostic platform",
              version="1.0.0")




# PYDANTIC SCHEMAS

# Because this is a Pydantic model, FastAPI will validate
# the request body before our function receives the data.
class UserCreate(BaseModel):
    name: str
    email: str
    role: str
    
    
# This schema describes the data required when creating
# an anonymous diagnostic case.
class CaseCreate(BaseModel):
    image_type: str
    consent_given: bool
    location: Optional[str] = None
    

# This Schema describes the data required to request
#an AI analysis

class AnalysisRequest(BaseModel):
    
    case_id: int
    image_type: str

# This Schema describe data for updating a case.

class CaseUpdate(BaseModel):
    clinical_note: str
    action: str
    

# HOME

@app.get("/")
def home():
    
    return {
        "message": "Welcome to Ceniview NTD Diagnostic API"
    }
    

# Health Check

@app.get("/health")
def health_check():
    return {
    "status": "healthy",
    "service": "CeniView API"
        
        }

@app.get("/diseases")
def get_diseases():
    
    return {
        "diseases": [
            "Buruli ulcer",
            "Leprosy",
            "Yaws",
            "Cutaneous leishmaniasis",
            "Onchocerciasis"
        ]
    }
# GET ONE DISEASE

@app.get("diseases/{disease_id}")
def get_disease(disease_id: int):
    
    return {
        "disease_id": disease_id,
        "message": "Disease information"
    }
# Search Diseases
@app.get("/diseases/search")
def search_diseases(
    name: str,
    category: Optional[str] = None
):
    
    return {
        "search_name": name,
        "category": category
    }
    


# REGISTER USER


@app.post("/users")
def create_user(user: UserCreate):
    
    return {
        
        "message": "User created successfully",
        "user": user
    }
    


# GET USER


@app.get("/users/{user_id}")
def get_user(user_id: int):
    
    return {
        
        "user_id": user_id,
        "message": "User information"
    }
    
# CREATE AN ANONYMOUS CASE


@app.post("/cases")
def create_case(case: CaseCreate):
    
    if not case.consent_given:
        raise HTTPException(
            status_code=400,
            detail="Research consent must be confirmed"
        )
        
    
    return {
        "message": "Anonymous case created",
        "case": case
    }
    


# GET A CASE

@app.put("/cases/{case_id}")
def update_case(
    case_id: int,
    case: CaseUpdate
):
    return {
        "message": "Case updated",
        "case_id": case_id,
        "updated_data": case
    }

# DELETE A CASE

@app.delete("/cases/{case_id}")

def delete_case(case_id: int):
    
    return {
        "message": "Case deleted",
        "case_id": case_id
    }
    
    

# REQUEST AI ANALYSIS

@app.post("/analyze")
def analyze_case(request: AnalysisRequest):
    
    if request.image_type == "skin":
        model = "CeniView-Derm"
        
    elif request.image_type == "microscope":
        model = "CeniView-Micro"
    
    else:
        raise HTTPException(
            status_code=400,
            detail="image_type must be skin or microscope"
        )
        
        return {
            
            "case_id": request.case_id,
            "model_used": model,
            "prediction": "Buruli ulcer",
            "confidence": 0.92,
            "guidance": "Refer",
            "explanation": "Lesion region identified by the model"
        }

# GET ANALYSIS RESULT
@app.get("/results/{case_id}")
def get_result(case_id: int):
    
    return {
        "case_id": case_id,
        "prediction": "Buruli ulcer",
        "confidence": 0.92,
        "guidance": "Refer"
    }
    
    
# RESEARCH ANALYTICS

@app.get("/research/analytics")
def research_analytics(
    disease: Optional[str] = None,
    region: Optional[str] = None,
    limit: int = Query(default=10, ge=1, le=100)
):
    
    return {
        "disease": disease,
        "region": region,
        "limit": limit,
        "message": "Aggregated research analytics"
    }
    

# MODEL INFORMATION

@app.get("/models/{model_id}")
def get_model(model_id: int):
    
    return {
        "model_id": model_id,
        "model_name": "CeniView-Derm",
        "version": "1.0",
        "purpose": "Skin-based NTD image classification"
    }
