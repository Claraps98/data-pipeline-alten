#### CÓDIGO PARA EXTRACCIÓN DE DATOS DE API ####

import os
import requests
import pandas as pd
from google.cloud import bigquery

# --- CONFIGURACIÓN DE ENTORNO ---
DATA_PROJECT_ID = os.environ.get("DATA_PROJECT_ID")
DATA_API_DATASET = os.environ.get("DATA_API_DATASET_ID", "SANDBOX_users")

# URL de la API 
API_URL = "https://dummyjson.com/users?limit=100"

## DESCARGA DE LA API ##

class API:
    """
    Clase para interactuar con la API
    """
    def __init__(self, url):
        self.url = url

    def descargar_datos(self):
        respuesta = requests.get(self.url)
        datos = respuesta.json() 

        # Crearuna tabla con los datos de la API
        df = pd.DataFrame(datos["users"])
        columnas = ["id", "firstName", "lastName", "maidenName", "age", "gender", "email", "phone", "username", "birthDate", "bloodGroup", "height", "weight", "eyeColor", "university", "role"]

        df = df[columnas]
        return df


class BigQueryLoader:
    """
    Clase para interactuar con BigQuery.
    """
    def __init__(self, project_id):

        try:
            self.client = bigquery.Client(project=project_id)
            self.project_id = project_id
            print(f"Cliente de BigQuery inicializado para el proyecto '{project_id}'.")
        except Exception as e:
            print(f"Error al iniciar cliente BigQuery: {e}")
            raise

    def load_dataframe(self, dataframe, table_id, write_disposition="WRITE_APPEND"):
        """
        Carga un DataFrame a una tabla de BigQuery.
        """
        print(f"Cargando {len(dataframe)} filas a la tabla '{table_id}' con modo {write_disposition}...")
        
        job_config = bigquery.LoadJobConfig(write_disposition=write_disposition)
        job = self.client.load_table_from_dataframe(dataframe, table_id, job_config=job_config)
        job.result()
        print("Carga completada.")

if __name__ == "__main__":
    cliente_api = API(API_URL)
    df_usuarios = cliente_api.descargar_datos()

    loader = BigQueryLoader(project_id=DATA_PROJECT_ID)
    tabla_destino = f"{DATA_PROJECT_ID}.{DATA_API_DATASET}.users"
    loader.load_dataframe(df_usuarios, tabla_destino)

