import json
import os
import boto3

ddb = boto3.resource('dynamodb')
sns = boto3.client('sns')

TABLE = ddb.Table(os.environ['TABLE_NAME'])
TOPIC_ARN = os.environ['SNS_TOPIC']

def lambda_handler(event, context):
    for record in event['Records']:
        payload = json.loads(record['body'])

        TABLE.put_item(Item={
            'device_id': payload['device_id'],
            'timestamp': payload['timestamp'],
            'nivel': payload['nivel'],
            'evento': payload['evento'],
            'distance': payload.get('distance'),
        })

        if payload['nivel'] == 'CRITICO':
            sns.publish(
                TopicArn=TOPIC_ARN,
                Subject='🚨 Evento Crítico',
                Message=json.dumps(payload, indent=2)
            )
