from src.pipelines.sales_pipeline_validator import SalesPipelineValidator
from src.helpers.spark_session import get_spark
from pyspark.sql import Row
def test_sales_pipeline():
    spark = get_spark()
    df = spark.createDataFrame([Row(sales_id=1, customer_id=10)])
    validator = SalesPipelineValidator()
    results = validator.validate(df)
    assert results["null_customer_id"] == 0
