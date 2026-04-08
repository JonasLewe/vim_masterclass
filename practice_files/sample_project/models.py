"""Data models and model registry for the pipeline."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Optional


@dataclass
class DataModel:
    """Represents a single data record in the pipeline."""

    id: int
    name: str
    value: float
    timestamp: datetime
    category: str
    metadata: dict[str, Any] = field(default_factory=dict)

    def is_valid(self) -> bool:
        return self.value >= 0 and bool(self.name)

    def age_days(self) -> int:
        delta = datetime.now() - self.timestamp
        return delta.days


@dataclass
class PredictionResult:
    """Holds the output of a model prediction."""

    model_name: str
    prediction: float
    confidence: float
    features: list[str] = field(default_factory=list)
    timestamp: datetime = field(default_factory=datetime.now)

    def is_confident(self, threshold: float = 0.8) -> bool:
        return self.confidence >= threshold

    def summary(self) -> str:
        return (
            f"{self.model_name}: prediction={self.prediction:.4f} "
            f"confidence={self.confidence:.2%}"
        )


class ModelRegistry:
    """Registry for managing named models.

    Stores model objects by name and provides lookup, listing,
    and deletion operations.
    """

    def __init__(self) -> None:
        self._models: dict[str, Any] = {}
        self._metadata: dict[str, dict[str, Any]] = {}

    def register(self, name: str, model: Any, metadata: Optional[dict] = None) -> None:
        """Register a model under the given name.

        Args:
            name: Unique name for the model.
            model: The model object to store.
            metadata: Optional metadata dictionary.

        Raises:
            ValueError: If a model with that name already exists.
        """
        if name in self._models:
            raise ValueError(f"Model '{name}' is already registered")
        self._models[name] = model
        self._metadata[name] = metadata or {}

    def get(self, name: str) -> Any:
        """Retrieve a registered model by name."""
        if name not in self._models:
            raise KeyError(f"Model '{name}' not found in registry")
        return self._models[name]

    def list_models(self) -> list[str]:
        """Return a sorted list of all registered model names."""
        return sorted(self._models.keys())

    def delete(self, name: str) -> None:
        """Remove a model from the registry."""
        if name not in self._models:
            raise KeyError(f"Model '{name}' not found in registry")
        del self._models[name]
        del self._metadata[name]


def serialize_model(model: DataModel) -> dict[str, Any]:
    """Convert a DataModel instance to a plain dictionary.

    Args:
        model: The DataModel to serialize.

    Returns:
        A dictionary suitable for JSON serialization.
    """
    return {
        "id": model.id,
        "name": model.name,
        "value": model.value,
        "timestamp": model.timestamp.isoformat(),
        "category": model.category,
        "metadata": model.metadata,
    }


def deserialize_model(data: dict[str, Any]) -> DataModel:
    """Reconstruct a DataModel from a plain dictionary.

    Args:
        data: Dictionary with model fields.

    Returns:
        A DataModel instance.
    """
    return DataModel(
        id=data["id"],
        name=data["name"],
        value=float(data["value"]),
        timestamp=datetime.fromisoformat(data["timestamp"]),
        category=data["category"],
        metadata=data.get("metadata", {}),
    )
