import sqlalchemy as sa
import pandas as pd
import pytest

DB_PATH = "data/titanic.db"
engine = sa.create_engine(f"sqlite:///{DB_PATH}")


def query(sql):
    with engine.connect() as conn:
        return pd.read_sql(sql, conn)


def test_row_count():
    result = query("SELECT COUNT(*) AS count FROM passengers")
    assert result['count'][0] > 0
    print(f"Total row: {result['count'][0]}")


def test_no_null_ages():
    result = query(
        "SELECT COUNT(*) as count FROM passengers WHERE age IS NULL")
    assert result['count'][0] == 0
    print("No Null ages")


def test_valid_survived_values():
    result = query("SELECT DISTINCT survived FROM passengers")
    values = result['survived'].tolist()
    assert set(values).issubset({0, 1})
    print(f"Valid survived values {values}")


def test_fare_not_negative():
    result = query("SELECT COUNT(*) as count FROM passengers WHERE fare < 0")
    assert result['count'][0] == 0
    print("No negative fares")


def test_valid_pclass():
    result = query("SELECT DISTINCT pclass FROM passengers ORDER BY pclass")
    values = result['pclass'].tolist()
    assert set(values).issubset({1, 2, 3})
    print(f"Valid pclass values {values}")

