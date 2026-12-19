
import os
import streamlit as st
import requests
import pandas as pd

API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000"
).rstrip("/")


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="LeadPilot",
    page_icon="🚀",
    layout="wide"
)

if "lead_result" not in st.session_state:
    st.session_state.lead_result = None


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def format_budget(budget):
    if budget is None:
        return "Not provided"

    return f"₹{budget:,.0f}"


def display_category(category):

    if category == "Hot":
        st.success("Hot Lead — High priority follow-up")

    elif category == "Warm":
        st.warning("Warm Lead — Further discussion required")

    else:
        st.info("Cold Lead — Low priority follow-up")


def display_customer(lead, budget_key):

    col1, col2 = st.columns(2)

    with col1:

        st.write("**Customer Name**")
        st.write(lead.get("customer_name") or "Not provided")

        st.write("**Company Name**")
        st.write(lead.get("company_name") or "Not provided")

        st.write("**Service Required**")
        st.write(lead.get("service_required") or "Not provided")

    with col2:

        st.write("**Budget**")
        st.write(format_budget(lead.get(budget_key)))

        st.write("**Timeline**")
        st.write(lead.get("timeline") or "Not provided")


def update_email(lead_id, email):

    if len(email.strip()) < 10:
        st.error("Please enter a valid email draft.")
        return False

    try:

        response = requests.patch(
            f"{API_URL}/leads/{lead_id}",
            json={"email_draft": email.strip()},
            timeout=15
        )

        if response.status_code == 200:

            result = st.session_state.lead_result

            if result and result.get("lead_id") == lead_id:
                result["email_draft"] = email.strip()

            st.success("Email draft updated successfully!")
            return True

        st.error(f"Update failed: {response.status_code}")

    except requests.exceptions.Timeout:

        st.error("Request timed out. Check the saved draft before retrying.")

    except requests.exceptions.RequestException:

        st.error("Unable to connect to the backend.")

    return False


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🚀 LeadPilot")

    st.caption("AI-Powered Sales Intelligence")

    st.divider()

    st.subheader("Workspace")

    page = st.radio(
        "Navigation",
        ["New Lead", "Saved Leads"],
        label_visibility="collapsed"
    )

    st.divider()

    st.subheader("Technology Stack")

    st.write("Google Gemini AI")
    st.write("FastAPI")
    st.write("SQLite")
    st.write("Streamlit")

    st.divider()

    st.caption("LeadPilot v1.0")
    st.caption("AI Business Workflow Automation")


# ==========================================
# PAGE 1: NEW LEAD
# ==========================================

if page == "New Lead":

    st.title("Lead Qualification")

    st.caption(
        "Transform customer enquiries into actionable "
        "business opportunities."
    )

    st.divider()

    st.header("New Customer Enquiry")

    with st.form("lead_form"):

        customer_message = st.text_area(
            "Customer Enquiry",
            placeholder=(
                "Example: Hi, I am Priya from ABC Retail. "
                "We need a website with a budget of "
                "100000 rupees within 1 month."
            ),
            height=180,
            max_chars=2000
        )

        submitted = st.form_submit_button(
            "Analyze Lead",
            type="primary",
            use_container_width=True
        )

    if submitted:

        st.session_state.lead_result = None

        if len(customer_message.strip()) < 10:

            st.error("Please enter a valid customer enquiry.")

        else:

            with st.spinner("AI is analyzing the customer enquiry..."):

                try:

                    response = requests.post(
                        f"{API_URL}/leads",
                        json={
                            "message": customer_message.strip()
                        },
                        timeout=60
                    )

                    if response.status_code == 201:

                        st.session_state.lead_result = response.json()

                        st.success("Lead analyzed and saved successfully!")

                    else:

                        st.error(
                            f"Analysis failed: {response.status_code}"
                        )

                except requests.exceptions.Timeout:

                    st.error(
                        "Request timed out. "
                        "Check Saved Leads before retrying."
                    )

                except requests.exceptions.ConnectionError:

                    st.error(
                        "Cannot connect to FastAPI. "
                        "Make sure the backend is running."
                    )

                except requests.exceptions.RequestException as e:

                    st.error(f"Request error: {e}")


    # ==========================================
    # ANALYSIS RESULTS
    # ==========================================

    if st.session_state.lead_result is not None:

        result = st.session_state.lead_result

        lead = result["lead"]
        score = result["score"]
        category = result["category"]
        lead_id = result.get("lead_id")

        st.divider()

        st.header("Customer Information")

        st.caption(f"Lead ID: {lead_id}")

        display_customer(lead, "budget_inr")

        st.divider()

        st.header("Lead Qualification Analysis")

        col1, col2 = st.columns(2)

        col1.metric(
            "Lead Score",
            f"{score}/100"
        )

        col2.metric(
            "Lead Category",
            category
        )

        st.progress(score / 100)

        display_category(category)

        st.subheader("Scoring Breakdown")

        reasons = result.get("reasons", [])

        if reasons:

            for reason in reasons:
                st.write(f"✓ {reason}")

        else:

            st.info("No scoring criteria matched.")


        # ==========================================
        # AI EMAIL EDITOR
        # ==========================================

        st.divider()

        st.header("AI-Generated Email Draft")

        st.caption(
            "Review and personalize the email before contacting the customer."
        )

        revised_email = st.text_area(
            "Email Draft",
            value=result.get("email_draft") or "",
            height=300,
            max_chars=5000,
            key=f"email_editor_{lead_id}"
        )

        if st.button(
            "Save Revised Email",
            type="primary"
        ):

            if lead_id is None:

                st.error("Lead ID is unavailable.")

            else:

                if update_email(lead_id, revised_email):

                    st.session_state.pop(
                        f"saved_email_{lead_id}",
                        None
                    )


# ==========================================
# PAGE 2: SAVED LEADS
# ==========================================

elif page == "Saved Leads":

    st.title("Lead Intelligence Dashboard")

    st.caption(
        "Monitor, analyze and manage your business opportunities."
    )

    if st.session_state.pop("delete_success", False):
        st.success("Lead deleted successfully!")

    st.divider()

    try:

        response = requests.get(
            f"{API_URL}/leads",
            timeout=15
        )

        if response.status_code != 200:

            st.error(
                f"Unable to retrieve leads: {response.status_code}"
            )

        else:

            leads = response.json().get("leads", [])

            total = len(leads)

            hot = sum(
                1 for lead in leads
                if lead["lead_category"] == "Hot"
            )

            warm = sum(
                1 for lead in leads
                if lead["lead_category"] == "Warm"
            )

            cold = sum(
                1 for lead in leads
                if lead["lead_category"] == "Cold"
            )

            average_score = (
                sum(lead["lead_score"] for lead in leads) / total
                if total else 0
            )

            hot_percentage = (
                hot / total * 100
                if total else 0
            )


            # ==========================================
            # DASHBOARD KPIs
            # ==========================================

            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Total Leads", total)
            col2.metric("Hot Leads", hot)
            col3.metric("Warm Leads", warm)
            col4.metric("Cold Leads", cold)

            col5, col6 = st.columns(2)

            col5.metric(
                "Average Lead Score",
                f"{average_score:.1f}/100"
            )

            col6.metric(
                "Hot Lead Percentage",
                f"{hot_percentage:.1f}%"
            )

            st.divider()


            if not leads:

                st.info("No saved leads found.")

            else:


                # ==========================================
                # DASHBOARD CHART
                # ==========================================

                st.subheader("Lead Distribution")

                chart_data = pd.DataFrame({
                    "Category": ["Hot", "Warm", "Cold"],
                    "Number of Leads": [hot, warm, cold]
                })

                st.bar_chart(
                  chart_data.set_index("Category"),
                  height=280
               )

                st.divider()


                # ==========================================
                # SEARCH AND FILTER
                # ==========================================

                st.subheader("Customer Pipeline")

                search_col, filter_col = st.columns([2, 1])

                with search_col:

                    search_query = st.text_input(
                        "Search Customers",
                        placeholder="Search name, company or service..."
                    )

                with filter_col:

                    category_filter = st.selectbox(
                        "Lead Category",
                        ["All", "Hot", "Warm", "Cold"]
                    )

                filtered_leads = leads

                if category_filter != "All":

                    filtered_leads = [
                        lead for lead in filtered_leads
                        if lead["lead_category"] == category_filter
                    ]

                if search_query.strip():

                    query = search_query.strip().lower()

                    filtered_leads = [
                        lead for lead in filtered_leads
                        if (
                            query in (
                                lead.get("customer_name") or ""
                            ).lower()
                            or query in (
                                lead.get("company_name") or ""
                            ).lower()
                            or query in (
                                lead.get("service_required") or ""
                            ).lower()
                        )
                    ]

                st.caption(
                    f"Showing {len(filtered_leads)} of {total} leads"
                )


                # ==========================================
                # CUSTOMER TABLE
                # ==========================================

                if filtered_leads:

                    df = pd.DataFrame(filtered_leads)

                    table_columns = [
                        "id",
                        "customer_name",
                        "company_name",
                        "service_required",
                        "budget",
                        "timeline",
                        "lead_score",
                        "lead_category"
                    ]

                    st.dataframe(
                        df[table_columns],
                        hide_index=True,
                        use_container_width=True,
                        column_config={
                            "id": "Lead ID",
                            "customer_name": "Customer",
                            "company_name": "Company",
                            "service_required": "Service",
                            "budget": st.column_config.NumberColumn(
                                "Budget (INR)",
                                format="₹%d"
                            ),
                            "timeline": "Timeline",
                            "lead_score": st.column_config.ProgressColumn(
                                "Lead Score",
                                min_value=0,
                                max_value=100,
                                format="%d"
                            ),
                            "lead_category": "Category"
                        }
                    )

                    st.divider()


                    # ==========================================
                    # INDIVIDUAL LEAD MANAGEMENT
                    # ==========================================

                    st.header("Manage Individual Lead")

                    lead_options = {
                        lead["id"]: (
                            f'{lead["id"]} - '
                            f'{lead["customer_name"] or "Unknown"} - '
                            f'{lead["lead_category"]}'
                        )
                        for lead in filtered_leads
                    }

                    selected_id = st.selectbox(
                        "Select a Customer",
                        options=list(lead_options.keys()),
                        format_func=lambda x: lead_options[x]
                    )

                    selected_lead = next(
                        lead for lead in filtered_leads
                        if lead["id"] == selected_id
                    )

                    display_customer(
                        selected_lead,
                        "budget"
                    )

                    col1, col2 = st.columns(2)

                    col1.metric(
                        "Lead Score",
                        f'{selected_lead["lead_score"]}/100'
                    )

                    col2.metric(
                        "Lead Category",
                        selected_lead["lead_category"]
                    )

                    st.progress(
                        selected_lead["lead_score"] / 100
                    )

                    display_category(
                        selected_lead["lead_category"]
                    )


                    # ==========================================
                    # SAVED EMAIL EDITOR
                    # ==========================================

                    st.divider()

                    st.subheader("Saved Email Draft")

                    saved_email = st.text_area(
                        "Review or edit the saved email",
                        value=selected_lead.get("email_draft") or "",
                        height=300,
                        max_chars=5000,
                        key=f"saved_email_{selected_id}"
                    )

                    if st.button(
                        "Update Saved Email",
                        type="primary"
                    ):

                        if update_email(selected_id, saved_email):

                            st.session_state.pop(
                                f"email_editor_{selected_id}",
                                None
                            )


                    # ==========================================
                    # DELETE LEAD
                    # ==========================================

                    st.divider()

                    with st.expander("Delete Lead"):

                        st.warning(
                            "This action permanently deletes "
                            "the selected customer record."
                        )

                        confirm_delete = st.checkbox(
                            "I confirm permanent deletion.",
                            key=f"confirm_delete_{selected_id}"
                        )

                        if st.button(
                            "Delete Lead",
                            disabled=not confirm_delete
                        ):

                            delete_response = requests.delete(
                                f"{API_URL}/leads/{selected_id}",
                                timeout=15
                            )

                            if delete_response.status_code in [200, 204]:

                                result = st.session_state.lead_result

                                if (
                                    result
                                    and result.get("lead_id") == selected_id
                                ):

                                    st.session_state.lead_result = None

                                st.session_state["delete_success"] = True

                                st.rerun()

                            else:

                                st.error(
                                    f"Deletion failed: "
                                    f"{delete_response.status_code}"
                                )

                else:

                    st.info(
                        "No leads match your search or selected category."
                    )

    except requests.exceptions.Timeout:

        st.error(
            "Request timed out. Refresh the dashboard "
            "to check whether the operation succeeded."
        )

    except requests.exceptions.RequestException:

        st.error(
            "Unable to connect to the backend. "
            "Make sure FastAPI is running."
        )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "LeadPilot v1.0 | AI-Powered Business Workflow "
    "& Lead Qualification System"
)
