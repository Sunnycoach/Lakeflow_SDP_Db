# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "5"
# ///
# MAGIC %sql
# MAGIC -- # CREATE Table sdp_catalog.source.sales 
# MAGIC -- # (
# MAGIC -- #   order_id INT,
# MAGIC -- #   product_id INT,
# MAGIC -- #   revenue FLOAT,
# MAGIC -- #   date DATE,
# MAGIC -- #   store_id INT
# MAGIC -- # );
# MAGIC INSERT INTO sdp_catalog.source.sales  
# MAGIC values
# MAGIC -- (1,1001,100.00,'2026-01-01',1),
# MAGIC -- (2,1002,200.00,'2026-01-02',2),
# MAGIC -- (3,1003,300.00,'2026-01-03',3),
# MAGIC -- (4,1004,400.00,'2026-01-04',4),
# MAGIC -- (5,1005,500.00,'2026-01-05',5);
# MAGIC (5,1005,500.00,'2026-01-05',5),
# MAGIC (6,1006,600.00,'2026-01-06',6);

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from sdp_catalog.source.sales

# COMMAND ----------

# MAGIC %sql
# MAGIC INSERT INTO sdp_catalog.source.sales_north  
# MAGIC values
# MAGIC (10,1001,100.00,'2026-01-01',1);
# MAGIC

# COMMAND ----------

# DBTITLE 1,Append Flow Data Ready
# MAGIC %sql
# MAGIC CREATE Table sdp_catalog.source.sales_north
# MAGIC (
# MAGIC    order_id INT,
# MAGIC    product_id INT,
# MAGIC    revenue FLOAT,
# MAGIC    date DATE,
# MAGIC  store_id INT
# MAGIC );
# MAGIC INSERT INTO sdp_catalog.source.sales_north  
# MAGIC values
# MAGIC (1,1001,100.00,'2026-01-01',1),
# MAGIC (2,1002,200.00,'2026-01-02',2),
# MAGIC (3,1003,300.00,'2026-01-03',3);
# MAGIC
# MAGIC
# MAGIC CREATE Table sdp_catalog.source.sales_south
# MAGIC (
# MAGIC    order_id INT,
# MAGIC    product_id INT,
# MAGIC    revenue FLOAT,
# MAGIC    date DATE,
# MAGIC  store_id INT
# MAGIC );
# MAGIC INSERT INTO sdp_catalog.source.sales_south  
# MAGIC values
# MAGIC (4,1004,400.00,'2026-01-04',4),
# MAGIC (5,1005,500.00,'2026-01-05',5),
# MAGIC (6,1006,600.00,'2026-01-06',6);
# MAGIC
# MAGIC CREATE Table sdp_catalog.source.sales_west
# MAGIC (
# MAGIC    order_id INT,
# MAGIC    product_id INT,
# MAGIC    revenue FLOAT,
# MAGIC    date DATE,
# MAGIC  store_id INT
# MAGIC );
# MAGIC INSERT INTO sdp_catalog.source.sales_west  
# MAGIC values
# MAGIC (7,1004,400.00,'2026-01-04',4),
# MAGIC (8,1005,500.00,'2026-01-05',5),
# MAGIC (9,1006,600.00,'2026-01-06',6);

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from sdp_catalog.source.sales_north

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from sdp_catalog.target.total_sales

# COMMAND ----------


