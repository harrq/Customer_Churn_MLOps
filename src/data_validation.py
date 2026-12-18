import pandas as pd
import pandera.pandas as pa
import logging

from src.data_ingestion import load_data


logger = logging.getLogger(__name__)


# Define validation rules
schema = pa.DataFrameSchema({

    "customerID": pa.Column(
        str,
        unique=True,
        nullable=False
    ),

    "gender": pa.Column(
        str,
        pa.Check.isin(["Male", "Female"])
    ),

    "SeniorCitizen": pa.Column(
        int,
        pa.Check.isin([0, 1])
    ),

    "tenure": pa.Column(
        int,
        pa.Check.ge(0)
    ),

    "MonthlyCharges": pa.Column(
        float,
        pa.Check.ge(0)
    ),

    "TotalCharges": pa.Column(
        float,
        pa.Check.ge(0),
        nullable=True,
        coerce=True
    ),

    "Contract": pa.Column(
        str,
        pa.Check.isin([
            "Month-to-month",
            "One year",
            "Two year"
        ])
    ),

    "Churn": pa.Column(
        str,
        pa.Check.isin(["Yes", "No"])
    )

}, strict=False)


def validate_data(df: pd.DataFrame) -> pd.DataFrame:

    try:
        logger.info("Data validation started")

        df = df.copy()

        # Convert blank TotalCharges values into missing values
        if "TotalCharges" in df.columns:
            df["TotalCharges"] = df["TotalCharges"].replace(
                r"^\s*$",
                float("nan"),
                regex=True
            )

        # Validate dataset
        validated_df = schema.validate(df, lazy=True)

        # Check missing TotalCharges
        missing = validated_df["TotalCharges"].isna().sum()

        if missing > 0:
            logger.warning(
                f"TotalCharges contains {missing} missing values"
            )

        logger.info("Data validation successful")

        logger.info(
            f"Validated dataset shape: {validated_df.shape}"
        )

        return validated_df

    except pa.errors.SchemaErrors as error:

        logger.error("Data validation failed")

        logger.error(f"\n{error.failure_cases}")

        raise


if __name__ == "__main__":

    df = load_data()

    validated_data = validate_data(df)

    print(validated_data.head())