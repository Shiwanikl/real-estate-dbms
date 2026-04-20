from db import get_connection

# ONLY FUNCTIONS — NO EXECUTION OUTSIDE


def _fetch_all(query: str, params: tuple = ()):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(query, params)
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data


def _execute(query: str, params: tuple = ()):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(query, params)
    conn.commit()
    row_count = cursor.rowcount
    cursor.close()
    conn.close()
    return row_count


def get_available_properties(city: str | None = None, min_year: int | None = None, limit: int | None = None):
    query = "SELECT * FROM properties WHERE status='Available'"
    params = []

    if city:
        query += " AND city=%s"
        params.append(city)
    if min_year is not None:
        query += " AND year_built > %s"
        params.append(min_year)
    if limit is not None:
        query += " LIMIT %s"
        params.append(limit)

    return _fetch_all(query, tuple(params))


def get_houses_available_for_rent(city: str, min_year: int):
    query = """
        SELECT property_id, street_name, locality, city, bedrooms, bathrooms, year_built
        FROM properties
        WHERE city = %s
          AND property_type = 'house'
          AND status = 'Available'
          AND year_built > %s
        ORDER BY year_built DESC
    """
    return _fetch_all(query, (city, min_year))


def get_properties_sold_in_price_range(min_price: float, max_price: float):
    query = """
        SELECT p.property_id, p.street_name, p.locality, p.city, s.final_price, s.sales_date
        FROM properties p
        JOIN sales s ON p.property_id = s.property_id
        WHERE s.final_price BETWEEN %s AND %s
        ORDER BY s.final_price
    """
    return _fetch_all(query, (min_price, max_price))


def get_properties_by_rent_filters(locality: str, city: str, max_rent: float, min_bedrooms: int):
    query = """
        SELECT p.property_id, p.street_name, p.locality, p.city, p.bedrooms, r.monthly_amount
        FROM properties p
        JOIN rental r ON p.property_id = r.property_id
        WHERE p.locality = %s
          AND p.city = %s
          AND r.monthly_amount < %s
          AND p.bedrooms >= %s
          AND p.property_type = 'house'
        ORDER BY r.monthly_amount
    """
    return _fetch_all(query, (locality, city, max_rent, min_bedrooms))


def get_top_agent_2023():
    query = """
        SELECT a.agent_id, a.first_name, a.last_name, SUM(s.final_price) AS total_sales
        FROM agents a
        JOIN sales s ON s.agent_id = a.agent_id
        WHERE YEAR(s.sales_date) = 2023
        GROUP BY a.agent_id, a.first_name, a.last_name
        ORDER BY total_sales DESC
        LIMIT 1
    """
    return _fetch_all(query)


def get_agent_performance_2023():
    query = """
        SELECT a.agent_id, a.first_name, a.last_name,
               AVG(s.final_price) AS avg_price,
               AVG(DATEDIFF(s.sales_date, s.listing_date)) AS avg_days_on_market
        FROM agents a
        JOIN sales s ON a.agent_id = s.agent_id
        WHERE YEAR(s.sales_date) = 2023
        GROUP BY a.agent_id, a.first_name, a.last_name
        ORDER BY avg_price DESC
    """
    return _fetch_all(query)


def get_agent_performance_for_year(year_value: int):
    query = """
        SELECT a.agent_id, a.first_name, a.last_name,
               AVG(s.final_price) AS avg_price,
               AVG(DATEDIFF(s.sales_date, s.listing_date)) AS avg_days_on_market
        FROM agents a
        JOIN sales s ON a.agent_id = s.agent_id
        WHERE YEAR(s.sales_date) = %s
        GROUP BY a.agent_id, a.first_name, a.last_name
        ORDER BY avg_price DESC
    """
    return _fetch_all(query, (year_value,))


def get_highest_rent_house():
    query = """
        SELECT p.property_id, p.street_name, p.locality, p.city, p.property_type, r.monthly_amount
        FROM properties p
        JOIN rental r ON p.property_id = r.property_id
        WHERE LOWER(p.property_type) = 'house'
        ORDER BY r.monthly_amount DESC
        LIMIT 1
    """
    return _fetch_all(query)


def get_highest_priced_house_sale():
    query = """
        SELECT p.property_id, p.street_name, p.locality, p.city, p.property_type, s.final_price
        FROM properties p
        JOIN sales s ON p.property_id = s.property_id
        WHERE LOWER(p.property_type) = 'house'
        ORDER BY s.final_price DESC
        LIMIT 1
    """
    return _fetch_all(query)


def get_sales_report_for_office():
    query = """
        SELECT a.agent_id,
               CONCAT(a.first_name, ' ', a.last_name) AS agent_name,
               s.sales_date,
               p.property_id,
               p.street_name,
               p.locality,
               p.city,
               p.property_type,
               s.final_price
        FROM sales s
        JOIN agents a ON a.agent_id = s.agent_id
        JOIN properties p ON p.property_id = s.property_id
        WHERE s.sales_date IS NOT NULL
        ORDER BY a.agent_id, s.sales_date DESC
    """
    return _fetch_all(query)


def get_rental_report_for_office():
    query = """
        SELECT a.agent_id,
               CONCAT(a.first_name, ' ', a.last_name) AS agent_name,
               p.locality,
               p.city,
               COUNT(r.rental_id) AS rented_count,
               SUM(r.monthly_amount) AS total_monthly_amount,
               MIN(r.start_date) AS first_rented_on,
               MAX(COALESCE(r.closing_date, r.start_date)) AS last_activity_on
        FROM rental r
        JOIN agents a ON a.agent_id = r.agent_id
        JOIN properties p ON p.property_id = r.property_id
        WHERE r.tenant_id IS NOT NULL
        GROUP BY a.agent_id, agent_name, p.locality, p.city
        ORDER BY a.agent_id, total_monthly_amount DESC
    """
    return _fetch_all(query)


def get_agents_for_selection():
    query = """
        SELECT agent_id, CONCAT(first_name, ' ', last_name) AS agent_name
        FROM agents
        ORDER BY first_name, last_name
    """
    return _fetch_all(query)


def get_available_properties_for_selection():
    query = """
        SELECT property_id, street_name, locality, city, property_type
        FROM properties
        WHERE status = 'Available'
        ORDER BY property_id
    """
    return _fetch_all(query)


def get_clients_for_selection():
    query = """
        SELECT client_id, CONCAT(first_name, ' ', last_name) AS client_name
        FROM clients
        ORDER BY first_name, last_name
    """
    return _fetch_all(query)


def insert_sale(property_id: int, agent_id: int, buyer_id: int, final_price: float, listing_date, sales_date):
    query = """
        INSERT INTO sales (property_id, agent_id, buyer_id, final_price, listing_date, sales_date)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    return _execute(query, (property_id, agent_id, buyer_id, final_price, listing_date, sales_date))


def insert_rental(
    property_id: int,
    agent_id: int,
    tenant_id: int,
    start_date,
    end_date,
    monthly_amount: float,
    listing_date,
    closing_date,
):
    query = """
        INSERT INTO rental (property_id, agent_id, tenant_id, start_date, end_date, monthly_amount, listing_date, closing_date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """
    return _execute(
        query,
        (
            property_id,
            agent_id,
            tenant_id,
            start_date,
            end_date,
            monthly_amount,
            listing_date,
            closing_date,
        ),
    )