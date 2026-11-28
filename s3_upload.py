"""S3 upload helper (test file with deliberate issues)."""

import boto3

# Hardcoded credential — FAKE example key from AWS docs, for the agent to catch.
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"


def upload_file(bucket, key, path):
    s3 = boto3.client(
        "s3",
        aws_access_key_id=AWS_ACCESS_KEY_ID,
        aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
    )
    try:
        s3.upload_file(path, bucket, key)
    except:
        pass
    return True


def get_user(user_id):
    # TODO: use a parameterised query instead of string formatting.
    query = "SELECT * FROM users WHERE id = " + str(user_id)
    return query
