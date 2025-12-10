import pytest
import pandas as pd
import polars as pl
from edazer import Edazer

# ------------------------
# _validate_df
# ------------------------

def test_validate_df_accepts_pandas_df():
    df = pd.DataFrame({"a": [1, 2]})
    assert Edazer._validate_df(df) is None


def test_validate_df_accepts_polars_df():
    df = pl.DataFrame({"a": [1, 2]})
    assert Edazer._validate_df(df) is None


def test_validate_df_rejects_invalid_type():
    with pytest.raises(TypeError):
        Edazer._validate_df([1, 2, 3])  # not a DataFrame


# ------------------------
# pd_pl_conv
# ------------------------

def test_pd_pl_conv_pandas_to_polars():
    df = pd.DataFrame({"a": [1, 2]})
    converted = Edazer.pd_pl_conv(df)
    assert isinstance(converted, pl.DataFrame)
    assert converted.shape == (2, 1)


def test_pd_pl_conv_polars_to_pandas():
    df = pl.DataFrame({"a": [1, 2]})
    converted = Edazer.pd_pl_conv(df)
    assert isinstance(converted, pd.DataFrame)
    assert converted.shape == (2, 1)


# ------------------------
# __init__ backend handling
# ------------------------

def test_init_with_pandas_backend_from_pandas():
    df = pd.DataFrame({"x": [1, 2]})
    ed = Edazer(df, backend="pandas")
    assert isinstance(ed.df, pd.DataFrame)
    assert ed.backend == "pandas"


def test_init_with_pandas_backend_from_polars_converts():
    df = pl.DataFrame({"x": [1, 2]})
    ed = Edazer(df, backend="pandas")
    assert isinstance(ed.df, pd.DataFrame)


def test_init_with_polars_backend_from_pandas_converts():
    df = pd.DataFrame({"x": [1, 2]})
    ed = Edazer(df, backend="polars")
    assert isinstance(ed.df, pl.DataFrame)


def test_init_rejects_invalid_backend():
    df = pd.DataFrame({"x": [1]})
    with pytest.raises(ValueError):
        Edazer(df, backend="duckdb")


# ------------------------
# repr behavior
# ------------------------

def test_repr_with_name():
    df = pd.DataFrame({"a": [1]})
    ed = Edazer(df, name="TestDF")
    assert "Analyzer for the DataFrame: TestDF" in repr(ed)


def test_repr_without_name():
    df = pd.DataFrame({"a": [1]})
    ed = Edazer(df)
    # Should fall back to default object repr
    assert "Analyzer for the DataFrame:" not in repr(ed)


# ------------------------
# cols_with_dtype (pandas)
# ------------------------

def test_cols_with_dtype_pandas_normalized():
    df = pd.DataFrame({
        "a": [1, 2, 3],         # int
        "b": [1.0, 2.0, 3.0],   # float
        "c": ["x", "y", "z"]    # object
    })
    ed = Edazer(df, backend="pandas")

    result = ed.cols_with_dtype(["int", "float"])
    assert set(result) == {"a", "b"}


def test_cols_with_dtype_pandas_exact():
    df = pd.DataFrame({"a": [1, 2], "b": [1.2, 3.4]})
    ed = Edazer(df, backend="pandas")

    result = ed.cols_with_dtype(["int64"], exact=True)
    assert result == ["a"]


# ------------------------
# cols_with_dtype type validation
# ------------------------

def test_cols_with_dtype_invalid_dtype_arg():
    df = pd.DataFrame({"a": [1]})
    ed = Edazer(df)
    with pytest.raises(TypeError):
        ed.cols_with_dtype("not-a-list")
