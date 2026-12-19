
import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types
from database import save_lead
# STEP 1: Connect to Gemini

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# STEP 2: Customer enquiry

customer_message = """
Hi, I'm Rahul from XYZ Stores.
We need an e-commerce website with payment integration.
Our budget is around 30000 rupees.
We are hoping to launch in six months.
"""

# STEP 3: Extract information using Gemini

prompt = f"""
Extract these details from the customer enquiry:

customer_name
company_name
service_required
budget_inr
timeline

Customer enquiry:
{customer_message}

Rules:
- Return JSON only.
- Use null if information is missing.
- Budget must be a number.
- Do not invent information.
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
    config=types.GenerateContentConfig(
        response_mime_type="application/json"
    )
)

lead = json.loads(response.text)

# STEP 4: Calculate lead score

def calculate_score(lead):

    score = 0
    reasons = []

    if "website" in lead["service_required"].lower():
        score += 40
        reasons.append("Service match: +40")

    if lead["budget_inr"] is not None and lead["budget_inr"] >= 80000:
        score += 30
        reasons.append("Budget meets requirement: +30")

    if lead["timeline"] and lead["timeline"].lower() in [
        "1 month", "2 weeks", "immediately"
    ]:
        score += 20
        reasons.append("Urgent timeline: +20")

    if lead["company_name"]:
        score += 10
        reasons.append("Company information: +10")

    return score, reasons


# STEP 5: Classify lead

def classify_lead(score):

    if score >= 70:
        return "Hot"

    elif score >= 40:
        return "Warm"

    else:
        return "Cold"


# STEP 6: Display final result

score, reasons = calculate_score(lead)

category = classify_lead(score)

print("\nLEADPILOT - AI ANALYSIS")
print("-----------------------")

print("Customer:", lead["customer_name"])
print("Company:", lead["company_name"])
print("Service:", lead["service_required"])
print("Budget:", lead["budget_inr"])
print("Timeline:", lead["timeline"])

print("\nLead Score:", score, "/ 100")
print("Lead Category:", category)

print("\nScoring Breakdown:")

for reason in reasons:
    print("-", reason)

# STEP 7: Generate personalized follow-up email

def generate_email(lead, category):

    prompt = f"""
    You are a professional business sales assistant.

    Write a personalized follow-up email to a potential customer.

    Customer name: {lead["customer_name"]}
    Company: {lead["company_name"]}
    Service required: {lead["service_required"]}
    Budget: {lead["budget_inr"]}
    Timeline: {lead["timeline"]}
    Lead category: {category}

    Instructions:
    1. Write a professional but friendly email.
    2. Mention the customer's specific business requirement.
    3. Show how the business can help.
    4. Suggest a discussion or discovery call.
    5. Keep the email concise.
    6. Do not invent services, prices or promises.
    7. Include a subject line.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


# STEP 8: Generate the email

email_draft = generate_email(lead, category)
save_lead(lead, score, category, email_draft)
print("\nPERSONALIZED FOLLOW-UP EMAIL")
print("----------------------------")
print(email_draft)
