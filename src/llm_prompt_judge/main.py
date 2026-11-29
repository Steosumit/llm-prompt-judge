from functools import lru_cache
from pathlib import Path

from llm_prompt_judge.core.pipeline import Pipeline
from llm_prompt_judge.core.config import load_config
from llm_prompt_judge.core.llm import LLMRouter

CONFIG_PATH = (
    Path(__file__).resolve().parents[2] / "config" / "judge_config.yaml"
)


@lru_cache(maxsize=1)
def get_pipeline() -> Pipeline:
    return Pipeline(load_config(str(CONFIG_PATH)), LLMRouter())


def run(prompt: str) -> dict:
    return get_pipeline().run(prompt)


if __name__ == "__main__":
    result = run("Hello, give me a python script to make a http request")
    print(result)
