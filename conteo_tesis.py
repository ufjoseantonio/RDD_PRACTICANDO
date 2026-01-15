from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("TesisRDD").getOrCreate()
sc = spark.sparkContext
sc.setLogLevel("ERROR") # Esto silenciará los warnings que viste

# 1. LEER ARCHIVO EXTERNO, las 40 frases de tu archivo
# Spark creará un RDD donde cada elemento es una línea del archivo
rdd_archivo  = sc.textFile("datos.txt")

# 2. SEPARAR Y LIMPIAR 
# Pasamos a minúsculas y quitamos puntos/comas para un conteo real
palabras = rdd_archivo.flatMap(lambda linea: linea.lower().replace(",", "").replace(".", "").split())

# 3. CONTAR FRECUENCIA
# Usamos la acción que ya probaste pero sobre el archivo
resultado = palabras.countByValue()

print("\n--- Conteo de palabras en tu archivo de tesis---")
# Ordenar por los más frecuentes para que sea más útil
for palabra, conteo in sorted(resultado.items(), key=lambda x: x[1], reverse=True):
    print(f"{palabra}: {conteo}")

spark.stop()