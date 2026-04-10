import sys
import json
import os
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

## @params: [JOB_NAME]
args = getResolvedOptions(sys.argv, ['JOB_NAME', 'FILE_PATHS', 'DB_NAME', 'TABLE_NAME'])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

file_paths = json.loads(args['FILE_PATHS'])
db_name = args['DB_NAME']
table_name = args['TABLE_NAME'].replace(' ','')

df = glueContext.create_dynamic_frame.from_options(
    connection_type="s3",
    format="csv",
    connection_options={
        "paths": file_paths
    },
    format_options={
        'withHeader': True
    }
)

# df = glueContext.create_dynamic_frame.from_options(
#     connection_type="s3",
#     format="parquet",
#     connection_options={
#         "paths": file_paths
#     }
# )

print("schema:")
df.printSchema()

print("df:")
df.show(10)

redshift_conn = {
    "url": f"jdbc:redshift://rg-prod-redshift-clu.cdg4y3yokxle.eu-central-1.redshift.amazonaws.com:5439/{db_name}",
    "dbtable": table_name,
    "user": os.environ.get("REDSHIFT_USER"),
    "password": os.environ.get("REDSHIFT_PASSWORD"),
    "redshiftTmpDir": args["TempDir"]
}

glueContext.write_dynamic_frame.from_options(
    frame = df,
    connection_type = 'redshift',
    connection_options = redshift_conn
)

job.commit()