from pyspark.sql.functions import col
class DataChecks:
    @staticmethod
    def check_nulls(df, column):
        return df.filter(col(column).isNull()).count()
