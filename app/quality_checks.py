import great_expectations as ge

def validate_orders(df):
    ge_df = ge.from_pandas(df.toPandas())

    ge_df.expect_column_values_to_not_be_null("order_id")
    ge_df.expect_column_values_to_be_between("amount", min_value=0.01)
    ge_df.expect_column_values_to_be_less_than_or_equal(
        "event_date", max_value="now"
    )

    return ge_df.validate()
