from pyspark.sql import SparkSession

def get_spark(app_name="NexusChain"):
    spark = SparkSession.builder\
        .appName(app_name)\
        .config("spark.sql.shuffle.partitions","8")\
        .config("spark.sql.legacy.timeParserPolicy","LEGACY")\
        .getOrCreate()
    
    spark.sparkContext.setLogLevel("WARN")
    return spark