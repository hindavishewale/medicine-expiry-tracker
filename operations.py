from db import get_connection


# Used for SELECT
def get_data(query, values=()):
    con = get_connection()
    cur = con.cursor(dictionary=True)
    cur.execute(query, values)
    rows = cur.fetchall()
    con.close()
    return rows


# Used for INSERT, UPDATE, DELETE
def run_query(query, values=()):
    con = get_connection()
    cur = con.cursor()
    cur.execute(query, values)
    con.commit()
    changed = cur.rowcount
    con.close()
    return changed


# ----- SUPPLIERS -----
def add_supplier(name, phone, city):
    return run_query("INSERT INTO suppliers (name, phone, city) VALUES (%s, %s, %s)",
                     (name, phone, city))


def view_suppliers():
    return get_data("SELECT * FROM suppliers ORDER BY name")


def search_supplier(supplier_id):
    return get_data("SELECT * FROM suppliers WHERE supplier_id = %s", (supplier_id,))


def update_supplier(supplier_id, phone, city):
    return run_query("UPDATE suppliers SET phone = %s, city = %s WHERE supplier_id = %s",
                     (phone, city, supplier_id))


def delete_supplier(supplier_id):
    return run_query("DELETE FROM suppliers WHERE supplier_id = %s", (supplier_id,))


# ----- MEDICINES -----
def add_medicine(supplier_id, name, category):
    return run_query("INSERT INTO medicines (supplier_id, name, category) VALUES (%s, %s, %s)",
                     (supplier_id, name, category))


def view_medicines():
    return get_data("SELECT * FROM medicines")


def update_medicine(medicine_id, name, category):
    return run_query("UPDATE medicines SET name = %s, category = %s WHERE medicine_id = %s",
                     (name, category, medicine_id))


def delete_medicine(medicine_id):
    return run_query("DELETE FROM medicines WHERE medicine_id = %s", (medicine_id,))


# ----- BATCHES -----
def add_batch(medicine_id, quantity, price, expiry_date):
    return run_query(
        "INSERT INTO batches (medicine_id, quantity, price, expiry_date) VALUES (%s, %s, %s, %s)",
        (medicine_id, quantity, price, expiry_date))


def view_batches():
    return get_data("SELECT * FROM batches")


def update_batch(batch_id, quantity, price, expiry_date):
    return run_query(
        "UPDATE batches SET quantity = %s, price = %s, expiry_date = %s WHERE batch_id = %s",
        (quantity, price, expiry_date, batch_id))


def delete_batch(batch_id):
    return run_query("DELETE FROM batches WHERE batch_id = %s", (batch_id,))


# ----- REPORTS -----
def expiry_alerts():
    return get_data("""
        SELECT m.name AS medicine, b.batch_id, b.quantity, b.expiry_date,
               DATEDIFF(b.expiry_date, CURDATE()) AS days_left,
               s.name AS supplier, s.phone
        FROM batches b
        INNER JOIN medicines m ON b.medicine_id = m.medicine_id
        INNER JOIN suppliers s ON m.supplier_id = s.supplier_id
        WHERE b.expiry_date <= CURDATE() + INTERVAL 30 DAY
        ORDER BY b.expiry_date""")


def supplier_medicines():
    # LEFT JOIN also shows suppliers with no medicine
    return get_data("""
        SELECT s.name AS supplier, m.name AS medicine
        FROM suppliers s
        LEFT JOIN medicines m ON s.supplier_id = m.supplier_id""")


def stock_summary():
    return get_data("""
        SELECT COUNT(*) AS total_batches, SUM(stock_value) AS total_value,
               AVG(stock_value) AS average_value, MAX(stock_value) AS highest_value
        FROM batches""")
