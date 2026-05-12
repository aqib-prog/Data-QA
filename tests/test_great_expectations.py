import pandas as pd
import great_expectations as gx


def test_data_quality():
    df = pd.read_csv("data/titanic.csv")

    context = gx.get_context()

    ds = context.data_sources.add_pandas("titanic")
    asset = ds.add_dataframe_asset("passengers")
    batch = asset.add_batch_definition_whole_dataframe("my_batch")

    suite = context.suites.add_or_update(
        gx.ExpectationSuite(name="titanic_suite")
    )

    suite.add_expectation(
        gx.expectations.ExpectColumnValuesToNotBeNull(column="Name")
    )
    suite.add_expectation(
        gx.expectations.ExpectColumnValuesToBeInSet(
            column="Survived", value_set=[0, 1]
        )
    )

    validation = context.validation_definitions.add_or_update(
        gx.ValidationDefinition(
            name="titanic_validation",
            data=batch,
            suite=suite
        )
    )

    results = validation.run(batch_parameters={"dataframe": df})
    assert results["success"] == True
    print("All expectations passed!")
