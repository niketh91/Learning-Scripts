#ADLS source path and bronze folder (target) path
#bronze_path = f"abfss://{CONTAINER_NAME}@{ACCOUNT_NAME}.dfs.core.windows.net/bronze/"

source_path = "abfss://pokemon-de-project@smdataengprojects.dfs.core.windows.net/landing/"

#Read CSV from ADLS
pokemon_df = spark.read.option("header", "true").csv(f"{source_path}pokemon.csv")
display(pokemon_df)

# #Write df to bronze path
# pokemon_df.write.format("delta").mode("overwrite").save(f"{bronze_path}pokemon")

# #Create table
# spark.sql(f"""
#         CREATE TABLE IF NOT EXISTS bronze_pokemon
#         USING DELTA
#         LOCATION '{bronze_path}pokemon'     
# """)