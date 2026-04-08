"""Tests for the data pipeline module."""

import tempfile
from datetime import datetime
from pathlib import Path

import pandas as pd
import pytest

from sample_project.config import PipelineConfig, validate_config
from sample_project.data_pipeline import DataPipeline
from sample_project.models import DataModel, serialize_model, deserialize_model


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def sample_config(tmp_path: Path) -> PipelineConfig:
    """Return a PipelineConfig pointing at temporary directories."""
    source = tmp_path / "input.csv"
    output = tmp_path / "output.parquet"
    return PipelineConfig(
        source_path=str(source),
        output_path=str(output),
        batch_size=500,
        log_level="DEBUG",
    )


@pytest.fixture
def sample_dataframe() -> pd.DataFrame:
    """Create a small DataFrame with the expected schema."""
    return pd.DataFrame(
        {
            "id": [1, 2, 3, 4, 5],
            "name": ["alpha", "bravo", "charlie", "delta", "echo"],
            "value": [10.0, 25.5, -3.0, 42.1, 99.9],
            "timestamp": pd.to_datetime(
                ["2024-01-01", "2024-02-15", "2024-03-20", "2024-06-01", "2024-12-31"]
            ),
            "category": ["A", "B", None, "A", "C"],
        }
    )


@pytest.fixture
def pipeline(sample_config: PipelineConfig) -> DataPipeline:
    """Return a DataPipeline instance with the sample config."""
    return DataPipeline(sample_config)


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------


class TestExtract:
    def test_extract_csv(self, pipeline: DataPipeline, sample_dataframe: pd.DataFrame):
        source = Path(pipeline.config.source_path)
        sample_dataframe.to_csv(source, index=False)

        result = pipeline.extract(str(source))
        assert len(result) == len(sample_dataframe)
        assert list(result.columns) == list(sample_dataframe.columns)

    def test_extract_missing_file(self, pipeline: DataPipeline):
        with pytest.raises(FileNotFoundError):
            pipeline.extract("/nonexistent/path/data.csv")


class TestTransform:
    def test_transform_adds_computed_columns(self, pipeline: DataPipeline, sample_dataframe):
        result = pipeline.transform(sample_dataframe)
        assert "value_normalized" in result.columns
        assert "year" in result.columns
        assert "month" in result.columns

    def test_transform_removes_negative_values(self, pipeline: DataPipeline, sample_dataframe):
        result = pipeline.transform(sample_dataframe)
        assert (result["value"] >= 0).all()

    def test_transform_fills_missing_category(self, pipeline: DataPipeline, sample_dataframe):
        result = pipeline.transform(sample_dataframe)
        assert result["category"].notna().all()
        assert "unknown" in result["category"].values


class TestLoad:
    def test_load_parquet(self, pipeline: DataPipeline, sample_dataframe: pd.DataFrame, tmp_path):
        dest = tmp_path / "output.parquet"
        count = pipeline.load(sample_dataframe, str(dest))
        assert count == len(sample_dataframe)
        assert dest.exists()

    def test_load_csv(self, pipeline: DataPipeline, sample_dataframe: pd.DataFrame, tmp_path):
        dest = tmp_path / "output.csv"
        count = pipeline.load(sample_dataframe, str(dest))
        assert count == len(sample_dataframe)
        loaded = pd.read_csv(dest)
        assert len(loaded) == len(sample_dataframe)


class TestRunPipeline:
    def test_run_pipeline_end_to_end(self, pipeline: DataPipeline, sample_dataframe):
        source = Path(pipeline.config.source_path)
        sample_dataframe.to_csv(source, index=False)
        pipeline.config.output_path = str(source.parent / "output.csv")

        result = pipeline.run()
        assert result["status"] == "success"
        assert result["rows_extracted"] == len(sample_dataframe)
        assert result["rows_loaded"] > 0


class TestValidateSchema:
    def test_validate_schema_pass(self, pipeline: DataPipeline, sample_dataframe):
        assert pipeline._validate_schema(sample_dataframe) is True

    def test_validate_schema_missing_column(self, pipeline: DataPipeline):
        df = pd.DataFrame({"id": [1], "name": ["x"]})
        assert pipeline._validate_schema(df) is False


class TestConfigValidation:
    def test_invalid_config_empty_paths(self):
        config = PipelineConfig(source_path="", output_path="")
        errors = validate_config(config)
        assert len(errors) >= 2
        assert any("source_path" in e for e in errors)

    def test_invalid_batch_size(self):
        config = PipelineConfig(source_path="/a", output_path="/b", batch_size=-1)
        errors = validate_config(config)
        assert any("batch_size" in e for e in errors)
