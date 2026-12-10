CREATE DATABASE shop_db;

USE shop_db;

CREATE TABLE products;

CREATE TABLE products(product_id INT PRIMARY KEY, product_name VARCHAR(50) NOT NULL, category VARCHAR(30) NOT NULL, price DECIMAL(8,2) NOT NULL, stock INT DEFAULT 0);

DESC products;
INSERT INTO products VALUES (111, 'BoAt Airdopes 441', 'Electronics', 1500, 15), (112, 'Haier Washing Machine', 'Appliances', 19000, 5), (113, 'BoAt Nirvana', 'Electronics', 4500, 35), (114, 'BoAt Headset 141', 'Electronics', 1000, 25), (115, 'Philips Trimmer', 'Appliances', 2500, 25);

SELECT * FROM products;

UPDATE products SET category = 'Appliances' WHERE product_id=113;


