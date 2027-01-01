import boto3

def s3_bucket_connection():
        
    s3_connection = boto3.client(
        "s3",
        endpoint_url = "http://localhost:4566",
        aws_access_key_id = "mskhan",
        aws_secret_access_key = "mskhan",
        region_name = "us-east-1"

    )
    return s3_connection

s3_connection = s3_bucket_connection()

response = s3_connection.list_buckets()
print("All S3 Buckets:", response)

print("Connected to Floci S3 successfully!")

for bucket in response['Buckets']:
    print("Buckets:", bucket["Name"])

