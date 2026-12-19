from database import (
    save_lead,
    get_all_leads,
    get_lead_by_id,
    update_email_draft
)

revised_email = """
Hi Rahul,

Thank you for sharing your requirements.
We would like to discuss the project scope and
evaluate the feasibility of your budget and timeline.

Would you be available for a discovery call?

Best regards,
LeadPilot Team
"""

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