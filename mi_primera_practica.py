from pyspark.sql import SparkSession

# 1. Iniciamos la sesion de Spark
spark = SparkSession.builder.appName("PracticaRDD").getOrCreate()

# 2.Obtenemos el SparkContext (el famoso 'sc')
sc = spark.sparkContext

# 3. Crearmos una lista de datos (imagina que son nombres de clientes)
datos = ["Ana", "Pedro", "Maria", "Jose", "Luis", "Ana", "Carla"]

# 4. Convertimos la lista en una RDD (esto lo distribuye)
rdd_nombres =  sc.parallelize(datos)

# 5. Transformación: Filtramos para quitar las personas llamadas "Ana"
rdd_filtrado = rdd_nombres.filter(lambda nombre: nombre != "Ana")

# 6. Acción: Traemos el resultado final a la terminal
resultado = rdd_filtrado.collect()

print("\n--- Resultado sin Anas ---")
print(resultado)

# +. Acción: usaremos countvalue() para traer una diccionario con la cantidad
rdd_countByValue = rdd_nombres.countByValue()
print("\n---Resultado de todos con su frecuencia---")
print(rdd_countByValue)

# 7. Cerramos la sesión
spark.stop()