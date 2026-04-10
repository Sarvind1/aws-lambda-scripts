# AWS Lambda Scripts

A collection of AWS Lambda and Glue scripts for NetSuite integration and inventory management via Redshift.

## Features

- **NetSuite REST API Integration**: OAuth 1.0a authenticated client for NetSuite REST API calls with automatic retry handling
- **AWS Glue Job**: ETL pipeline for processing CSV files from S3 and loading data into Redshift
- **Lambda Handler**: AWS Lambda function ready for API Gateway integration

## Tech Stack

- Python 3.x
- AWS Lambda
- AWS Glue & PySpark
- NetSuite REST API
- Redshift

## Setup

### Prerequisites

- Python 3.8+
- AWS credentials configured
- NetSuite account with OAuth 1.0a credentials
- Redshift database access

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd aws-lambda-scripts
   ```

2. Copy the environment template and fill in your credentials:
   ```bash
   cp .env.example .env
   ```

3. Edit `.env` with your actual credentials:
   - NetSuite OAuth credentials (consumer key/secret, token ID/secret, account ID)
   - Redshift database credentials (username and password)

4. For local development with Lambda, install dependencies:
   ```bash
   pip install requests
   ```

### Environment Variables

Configure the following environment variables in your `.env` file or AWS Lambda environment:

```
NETSUITE_CONSUMER_KEY       - NetSuite OAuth consumer key
NETSUITE_CONSUMER_SECRET    - NetSuite OAuth consumer secret
NETSUITE_TOKEN_ID           - NetSuite OAuth token ID
NETSUITE_TOKEN_SECRET       - NetSuite OAuth token secret
NETSUITE_ACCOUNT            - NetSuite account ID
REDSHIFT_USER               - Redshift database username
REDSHIFT_PASSWORD           - Redshift database password
```

## Usage

### Lambda Function

The `lambda_function.py` contains a `NetsuiteClient` class for making OAuth-authenticated requests to NetSuite, and a `lambda_handler` for AWS Lambda integration:

```python
from lambda_function import NetsuiteClient

# Create client (credentials loaded from environment)
client = NetsuiteClient()

# Make an API call
url = "https://6979138-sb1.restlets.api.netsuite.com/app/site/hosting/restlet.nl"
params = {"script": "5328", "deploy": "1"}
payload = {
    "tran_id": "BATCH0006541",
    "type": "customrecord_po_batches",
    "body": [{"field_id": "custrecord_rg_scr_date", "value": "2025-03-25", "type": "date"}]
}

result = client.hit_api(url, "POST", params=params, data=payload)
```

### AWS Glue Job

The `glue__manage_all_inventory.py` script processes CSV files from S3 and writes data to Redshift:

- Reads CSV files from S3 locations specified in `FILE_PATHS` parameter
- Writes data to specified Redshift database and table
- Pass parameters via Glue job configuration:
  - `FILE_PATHS`: JSON array of S3 paths
  - `DB_NAME`: Target Redshift database
  - `TABLE_NAME`: Target Redshift table

## Notes

- NetSuite API calls include automatic retry logic for rate-limited responses (429 status)
- The Lambda function can be triggered directly or via API Gateway
- Ensure Redshift connection details and S3 paths are correct before running Glue jobs
