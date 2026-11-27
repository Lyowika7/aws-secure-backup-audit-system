"""Sanitized reconstruction; requires String partition key backup_id."""
import hashlib
import os
from urllib.parse import unquote_plus
import boto3

def lambda_handler(event, context):
    table = boto3.resource("dynamodb").Table(os.environ.get("AUDIT_TABLE", "backup-log"))
    count = 0
    for record in event["Records"]:
        bucket = record["s3"]["bucket"]["name"]
        obj = record["s3"]["object"]
        key = unquote_plus(obj["key"])
        if not key.startswith("backups/") or not key.endswith(".tar.gz"):
            continue
        identity = f"{bucket}/{key}/{obj.get('sequencer', record['eventTime'])}"
        table.put_item(Item={
            "backup_id": hashlib.sha256(identity.encode()).hexdigest(),
            "bucket": bucket, "key": key, "size": obj.get("size", 0),
            "event_time": record["eventTime"], "status": "uploaded"
        })
        count += 1
    print(f"Recorded {count} backup events")
    return {"processed": count}
