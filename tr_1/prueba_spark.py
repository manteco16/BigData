from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("MiPrimerProyecto") \
    .master("local[*]") \
    .getOrCreate()

datos = [
    ("Osmar", 19),
    ("Carlos", 22),
    ("Ana", 20)
]

columnas = ["Nombre", "Edad"]

df = spark.createDataFrame(datos, columnas)

df.show()

spark.stop()