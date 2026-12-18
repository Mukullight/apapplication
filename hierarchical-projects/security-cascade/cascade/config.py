"""Where things live and which ports are used. Read once from the environment at start."""
import os
import pathlib

from pydantic import BaseModel, Field

HERE = pathlib.Path(__file__).resolve().parent.parent


class Settings(BaseModel):
    api_port: int = Field(8601, ge=1024, le=65535)
    web_port: int = Field(8600, ge=1024, le=65535)
    kaggle_user: str = "mukulnamagiri"
    kaggle_bin: pathlib.Path = HERE / ".venv/bin/kaggle"
    gpu: str = "NvidiaTeslaT4"  # Kaggle's T4 option gives two T4s; the investigator model is spread over both
    data_dir: pathlib.Path = HERE / "data"
    runs_dir: pathlib.Path = HERE / "runs"
    job_script: pathlib.Path = HERE / "kaggle/job.py"
    gpu_price_per_hour: float = 0.35  # what one T4 hour is taken to cost, for the cost figures


settings = Settings(
    **{key: value for key, value in {
        "api_port": os.environ.get("API_PORT"),
        "web_port": os.environ.get("WEB_PORT"),
        "kaggle_user": os.environ.get("KAGGLE_USER"),
    }.items() if value}
)


def kaggle_ready() -> bool:
    """Runs need a Kaggle token; everything else (catalog, data, fast monitors, the cascade designer) works without."""
    return bool(os.environ.get("KAGGLE_API_TOKEN"))
