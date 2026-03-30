# from pyspark import pipelines as dp
# from pyspark.sql.functions import *

# @dp.materialized_view
# def src_sales(name="scr_sales"):
#     df = spark.read.table("sdp_catalog.source.sales")
#     return df

# @dp.materialized_view
# def silver_sales(name="silver_sales"):
#     df = spark.read.table("src_sales")
#     df = df.withColumn('date', to_date(col("date"), "MM-dd-yyyy"))
#     df = df.withColumn('revenue', col('revenue') * 1.5)
#     df = df.dropDuplicates()
#     return df

# @dp.materialized_view
# def gold_sales(name="gold_sales"):
#     df = spark.read.table("silver_sales")
#     df = df.groupBy('date').agg(sum('revenue').alias('revenue'))
#     return df
