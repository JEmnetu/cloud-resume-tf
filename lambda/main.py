import boto3
import json
import os

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table(os.environ["TABLE_NAME"])

def lambda_handler(event, context):
    result = table.update_item(
        Key={
            "Id": "visits"
        },
        UpdateExpression="ADD VisitCounter :count",
        ExpressionAttributeValues={
            ':count': 1
        },
        ReturnValues="UPDATED_NEW"
    )
    count = int(result['Attributes']['VisitCounter'])
    return{
        "statusCode": 200,
        "body": json.dumps({'count': count})
    }

if __name__ == "__main__":
    print(lambda_handler({}, None))

