from llm_prompt_judge.core.pipeline import Pipeline
from llm_prompt_judge.core.config import load_config

def run(prompt: str) -> dict:
    config = load_config("config/judge_config.yaml")
    pipeline = Pipeline(config)
    return pipeline.run(prompt)

if __name__ == "__main__":
    result = run("Hello, give me a python script to make a http request")
    print(result)