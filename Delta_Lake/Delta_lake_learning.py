# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "5"
# ///
from delta.tables import DeltaTable
from pyspark.sql.functions import *
from pyspark.sql.types import *

# COMMAND ----------

DeltaTable.create(spark)\
    .tableName("delta_lake.default.deltatable1")\
    .addColumn("id", dataType=IntegerType())\
    .addColumn("name", dataType=StringType())\
    .addColumn("salary", dataType=IntegerType())\
    .addColumn("Bonus", dataType=LongType(),generatedAlwaysAs="CAST((salary*0.5)AS BIGINT)")\
    .execute()

# COMMAND ----------

# MAGIC %sql
# MAGIC INSERT INTO delta_lake.default.deltatable1(id,name,salary)
# MAGIC VALUES
# MAGIC (1,"Sunny",1000)
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * from delta_lake.default.deltatable1

# COMMAND ----------

# MAGIC %sql
# MAGIC TRUNCATE TABLE delta_lake.default.deltatable1

# COMMAND ----------


