
import sqlite3


# 1. Create database and table
connection = sqlite3.connect("leadpilot.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS leads (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT,
    company_name TEXT,
    service_required TEXT,
    budget INTEGER,
    timeline TEXT,
    lead_score INTEGER,
    lead_category TEXT,
    email_draft TEXT
)
""")

connection.commit()
connection.close()

print("LeadPilot database initialized successfully!")


# 2. Save a new lead
def save_lead(lead, score, category, email_draft):

    connection = sqlite3.connect("leadpilot.db")
    cursor = connection.cursor()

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
        lead.get("customer_name"),
        lead.get("company_name"),
        lead.get("service_required"),
        lead.get("budget_inr"),
        lead.get("timeline"),
        score,
        category,
        email_draft
    ))

    lead_id = cursor.lastrowid

    connection.commit()
    connection.close()

    print("Lead saved successfully!")

    return lead_id


# 3. Retrieve all leads
def get_all_leads():

    connection = sqlite3.connect("leadpilot.db")
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM leads ORDER BY id DESC"
    )

    records = cursor.fetchall()

    leads = [dict(record) for record in records]

    connection.close()

    return leads


# 4. Retrieve an individual lead
def get_lead_by_id(lead_id):

    connection = sqlite3.connect("leadpilot.db")
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM leads WHERE id = ?",
        (lead_id,)
    )

    record = cursor.fetchone()

    connection.close()

    if record is None:
        return None

    return dict(record)


# 5. Update email draft
def update_email_draft(lead_id, revised_email):

    connection = sqlite3.connect("leadpilot.db")
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE leads
        SET email_draft = ?
        WHERE id = ?
    """, (revised_email, lead_id))

    updated = cursor.rowcount > 0

    connection.commit()
    connection.close()

    return updated


# 6. Delete a lead
def delete_lead(lead_id):

    connection = sqlite3.connect("leadpilot.db")
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM leads WHERE id = ?",
        (lead_id,)
    )

    deleted = cursor.rowcount > 0

    connection.commit()
    connection.close()

    return deleted


# 7. Display leads in terminal
def view_leads():

    leads = get_all_leads()

    if not leads:
        print("No leads found.")
        return

    for lead in leads:

        print("\n" + "=" * 40)
        print("LEAD DETAILS")
        print("=" * 40)

        print("Lead ID:", lead["id"])
        print("Customer:", lead["customer_name"])
        print("Company:", lead["company_name"])
        print("Service:", lead["service_required"])
        print("Budget:", lead["budget"])
        print("Timeline:", lead["timeline"])
        print("Score:", lead["lead_score"])
        print("Category:", lead["lead_category"])

        print("\nEMAIL DRAFT:")
        print(lead["email_draft"])
