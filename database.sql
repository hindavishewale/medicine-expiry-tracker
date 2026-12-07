  CREATE DATABASE medicine_simple_db;
  USE medicine_simple_db;

  CREATE TABLE suppliers (
    supplier_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(10) NOT NULL UNIQUE,
    city VARCHAR(50) NOT NULL
  );

  CREATE TABLE medicines (
    medicine_id INT PRIMARY KEY AUTO_INCREMENT,
    supplier_id INT NOT NULL,
    name VARCHAR(100) NOT NULL,
    category VARCHAR(30) DEFAULT 'TABLET',
    FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id)
  );

  CREATE TABLE batches (
    batch_id INT PRIMARY KEY AUTO_INCREMENT,
    medicine_id INT NOT NULL,
    quantity INT NOT NULL CHECK (quantity >= 0),
    price DECIMAL(10,2) NOT NULL CHECK (price > 0),
    expiry_date DATE NOT NULL,
    stock_value DECIMAL(10,2) GENERATED ALWAYS AS (quantity * price) STORED,
    FOREIGN KEY (medicine_id) REFERENCES medicines(medicine_id)
  );

  INSERT INTO suppliers (name, phone, city) VALUES
  ('Sai Pharma', '9000000001', 'Pune'),
  ('City Distributors', '9000000002', 'Nashik');

  INSERT INTO medicines (supplier_id, name, category) VALUES
  (1, 'Paracetamol', 'TABLET'),
  (1, 'Cough Syrup', 'SYRUP'),
  (2, 'ORS', 'POWDER');

  INSERT INTO batches (medicine_id, quantity, price, expiry_date) VALUES
  (1, 100, 2, CURDATE() + INTERVAL 200 DAY),
  (2, 20, 85, CURDATE() + INTERVAL 15 DAY),
  (3, 30, 18, CURDATE() - INTERVAL 5 DAY);
