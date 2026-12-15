from moto import mock_aws
import boto3
import os
import sys
import json


@mock_aws
def test_counter_increments():
    os.environ["TABLE_NAME"] = "SiteCounter"
    os.environ["AWS_DEFAULT_REGION"] = "us-east-1"

    dyno = boto3.resource("dynamodb", region_name="us-east-1")
    dyno.create_table(
        TableName=os.environ["TABLE_NAME"],
        KeySchema=[{"AttributeName": "Id", "KeyType": "HASH"}],
        AttributeDefinitions=[{"AttributeName": "Id", "AttributeType": "S"}],
        BillingMode="PAY_PER_REQUEST",
    )

    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lambda"))
    import main

    result = main.lambda_handler({}, None)
    data = json.loads(result["body"])
    assert result["statusCode"] == 200
    assert data["count"] == 1

    result = main.lambda_handler({}, None)
    assert json.loads(result["body"])["count"] == 2