import streamlit as st

from db import get_connection, set_db_config
from queries import (
    get_agent_performance_for_year,
    get_agents_for_selection,
    get_available_properties,
    get_available_properties_for_selection,
    get_clients_for_selection,
    get_houses_available_for_rent,
    get_highest_priced_house_sale,
    get_highest_rent_house,
    get_properties_by_rent_filters,
    get_properties_sold_in_price_range,
    get_rental_report_for_office,
    get_sales_report_for_office,
    get_top_agent_2023,
    insert_rental,
    insert_sale,
)


st.set_page_config(page_title="Real Estate Office Demo", layout="wide")


def render_table(title: str, rows: list[dict], empty_text: str = "No records found.") -> None:
    st.subheader(title)
    if rows:
        st.dataframe(rows, use_container_width=True)
    else:
        st.info(empty_text)


def dashboard_page() -> None:
    st.title("Real Estate Office & Agents Interface")
    st.caption("Demo for CS21/CS22 using Streamlit + MySQL")

    col1, col2 = st.columns(2)
    with col1:
        available = get_available_properties()
        st.metric("Available Properties", len(available))
    with col2:
        top_agent = get_top_agent_2023()
        if top_agent:
            st.metric(
                "Top Agent (2023 Sales)",
                f"{top_agent[0]['first_name']} {top_agent[0]['last_name']}",
            )
        else:
            st.metric("Top Agent (2023 Sales)", "N/A")

    render_table("Available Properties Snapshot", get_available_properties(limit=10))


def mandatory_queries_page() -> None:
    st.title("Mandatory Queries (Project Requirement 4)")

    st.subheader("(a) Houses in city built later than 2023 and available for rent")
    render_table(
        "Result",
        get_houses_available_for_rent(city="Guwahati", min_year=2023),
        "No matching properties.",
    )

    st.subheader("(b) Houses costing between Rs.20,00,000 and Rs.60,00,000")
    render_table(
        "Result",
        get_properties_sold_in_price_range(2_000_000, 6_000_000),
        "No sold properties in this price band.",
    )

    st.subheader("(c) Houses for rent in G.S. Road with >=2 bedrooms and rent < Rs.15,000")
    locality = st.text_input("Locality", value="GS Road")
    city = st.text_input("City", value="Guwahati")
    max_rent = st.number_input("Max monthly rent", min_value=0.0, value=15000.0, step=1000.0)
    min_bedrooms = st.number_input("Min bedrooms", min_value=0, value=2, step=1)

    render_table(
        "Result",
        get_properties_by_rent_filters(locality, city, max_rent, min_bedrooms),
        "No properties matching these rental filters.",
    )


def office_reports_page() -> None:
    st.title("Real Estate Office Reports")
    st.caption("Requirement 5(b): reports for office usage")

    render_table(
        "Sales Report by Agent (sale date, property details, selling price)",
        get_sales_report_for_office(),
        "No sales report data found.",
    )

    render_table(
        "Rental Report by Agent (count, amount, area, activity dates)",
        get_rental_report_for_office(),
        "No rental report data found.",
    )


def analytics_page() -> None:
    st.title("Sales & Rentals Analytics")
    st.subheader("(d) Agent with maximum sold amount in 2023")
    render_table("Top Agent in 2023", get_top_agent_2023(), "No sales found in 2023.")

    st.subheader("(e) Average selling price and avg days on market per agent in 2018")
    render_table(
        "Agent Performance (2018)",
        get_agent_performance_for_year(2018),
        "No performance data found for 2018.",
    )

    st.subheader("(f) Most expensive sold house and highest-rent house")
    render_table("Highest Priced House Sale", get_highest_priced_house_sale())
    render_table("Highest House Rent", get_highest_rent_house())


def agent_actions_page() -> None:
    st.title("Agent Interface: Update Sold/Rented Properties")
    st.caption("Requirement 5(c): agents can update database when a property is sold or rented")

    available_properties = get_available_properties_for_selection()
    agents = get_agents_for_selection()
    clients = get_clients_for_selection()

    if not available_properties or not agents or not clients:
        st.warning("Data missing for selections. Ensure agents/clients/properties tables are populated.")
        return

    property_options = {
        f"{row['property_id']} | {row['street_name']}, {row['locality']} ({row['property_type']})": row["property_id"]
        for row in available_properties
    }
    agent_options = {f"{row['agent_id']} | {row['agent_name']}": row["agent_id"] for row in agents}
    client_options = {f"{row['client_id']} | {row['client_name']}": row["client_id"] for row in clients}

    sale_tab, rental_tab = st.tabs(["Record Sale", "Record Rental"])

    with sale_tab:
        with st.form("sale_form"):
            selected_property_label = st.selectbox("Property", list(property_options.keys()))
            selected_agent_label = st.selectbox("Agent", list(agent_options.keys()))
            selected_buyer_label = st.selectbox("Buyer (Client)", list(client_options.keys()))
            final_price = st.number_input("Final Price (Rs.)", min_value=1.0, value=5000000.0, step=10000.0)
            listing_date = st.date_input("Listing Date")
            sales_date = st.date_input("Sales Date")
            submit_sale = st.form_submit_button("Record Sale")

        if submit_sale:
            try:
                insert_sale(
                    property_options[selected_property_label],
                    agent_options[selected_agent_label],
                    client_options[selected_buyer_label],
                    float(final_price),
                    listing_date,
                    sales_date,
                )
                st.success("Sale recorded successfully.")
            except Exception as exc:
                st.error(f"Failed to record sale: {exc}")

    with rental_tab:
        with st.form("rental_form"):
            selected_property_label = st.selectbox("Property ", list(property_options.keys()))
            selected_agent_label = st.selectbox("Agent ", list(agent_options.keys()))
            selected_tenant_label = st.selectbox("Tenant (Client)", list(client_options.keys()))
            start_date = st.date_input("Start Date")
            end_date = st.date_input("End Date")
            monthly_amount = st.number_input("Monthly Rent (Rs.)", min_value=1.0, value=18000.0, step=500.0)
            listing_date = st.date_input("Listing Date ")
            closing_date = st.date_input("Closing Date")
            submit_rental = st.form_submit_button("Record Rental")

        if submit_rental:
            try:
                insert_rental(
                    property_options[selected_property_label],
                    agent_options[selected_agent_label],
                    client_options[selected_tenant_label],
                    start_date,
                    end_date,
                    float(monthly_amount),
                    listing_date,
                    closing_date,
                )
                st.success("Rental recorded successfully.")
            except Exception as exc:
                st.error(f"Failed to record rental: {exc}")


def main() -> None:
    with st.sidebar:
        st.header("Menu")
        st.subheader("Database Settings")
        db_host = st.text_input("Host", value="localhost")
        db_port = st.number_input("Port", min_value=1, max_value=65535, value=3306, step=1)
        db_user = st.text_input("User", value="root")
        db_password = st.text_input("Password", value="iiitg@123", type="password")
        db_name = st.text_input("Database", value="project_db")

        set_db_config(db_host, db_user, db_password, db_name, int(db_port))

        if st.button("Test DB Connection"):
            try:
                conn = get_connection()
                conn.close()
                st.success("Database connection successful.")
            except Exception as exc:
                st.error(f"Connection failed: {exc}")

        page = st.radio(
            "Go to",
            [
                "Dashboard",
                "Mandatory Queries",
                "Office Reports",
                "Agent Actions",
                "Analytics",
            ],
            index=0,
        )

    if page == "Dashboard":
        dashboard_page()
    elif page == "Mandatory Queries":
        mandatory_queries_page()
    elif page == "Office Reports":
        office_reports_page()
    elif page == "Agent Actions":
        agent_actions_page()
    else:
        analytics_page()


if __name__ == "__main__":
    main()