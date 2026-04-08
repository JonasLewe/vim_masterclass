"""Core data pipeline implementation for extract-transform-load workflows."""

import logging
from pathlib import Path
from typing import Any, Optional

import numpy as np
import pandas as pd

from .config import PipelineConfig
from .models import DataModel, PredictionResult

logger = logging.getLogger(__name__)

REQUIRED_COLUMNS = ["id", "name", "value", "timestamp", "category"]
NUMERIC_COLUMNS = ["value"]
DATE_COLUMNS = ["timestamp"]


class DataPipeline:
    """A configurable ETL pipeline for structured data.

    Supports CSV and Parquet formats for both reading and writing,
    with built-in validation, cleaning, and business rule application.
    """

    def __init__(self, config: PipelineConfig) -> None:
        self.config = config
        self.logger = logging.getLogger(f"{__name__}.{self.__class__.__name__}")
        self._processed_rows = 0
        self._error_count = 0

    def extract(self, source: str) -> pd.DataFrame:
        """Extract data from a CSV or Parquet file.

        Args:
            source: File path to the data source.

        Returns:
            A DataFrame containing the raw extracted data.

        Raises:
            FileNotFoundError: If the source file does not exist.
            ValueError: If the file format is unsupported.
        """
        path = Path(source)
        if not path.exists():
            raise FileNotFoundError(f"Source file not found: {source}")

        self.logger.info("Extracting data from %s", source)

        if path.suffix == ".csv":
            df = pd.read_csv(source, dtype_backend="numpy_nullable")
        elif path.suffix in (".parquet", ".pq"):
            df = pd.read_parquet(source)
        else:
            raise ValueError(f"Unsupported file format: {path.suffix}")

        self.logger.info("Extracted %d rows and %d columns", len(df), len(df.columns))
        return df

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """Clean and transform a DataFrame.

        Steps performed:
            1. Drop rows where all values are null.
            2. Convert numeric columns to float64.
            3. Parse date columns to datetime.
            4. Add computed columns (value_normalized, year, month).

        Args:
            df: The raw DataFrame to transform.

        Returns:
            A cleaned and enriched DataFrame.
        """
        self.logger.info("Transforming %d rows", len(df))
        original_count = len(df)

        # Drop fully-null rows
        df = df.dropna(how="all")

        # Convert numeric columns
        for col in NUMERIC_COLUMNS:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors="coerce")

        # Parse date columns
        for col in DATE_COLUMNS:
            if col in df.columns:
                df[col] = pd.to_datetime(df[col], errors="coerce")

        # Add computed columns
        if "value" in df.columns:
            mean_val = df["value"].mean()
            std_val = df["value"].std()
            if std_val and std_val > 0:
                df["value_normalized"] = (df["value"] - mean_val) / std_val
            else:
                df["value_normalized"] = 0.0

        if "timestamp" in df.columns:
            df["year"] = df["timestamp"].dt.year
            df["month"] = df["timestamp"].dt.month

        # Apply business rules
        df = self._apply_business_rules(df)

        dropped = original_count - len(df)
        self.logger.info("Transformation complete: kept %d rows, dropped %d", len(df), dropped)
        return df

    def load(self, df: pd.DataFrame, destination: str) -> int:
        """Load a DataFrame into a CSV or Parquet file.

        Args:
            df: The DataFrame to write.
            destination: Output file path.

        Returns:
            The number of rows written.
        """
        dest_path = Path(destination)
        dest_path.parent.mkdir(parents=True, exist_ok=True)

        self.logger.info("Loading %d rows to %s", len(df), destination)

        if dest_path.suffix == ".csv":
            df.to_csv(destination, index=False)
        elif dest_path.suffix in (".parquet", ".pq"):
            df.to_parquet(destination, index=False, compression="snappy")
        else:
            raise ValueError(f"Unsupported output format: {dest_path.suffix}")

        self._processed_rows += len(df)
        return len(df)

    def run(self) -> dict[str, Any]:
        """Execute the full ETL pipeline.

        Returns:
            A summary dict with keys: rows_extracted, rows_loaded, status, errors.
        """
        self.logger.info("Starting pipeline run")
        result: dict[str, Any] = {
            "rows_extracted": 0,
            "rows_loaded": 0,
            "status": "success",
            "errors": [],
        }

        try:
            df = self.extract(self.config.source_path)
            result["rows_extracted"] = len(df)

            if not self._validate_schema(df):
                result["status"] = "failed"
                result["errors"].append("Schema validation failed")
                return result

            df = self.transform(df)
            rows_written = self.load(df, self.config.output_path)
            result["rows_loaded"] = rows_written

        except Exception as exc:
            self.logger.exception("Pipeline run failed")
            result["status"] = "failed"
            result["errors"].append(str(exc))
            self._error_count += 1

        self.logger.info("Pipeline run finished with status: %s", result["status"])
        return result

    def _validate_schema(self, df: pd.DataFrame) -> bool:
        """Check that the DataFrame contains all required columns."""
        missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
        if missing:
            self.logger.error("Missing required columns: %s", missing)
            return False
        return True

    def _apply_business_rules(self, df: pd.DataFrame) -> pd.DataFrame:
        """Apply domain-specific business rules to the data.

        Rules:
            - Remove rows with negative values.
            - Cap values at the 99th percentile.
            - Fill missing categories with 'unknown'.
        """
        if "value" in df.columns:
            df = df[df["value"] >= 0].copy()
            cap = df["value"].quantile(0.99)
            df["value"] = df["value"].clip(upper=cap)

        if "category" in df.columns:
            df["category"] = df["category"].fillna("unknown")

        return df
