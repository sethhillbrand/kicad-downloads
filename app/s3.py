import boto3
from botocore import UNSIGNED
from botocore.client import Config
from app.config import KICAD_S3_ENDPOINT, KICAD_S3_BUCKET

s3_client = boto3.client('s3',
                config=Config(signature_version=UNSIGNED),
                endpoint_url=KICAD_S3_ENDPOINT)

def fetch_s3_objects(prefix):
    response = s3_client.list_objects_v2(Bucket=KICAD_S3_BUCKET, Prefix=prefix)

    objects = {}
    for item in response['Contents']:
        objects[item['Key']] = {'file': item['Key'], 'last_modified': item['LastModified'], 'size': item['Size']}

    return objects