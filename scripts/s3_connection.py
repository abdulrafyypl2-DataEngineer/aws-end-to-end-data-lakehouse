import os
import boto3
from dotenv import load_dotenv

load_dotenv()

def s3_bucket_connection():

    return boto3.client(
        "s3",
        endpoint_url=os.getenv("AWS_ENDPOINT_URL"),
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
        region_name=os.getenv("AWS_DEFAULT_REGION")
    )

s3_connection = s3_bucket_connection()

response = s3_connection.list_buckets()
print("All S3 Buckets:", response)

print("Connected to Floci S3 successfully!")

for bucket in response['Buckets']:
    print("Buckets:", bucket["Name"])

