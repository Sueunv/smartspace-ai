import boto3
import json

client = boto3.client(
    "bedrock-runtime",
    region_name="ap-south-1"
)

payload = {
    "messages": [
        {
            "role": "user",
            "content": [
                {
                    "text": "Describe a modern startup office in 3 bullet points."
                }
            ]
        }
    ]
}

try:

    response = client.invoke_model(
        modelId="global.amazon.nova-2-lite-v1:0",
        body=json.dumps(payload),
        contentType="application/json",
        accept="application/json"
    )

    result = response["body"].read().decode()

    print(result)

except Exception as e:
    print("ERROR")
    print(e)
