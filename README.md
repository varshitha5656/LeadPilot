
# LeadPilot — AI-Powered Lead Qualification & Business Automation

LeadPilot is a full-stack AI application that automates customer enquiry processing, lead qualification, personalized email drafting and business lead management.

## Problem Statement

Businesses receive numerous unstructured customer enquiries. Manually extracting information, evaluating potential customers and drafting personalized follow-up emails can be repetitive and time-consuming.

LeadPilot automates this workflow using Large Language Models (LLMs), rule-based decision-making and REST APIs.

## Key Features

- AI-powered extraction of structured information from unstructured customer enquiries.
- Automated lead scoring on a scale of 0–100.
- Hot, Warm and Cold lead classification.
- Personalized AI-generated follow-up emails.
- Human-in-the-loop email review and editing.
- Persistent customer data storage using SQLite.
- Interactive lead analytics dashboard.
- Customer search and category filtering.
- RESTful CRUD operations.
- Input validation and exception handling.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Google Gemini | LLM-powered extraction and email generation |
| FastAPI | Backend REST API |
| Streamlit | Interactive frontend |
| SQLite | Database management |
| Pandas | Analytics and data visualization |
| Pydantic | Request validation |
| Uvicorn | ASGI server |

## System Architecture

```mermaid
flowchart TD
    A[Customer Enquiry] --> B[Streamlit Frontend]
    B --> C[FastAPI Backend]
    C --> D[Pydantic Validation]
    D --> E[Gemini Information Extraction]
    E --> F[Python Lead Scoring]
    F --> G[Lead Classification]
    G --> H[Gemini Email Generation]
    H --> I[SQLite Database]
    I --> J[API Response]
    J --> K[Lead Analytics Dashboard]
    K --> L[Human Review and Editing]
```

## Lead Scoring Logic

| Scoring Criteria | Points |
|---|---:|
| Website service requirement | 40 |
| Budget of INR 80,000 or above | 30 |
| Matching urgent timeline | 20 |
| Company information available | 10 |
| Maximum Score | 100 |

### Lead Classification

- Hot: 70–100
- Warm: 40–69
- Cold: 0–39

The scoring system uses configurable business assumptions implemented as deterministic Python rules rather than relying entirely on LLM-generated decisions.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | API welcome endpoint |
| POST | /leads | Analyze and create a lead |
| GET | /leads | Retrieve all saved leads |
| GET | /leads/{lead_id} | Retrieve an individual lead |
| PATCH | /leads/{lead_id} | Update email draft |
| DELETE | /leads/{lead_id} | Delete a lead |

## Project Structure

```text
LeadPilot/
├── .streamlit/
│   └── config.toml
├── ai_service.py
├── app.py
├── database.py
├── frontend.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

Clone this repository using GitHub's Code button and navigate to the project directory.

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the project directory.

```env
GEMINI_API_KEY=your_api_key_here
```

Obtain your own Gemini API key from Google AI Studio.

### 4. Start the backend

```bash
python -m uvicorn app:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

### 5. Start the frontend

Open a separate terminal and run:

```bash
python -m streamlit run frontend.py
```

Application:

http://localhost:8501

## Example Use Case

Customer enquiry:

"Hi, I am Priya from ABC Retail. We need a website with a budget of 100000 rupees within 1 month."

Expected qualification result:

- Customer: Priya
- Company: ABC Retail
- Service: Website development
- Budget: INR 100,000
- Timeline: 1 month
- Lead Score: 100/100
- Classification: Hot

The application also generates a personalized follow-up email draft for human review.

## AI Engineering Concepts

- LLM API integration
- Prompt engineering
- Structured JSON extraction
- Hybrid AI and rule-based decision-making
- Human-in-the-loop workflows
- Business process automation
- REST API integration
- Environment variable management
- Persistent data storage

## Current Status

Functional local prototype with an integrated frontend, backend, AI workflow and database.

## Future Enhancements

- Cloud deployment
- User authentication and authorization
- Enhanced structured output validation
- Automated testing
- CRM integration
- Automated email delivery with user approval
- Production-grade database integration

## Author

Varshitha Reddy

Developed as an AI Application Development capstone project.
