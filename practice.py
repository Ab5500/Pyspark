import os
import sys

os.environ["PYSPARK_PYTHON"] = sys.executable

from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, col


spark = (
    SparkSession.builder
    .appName("PySparkPractice")
    .master("local[*]")
    .config("spark.pyspark.python", sys.executable)
    .getOrCreate()
)
spark.sparkContext.setLogLevel("WARN")

employees = [
    (1, "Asha", "Engineering", 90000),
    (2, "Ben", "Engineering", 82000),
    (3, "Chen", "Sales", 70000),
    (4, "Divya", "Sales", 76000),
]
columns = ["id", "name", "department", "salary"]

df = spark.createDataFrame(employees, columns)

print("All employees:")
df.show()

print("Employees earning at least $75,000:")
df.filter(col("salary") >= 75000).show()

print("Average salary by department:")
df.groupBy("department").agg(avg("salary").alias("average_salary")).show()

df.createOrReplaceTempView("employees")
print("Engineering employees (Spark SQL):")
spark.sql(
    "SELECT name, salary FROM employees WHERE department = 'Engineering'"
).show()

spark.stop()
