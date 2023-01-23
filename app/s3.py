import boto3
from botocore import UNSIGNED
from botocore.client import Config
from app.models.s3 import S3File, S3Resource, S3APIAccess
from typing import Dict



def fetch_s3_objects(prefix: str, resource: S3Resource) -> Dict[str, S3File]:

    if resource['api_mode'] == S3APIAccess.PUBLIC:
        s3_client = boto3.client('s3',
                        config=Config(signature_version=UNSIGNED),
                        endpoint_url=resource['api_endpoint'])
                        
    else:
        s3_client = boto3.client('s3',
                        endpoint_url=resource['api_endpoint'],
                        aws_access_key_id=resource['key_id'],
                        aws_secret_access_key=resource['access_key'])

    response = s3_client.list_objects_v2(Bucket=resource['bucket'], Prefix=prefix)

    objects = {}
    if 'Contents' in response:
        for item in response['Contents']:
            filename = item['Key']
            filename = filename.replace(prefix,"")

            # a object can get accidentally created as the prefix only and end up an invalid file here so ignore it
            if filename:
                objects[filename] = S3File(filename=filename,
                                                key=item['Key'],
                                                last_modified=item['LastModified'], 
                                                size=item['Size'])

    del s3_client

    return objects