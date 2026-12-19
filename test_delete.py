
import sqlite3
from database import delete_lead

# Connect to the database
connection = sqlite3.connect("leadpilot.db")
cursor = connection.cursor()

# Create a temporary test lead
cursor.execute("""
INSERT INTO leads (
    customer_name,
    company_name,
    service_required,
    budget,
    timeline,
    lead_score,
    lead_category,
    email_draft
)
VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", (
    "Test Customer",
    "Test Company",
    "Website",
    10000,
    "3 months",
    40,
    "Warm",
    "This is a test email."
))

connection.commit()

# Get the ID of the newly inserted lead
test_lead_id = cursor.lastrowid
connection.close()

print("Temporary lead created with ID:", test_lead_id)

# Delete only the temporary lead
delete_lead(test_lead_id)
