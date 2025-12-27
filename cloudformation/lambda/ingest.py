import json
import os
import uuid
import boto3
from datetime import datetime

sqs = boto3.client('sqs')
QUEUE_URL = os.environ['QUEUE_URL']

def lambda_handler(event, context):
    body = json.loads(event['body'])

    required = ['device_id', 'evento', 'nivel']
    for f in required:
        if f not in body:
            return {'statusCode': 400, 'body': 'Invalid payload'}

    body['event_id'] = str(uuid.uuid4())
    body['received_at'] = datetime.utcnow().isoformat()

    sqs.send_message(
        QueueUrl=QUEUE_URL,
        MessageBody=json.dumps(body)
    )

    return {'statusCode': 202, 'body': 'Accepted'}
