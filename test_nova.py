import boto3

client = boto3.client(
    "bedrock-runtime",
    region_name="ap-south-1"
)

print("Nova client created successfully")
