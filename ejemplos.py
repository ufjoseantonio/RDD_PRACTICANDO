from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("ejemplos").getOrCreate()
sc = spark.sparkContext

# Primer RDD
rdd = sc.parallelize([1,2,3,4,5])
print(rdd.collect())

# Transformaciones básicas: 
# Map
rdd2 = rdd.map(lambda x: x * 2)
print(rdd2.collect())

# Filter
rdd3 = rdd.filter(lambda x: x % 2 == 0)
print(rdd3.collect())

# FlatMap 
rdd_texto = sc.parallelize(["hola mundo", "spark es potente"])

rdd_palabras = rdd_texto.flatMap(lambda x: x.split(" "))
print(rdd_palabras.collect())

# Particiones
num = rdd.getNumPartitions()
print(num)

# Cambiar particiones
rdd_repart = rdd.repartition(4)
num_new = rdd_repart.getNumPartitions()
print(num_new)