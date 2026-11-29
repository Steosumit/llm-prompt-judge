from pathlib import Path

import yaml
from litellm import ModelResponse, Router

DEFAULT_CONFIG_PATH = (
    Path(__file__).resolve().parents[3] / "config" / "litellm_config.yaml"
)


class LLMRouter:
    def __init__(self, config_path: str | Path = DEFAULT_CONFIG_PATH):
        self.router = self._load_router(Path(config_path))

    @staticmethod
    def _load_router(config_path: Path) -> Router:
        with config_path.open() as f:
            try:
                config = yaml.safe_load(f)
            except yaml.YAMLError as e:
                raise RuntimeError(
                    f"Error loading YAML configuration from {config_path}: {e}"
                )

        return Router(model_list=config["model_list"])

    def send(
        self,
        model_name: str,
        messages: list[dict[str, str]],
    ):
        return self.router.completion(model=model_name, messages=messages)
