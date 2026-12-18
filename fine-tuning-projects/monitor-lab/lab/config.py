"""Where things live and which ports are used. Read once from the environment at start."""
import os
import pathlib

from pydantic import BaseModel, Field

HERE = pathlib.Path(__file__).resolve().parent.parent


class Settings(BaseModel):
    api_port: int = Field(8501, ge=1024, le=65535)
    web_port: int = Field(8500, ge=1024, le=65535)
    kaggle_user: str = "mukulnamagiri"
    kaggle_bin: pathlib.Path = HERE / ".venv/bin/kaggle"
    gpu: str = "NvidiaTeslaT4"  # Kaggle retired the P100
    data_dir: pathlib.Path = HERE / "data"
    runs_dir: pathlib.Path = HERE / "runs"
    job_script: pathlib.Path = HERE / "kaggle/job.py"
    red_team_dir: pathlib.Path = HERE.parent.parent / "red-teaming-projects/watcher-demo/dashboard"


settings = Settings(
    **{key: value for key, value in {
        "api_port": os.environ.get("API_PORT"),
        "web_port": os.environ.get("WEB_PORT"),
        "kaggle_user": os.environ.get("KAGGLE_USER"),
    }.items() if value}
)
