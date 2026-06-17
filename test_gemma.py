import boto3
import json

client = boto3.client(
    "bedrock-runtime",
    region_name="ap-south-1"
)

payload = {
    "contents": [
        {
            "role": "user",
            "parts": [
                {
                    "text": "Describe a modern office workspace in 3 bullet points."
                }
            ]
        }
    ]
}

try:
    response = client.invoke_model(
        modelId="google.gemma-3-4b-it",
        body=json.dumps(payload),
        contentType="application/json",
        accept="application/json"
    )

    print(response["body"].read().decode())

except Exception as e:
    print("ERROR")
    print(e)
