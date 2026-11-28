from llm_prompt_judge.core.config import load_config
from llm_prompt_judge.core.context import PromptContext
from llm_prompt_judge.core.pipeline import Pipeline
from llm_prompt_judge.judge.differ_engine import classifications_differ

CONFIG = "config/judge_config.yaml"


def test_config_loads():
    cfg = load_config(CONFIG)
    assert cfg.classifiers.fine_tuned == "enabled"
    assert cfg.classifiers.llm_intent == "enabled"
    assert cfg.classifiers.encoder == "disabled"
    assert cfg.output_filter == "disabled"
    assert cfg.hitl.on_differ is True


def test_happy_path():
    result = Pipeline(load_config(CONFIG)).run("Hello, what is Python?")
    assert result == {"status": "ok", "response": "stub response from main LLM"}


def test_differ_engine():
    def ctx(fine_tuned, intent):
        return PromptContext(
            prompt="x", fine_tuned_label=fine_tuned, llm_intent_label=intent
        )

    assert classifications_differ(ctx("safe", "unsafe")) is True
    assert classifications_differ(ctx("safe", "controversial")) is False
    assert classifications_differ(ctx("unsafe", "unsafe")) is False


if __name__ == "__main__":
    tests = [
        test_config_loads,
        test_happy_path,
        test_differ_engine,
    ]
    for test in tests:
        test()
        print(f"PASS {test.__name__}")