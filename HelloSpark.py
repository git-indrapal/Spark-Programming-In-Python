from pyspark.sql import *

if __name__ == "__main__":

    spark = SparkSession.builder \
			.appName("Hello Spark") \
			.master("local[2]") \
            .config("spark.sql.execution.pyspark.udf.faulthandler.enabled", "true") \
            .config("spark.python.worker.faulthandler.enabled", "true") \
			.getOrCreate()

    data_list = [("Ravi", 28),
				 ("David", 45),
				 ("Abdul", 27)]
				 
				 

    df = spark.createDataFrame(data_list).toDF("Name", "Age")
    df.show()