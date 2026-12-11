# 💊 Medicine Expiry Tracker
 
A simple web app that helps a medical shop track its medicine stock and see which batches are expired or expiring soon, so they can be removed or returned to the supplier in time.
 
## Features
- Dashboard with total suppliers, medicines and batches
- Alerts for medicines expired or expiring within 30 days, with the supplier's phone number
- Add, view, update and delete suppliers, medicines and batches
- Search a supplier by ID
- Reports: suppliers with their medicines, and stock value summary
 
## Technologies
| Technology | Purpose |
|---|---|
| Python | Backend functions |
| MySQL 8.0.16+ | Database |
| Streamlit | Web interface |
| Pandas | Showing records in tables |
 
## Database
Database name: `medicine_simple_db`
 
```mermaid
erDiagram
    SUPPLIERS ||--o{ MEDICINES : supplies
    MEDICINES ||--o{ BATCHES : has
    SUPPLIERS {
        int supplier_id PK
        string name
        string phone UK
        string city
    }
    MEDICINES {
        int medicine_id PK
        int supplier_id FK
        string name
        string category
    }
    BATCHES {
        int batch_id PK
        int medicine_id FK
        int quantity
        decimal price
        date expiry_date
        decimal stock_value
    }
```
 
`stock_value` is calculated automatically by MySQL as `quantity × price`.
 
**SQL used:** CREATE, INSERT, SELECT, UPDATE, DELETE, PRIMARY KEY, FOREIGN KEY, UNIQUE, CHECK, DEFAULT, WHERE, ORDER BY, INNER JOIN, LEFT JOIN, COUNT, SUM, AVG, MAX
 
## Project Structure
```
medicine-expiry-tracker/
├── app.py            # Streamlit screens
├── operations.py     # CRUD and report functions
├── db.py             # MySQL connection
├── database.sql      # Tables and sample data
├── requirements.txt  # Python libraries
└── README.md
```
 
## How to Run
1. Clone the project
   ```
   git clone https://github.com/hindavishewale/medicine-expiry-tracker.git
   cd medicine-expiry-tracker
   ```
2. Open `database.sql` in MySQL Workbench and run it.
3. In `db.py`, replace `YOUR_MYSQL_PASSWORD` with your MySQL password.
4. Install the libraries
   ```
   pip install -r requirements.txt
   ```
5. Start the app
   ```
   streamlit run app.py
   ```
 
## Note
Delete records in this order: batch, then medicine, then supplier.
 
## Future Scope
- Login for shop staff
- Billing and sales records
- SMS or email expiry alerts
 
