import io
from pathlib import Path

import boto3
import pandas as pd
from botocore.exceptions import ClientError

s3 = boto3.client("s3")
region = s3.meta.region_name
account = boto3.client("sts").get_caller_identity()["Account"]
BUCKET = f"churn-lab-{account}"


def create() -> None:
    place = {"CreateBucketConfiguration": {"LocationConstraint": region}}
    s3.create_bucket(Bucket=BUCKET, **({} if region == "us-east-1" else place))


def upload(folder: Path = Path("data/raw")) -> None:
    for file in sorted(folder.glob("*.parquet")):
        s3.upload_file(str(file), BUCKET, f"raw/{file.name}")


def keys(prefix: str = "raw/") -> list[str]:
    pages = s3.get_paginator("list_objects_v2").paginate(Bucket=BUCKET, Prefix=prefix)
    return [item["Key"] for page in pages for item in page.get("Contents", [])]


def read(key: str) -> pd.DataFrame:
    body = s3.get_object(Bucket=BUCKET, Key=key)["Body"].read()
    return pd.read_parquet(io.BytesIO(body))


def clean() -> None:
    for key in keys(""):
        s3.delete_object(Bucket=BUCKET, Key=key)
    s3.delete_bucket(Bucket=BUCKET)


if __name__ == "__main__":
    create()
    upload()
    print(keys())
    print(read(keys()[0]).head(3))
    try:
        s3.head_object(Bucket=BUCKET, Key="raw/net-takogo.parquet")
    except ClientError as e:
        print("Expected error: ", e.response["Error"]["Code"])
    clean()
