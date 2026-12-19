
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, ConfigDict

from ai_service import process_lead

from database import (
    save_lead,
    get_all_leads,
    get_lead_by_id,
    update_email_draft,
    delete_lead
)


# 1. Initialize FastAPI

app = FastAPI(title="LeadPilot API")


# 2. Request validation models

class LeadRequest(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    message: str = Field(
        min_length=10,
        max_length=2000
    )


class EmailUpdate(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    email_draft: str = Field(
        min_length=10,
        max_length=5000
    )


# 3. Home endpoint

@app.post("/leads", status_code=201)
def create_lead(request: LeadRequest):

    result = process_lead(request.message)

    lead_id = save_lead(
        result["lead"],
        result["score"],
        result["category"],
        result["email_draft"]
    )

    return {
        "status": "Lead created successfully",
        "lead_id": lead_id,
        **result
    }


# 4. Create and save a new lead

@app.post("/leads", status_code=201)
def create_lead(request: LeadRequest):

    result = process_lead(request.message)

    save_lead(
        result["lead"],
        result["score"],
        result["category"],
        result["email_draft"]
    )

    return {
        "status": "Lead created successfully",
        **result
    }


# 5. Retrieve all saved leads

@app.get("/leads")
def read_leads():

    leads = get_all_leads()

    return {
        "total_leads": len(leads),
        "leads": leads
    }


# 6. Retrieve an individual lead

@app.get("/leads/{lead_id}")
def read_lead(lead_id: int):

    lead = get_lead_by_id(lead_id)

    if lead is None:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    return lead


# 7. Update an existing email draft

@app.patch("/leads/{lead_id}")
def update_lead(lead_id: int, request: EmailUpdate):

    updated = update_email_draft(
        lead_id,
        request.email_draft
    )

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    return {
        "status": "Email draft updated successfully",
        "lead_id": lead_id,
        "email_draft": request.email_draft
    }
@app.delete("/leads/{lead_id}")
def remove_lead(lead_id: int):

    deleted = delete_lead(lead_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Lead not found"
        )

    return {
        "status": "Lead deleted successfully",
        "lead_id": lead_id
    }