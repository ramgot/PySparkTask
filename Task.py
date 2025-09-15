import pyspark.sql.functions as F 
import os
os.environ['JAVA_HOME'] = "C:/Program Files/Java/jdk-17/"
os.environ['PATH'] = f"{os.environ['JAVA_HOME']}/bin"


def task(spark):
  categories = spark.read.csv("data/categories.csv", header=True, inferSchema=True)
  products = spark.read.csv("data/products.csv", header=True, inferSchema=True)
  product_categories = spark.read.csv("data/product_category.csv", header=True, inferSchema=True)

  df = products.join( 
    product_categories,
    'product_id', 
    "left"
  ).select(products["*"], product_categories["category_id"])
  df2 = df.join(
    categories,
    'category_id',
    "left"
  )


  df3 = df2.withColumn("category_name", F.when(df2["category_name"].isNull(), F.lit("Unknown")).otherwise(df2["category_name"]))
  df3 = df3.select(df3['product_name'], df3['category_name'])
  return df3

if __name__ == "__main__":
  task()