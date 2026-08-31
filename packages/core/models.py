from abc import ABC, abstractmethod
from typing import Any


class MLModel(ABC):
    """Interface for machine learning models used by agents."""

    @abstractmethod
    def predict(self, input_data: Any) -> Any:
        """Generate a prediction from the provided input."""
        raise NotImplementedError