from datetime import date

import pandas as pd
import streamlit as st

import operations as op

st.markdown("""
<style>
.stApp {background: #f0fdfa; color: #134e4a;}
.banner {background: linear-gradient(90deg, #0f766e, #0ea5e9); color: white;
         padding: 22px; border-radius: 12px; font-size: 30px; font-weight: 700;
         text-align: center; margin-bottom: 14px;}
[data-testid="stRadio"] [role="radiogroup"] {background: #134e4a; padding: 12px 20px;
         border-radius: 10px; gap: 28px;}
[data-testid="stRadio"] [role="radiogroup"] p {color: white; font-weight: 600;}
h3 {color: #0f766e !important;}
[data-testid="stMetric"] {background: white; padding: 14px; border-radius: 10px;
         border-left: 6px solid #0ea5e9;}
[data-testid="stForm"] {background: white; border: 1px solid #99f6e4;}
[data-testid="stFormSubmitButton"] button {background: #0f766e; color: white; border: none;}
</style>
<div class="banner">Medicine Expiry Tracker</div>
""", unsafe_allow_html=True)

menu = st.radio("Menu", ["Dashboard", "Suppliers", "Medicines", "Batches", "Reports"],
                horizontal=True, label_visibility="collapsed")


def show(rows):
    if rows:
        st.dataframe(pd.DataFrame(rows), hide_index=True)
    else:
        st.info("No records found.")


def save(function, *values):
    try:
        if function(*values):
            st.success("Done!")
        else:
            st.warning("ID not found or nothing changed.")
    except Exception as error:
        st.error(error)


if menu == "Dashboard":
    a, b, c = st.columns(3)
    a.metric("Suppliers", len(op.view_suppliers()))
    b.metric("Medicines", len(op.view_medicines()))
    c.metric("Batches", len(op.view_batches()))
    st.subheader("Expired or expiring within 30 days")
    show(op.expiry_alerts())

elif menu == "Suppliers":
    add, view, update, delete = st.tabs(["Add", "View / Search", "Update", "Delete"])
    with add, st.form("add_s"):
        name = st.text_input("Name")
        phone = st.text_input("Phone", max_chars=10)
        city = st.text_input("City")
        if st.form_submit_button("Add"):
            if name and city and phone.isdigit() and len(phone) == 10:
                save(op.add_supplier, name, phone, city)
            else:
                st.error("Fill all fields with a 10-digit phone.")
    with view:
        sid = st.number_input("Search by ID (0 shows all)", 0, step=1)
        show(op.search_supplier(sid) if sid else op.view_suppliers())
    with update, st.form("upd_s"):
        sid = st.number_input("Supplier ID", 1, step=1)
        phone = st.text_input("New phone", max_chars=10)
        city = st.text_input("New city")
        if st.form_submit_button("Update"):
            if city and phone.isdigit() and len(phone) == 10:
                save(op.update_supplier, sid, phone, city)
            else:
                st.error("Enter a city and a 10-digit phone.")
    with delete, st.form("del_s"):
        sid = st.number_input("Supplier ID", 1, step=1)
        if st.form_submit_button("Delete"):
            save(op.delete_supplier, sid)

elif menu == "Medicines":
    types = ["TABLET", "SYRUP", "POWDER", "INJECTION"]
    add, view, update, delete = st.tabs(["Add", "View", "Update", "Delete"])
    with add, st.form("add_m"):
        sid = st.number_input("Supplier ID", 1, step=1)
        name = st.text_input("Medicine name")
        category = st.selectbox("Category", types)
        if st.form_submit_button("Add"):
            if name:
                save(op.add_medicine, sid, name, category)
            else:
                st.error("Enter the medicine name.")
    with view:
        show(op.view_medicines())
    with update, st.form("upd_m"):
        mid = st.number_input("Medicine ID", 1, step=1)
        name = st.text_input("New name")
        category = st.selectbox("Category", types)
        if st.form_submit_button("Update"):
            if name:
                save(op.update_medicine, mid, name, category)
            else:
                st.error("Enter the medicine name.")
    with delete, st.form("del_m"):
        mid = st.number_input("Medicine ID", 1, step=1)
        if st.form_submit_button("Delete"):
            save(op.delete_medicine, mid)

elif menu == "Batches":
    add, view, update, delete = st.tabs(["Add", "View", "Update", "Delete"])
    with add, st.form("add_b"):
        mid = st.number_input("Medicine ID", 1, step=1)
        qty = st.number_input("Quantity", 0, step=1)
        price = st.number_input("Price", 1.0)
        expiry = st.date_input("Expiry date", date.today())
        if st.form_submit_button("Add"):
            save(op.add_batch, mid, qty, price, expiry)
    with view:
        show(op.view_batches())
    with update, st.form("upd_b"):
        bid = st.number_input("Batch ID", 1, step=1)
        qty = st.number_input("New quantity", 0, step=1)
        price = st.number_input("New price", 1.0)
        expiry = st.date_input("New expiry date", date.today())
        if st.form_submit_button("Update"):
            save(op.update_batch, bid, qty, price, expiry)
    with delete, st.form("del_b"):
        bid = st.number_input("Batch ID", 1, step=1)
        if st.form_submit_button("Delete"):
            save(op.delete_batch, bid)

else:
    st.subheader("Suppliers and their medicines")
    show(op.supplier_medicines())
    st.subheader("Stock summary")
    show(op.stock_summary())
