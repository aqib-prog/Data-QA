import pandas as pd
import sqlalchemy as sa
import os

# Extract


def extract(filepath: str) -> pd.DataFrame:
    """Extract data from a CSV file"""
    print(f"Extracting data from {filepath}")
    df = pd.read_csv(filepath)
    print(f"Extracted {len(df)} rows, {len(df.columns)} columns")
    return df


# Transform
def transform(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and transform the data"""
    print("Transforming data")

    # Standardize column names
    df.columns = df.columns.str.lower().str.strip()

    # Fill missing age with median
    df['age'].fillna(df['age'].median(), inplace=True)

    # Fill embarked with mode
    df['embarked'].fillna(df['embarked'].mode()[0], inplace=True)

    # Drop cabin
    df.drop(columns=['cabin'], inplace=True)

    # Drop remaining nulls
    df.dropna(inplace=True)

    print(f"After transform: {len(df)} rows")
    return df


def load(df: pd.DataFrame, db_path: str) -> None:
    """Load data into SQLite database"""
    print(f"Loading data into {db_path}")
    engine = sa.create_engine(f"sqlite:///{db_path}")
    df.to_sql("passengers", engine, if_exists="replace", index=False)
    print("Load complete")


if __name__ == "__main__":
    df = extract("data/titanic.csv")
    df = transform(df)
    load(df, "data/titanic.db")

    
