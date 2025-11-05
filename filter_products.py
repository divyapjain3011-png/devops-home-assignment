import json
import requests
import boto3
import os
import sys

# ---- CONFIG ----
BUCKET_NAME = "products-bucket-assignment"   # provided
FILE_NAME = "filtered_products.json"
CLOUDFRONT_URL = "https://d2sou0nc26wkfi.cloudfront.net/"  # updated with actual domain

# ---- STEP A: Download JSON ----
def download_products():
    url = "https://dummyjson.com/products"
    print(f"Downloading products from {url} ...")
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    return response.json()

# ---- STEP B: Filter JSON ----
def filter_products(data):
    filtered = [p for p in data.get("products", []) if p.get("price", 0) >= 100]
    print(f"Found {len(filtered)} products with price >= 100")
    return filtered

# ---- STEP C: Save + Upload to S3 ----
def upload_to_s3(filtered_data):
    s3 = boto3.client("s3")
    json_data = json.dumps(filtered_data, indent=4)
    s3.put_object(Bucket=BUCKET_NAME, Key=FILE_NAME, Body=json_data, ContentType='application/json')
    print(f"Uploaded {FILE_NAME} to S3 bucket: {BUCKET_NAME}")

# ---- STEP D: Verify via CloudFront (optional) ----
def verify_from_cloudfront():
    if "<your-cloudfront-domain>" in CLOUDFRONT_URL:
        print("CLOUDFRONT_URL is still a placeholder. Skipping CloudFront verification. Replace CLOUDFRONT_URL with your real domain to enable verification.")
        return
    url = CLOUDFRONT_URL + FILE_NAME
    try:
        response = requests.get(url, timeout=20)
        if response.status_code == 200:
            print("JSON file is accessible via CloudFront.")
            print(response.text[:500])
        else:
            print(f"File not accessible via CloudFront. Status code: {response.status_code}")
    except Exception as e:
        print(f"Error verifying CloudFront access: {e}")

if __name__ == "__main__":
    data = download_products()
    filtered = filter_products(data)
    upload_to_s3(filtered)
    verify_from_cloudfront()
