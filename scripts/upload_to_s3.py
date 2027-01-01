
import boto3
from pathlib import Path
from s3_connection import s3_bucket_connection

# s3 = boto3.client(
#     "s3",
#     endpoint_url="http://localhost:4566",
#     aws_access_key_id="test",
#     aws_secret_access_key="test",
#     region_name="us-east-1"
# )

s3 = s3_bucket_connection()

bucket_name = "testing_data_lake"

file_path = Path("data/sap_financial_data.csv")
s3_key = "bronze/sap_financial_data.csv"

# Upload CSV to S3
s3.upload_file(
    str(file_path),
    bucket_name,
    s3_key
)

print(f"Uploaded successfully: s3://{bucket_name}/{s3_key}")

# Verify uploaded file
response = s3.list_objects_v2(
    Bucket=bucket_name,
    Prefix="bronze/"
)

for obj in response.get("Contents", []):
    print(obj["Key"], obj["Size"], "bytes")
