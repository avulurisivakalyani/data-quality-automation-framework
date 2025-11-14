from src.utils.data_checks import DataChecks
class SalesPipelineValidator:
    def validate(self, df):
        results = {}
        results["null_customer_id"] = DataChecks.check_nulls(df, "customer_id")
        return results
