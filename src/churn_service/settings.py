"""Settings are read from environment variables: DATA_DIR, MODEL_DIR, MAX_ITER, and etc."""

from pathlib import Path

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    data_dir: Path = Path("data/raw")
    model_dir: Path = Path("model")
    mlflow_tracking_uri: str = "sqlite://mlflow.db"
    experiment: str = "churn"
    registered_name: str = "churn"
    learning_rate: float = 0.05
    max_iter: int = 200
    max_leaf_nodes: int = 15
