from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("hello").getOrCreate()
spark.range(1000).selectExpr("sum(id) as total").show()
spark.stop()