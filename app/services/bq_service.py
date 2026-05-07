from google.cloud import bigquery
import pandas as pd
from app.config import settings

def upload_to_bigquery(file_path):
    try:
        client = bigquery.Client(project=settings.GCP_PROJECT_ID)

        if file_path.endswith('.csv'):
            df = pd.read_csv(file_path)
        elif file_path.endswith('.json'):
            df = pd.read_json(file_path)
        else:
            return "Unsupported file type"

        dataset_id = f"{settings.GCP_PROJECT_ID}.{settings.BQ_DATASET_ID}"
        
        # Ensure dataset exists
        try:
            client.get_dataset(dataset_id)
        except Exception:
            dataset = bigquery.Dataset(dataset_id)
            dataset.location = "US"
            client.create_dataset(dataset, timeout=30)

        table_id = f"{dataset_id}.{settings.BQ_TABLE_NAME}"

        job_config = bigquery.LoadJobConfig(
            write_disposition="WRITE_TRUNCATE",
            autodetect=True
        )

        job = client.load_table_from_dataframe(df, table_id, job_config=job_config)
        job.result()

        return "Success"
    except Exception as e:
        print(f"BigQuery Error: {e}")
        return f"Failed: {str(e)}"

def get_analytics():
    try:
        client = bigquery.Client(project=settings.GCP_PROJECT_ID)
        dataset_id = f"{settings.GCP_PROJECT_ID}.{settings.BQ_DATASET_ID}"
        table_id = f"{dataset_id}.{settings.BQ_TABLE_NAME}"
        
        # Check if dataset exists before querying
        try:
            client.get_dataset(dataset_id)
        except Exception:
            return {"status": "no_data", "message": "No data uploaded yet. Dataset not found."}

        # Query summary metrics
        query = f"""
        SELECT 
            COUNT(*) as total_rows
        FROM `{table_id}`
        """
        query_job = client.query(query)
        summary = query_job.to_dataframe().to_dict(orient="records")

        # Query recent raw rows
        raw_query = f"SELECT * FROM `{table_id}` LIMIT 10"
        raw_job = client.query(raw_query)
        raw_data = raw_job.to_dataframe().to_dict(orient="records")

        return {
            "status": "success",
            "summary": summary[0] if summary else {"total_rows": 0},
            "recent_data": raw_data
        }
    except Exception as e:
        if "Not found" in str(e):
             return {"status": "no_data", "message": "No data uploaded yet. Table not found."}
        print(f"BigQuery Analytics Error: {e}")
        return {"error": str(e)}
