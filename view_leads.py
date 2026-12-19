from database import view_leads

view_leads()
def get_all_leads():
    connection = sqlite3.connect("leadpilot.db")

    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM leads ORDER BY id DESC")

    records = cursor.fetchall()

    leads = [dict(record) for record in records]

    connection.close()

    return leads