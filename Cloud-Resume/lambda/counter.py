import json
import os

import boto3

table = boto3.resource("dynamodb").Table(os.environ.get("TABLE_NAME", "resume-visits"))
KEY = {"id": "resume"}


def handler(event, context):
    method = event["requestContext"]["http"]["method"]
    if method == "POST":
        # ADD is atomic, so concurrent visitors are not lost.
        item = table.update_item(
            Key=KEY,
            UpdateExpression="ADD visits :one",
            ExpressionAttributeValues={":one": 1},
            ReturnValues="UPDATED_NEW",
        )["Attributes"]
    else:
        item = table.get_item(Key=KEY).get("Item", {})

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json", "Cache-Control": "no-store"},
        "body": json.dumps({"visits": int(item.get("visits", 0))}),
    }
