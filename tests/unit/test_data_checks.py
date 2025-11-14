import pytest
from pyspark.sql import Row
from src.helpers.spark_session import get_spark
from src.utils.data_checks import DataChecks
spark = get_spark()
def test_check_nulls():
    df = spark.createDataFrame([Row(a=1), Row(a=None)])
    assert DataChecks.check_nulls(df, "a") == 1
