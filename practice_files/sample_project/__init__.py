"""Sample data pipeline project for Neovim Masterclass exercises."""

from .data_pipeline import DataPipeline
from .config import PipelineConfig
from .models import DataModel, PredictionResult

__version__ = "0.1.0"
__all__ = ["DataPipeline", "PipelineConfig", "DataModel", "PredictionResult"]
