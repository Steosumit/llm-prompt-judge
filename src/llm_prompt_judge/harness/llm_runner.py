from llm_prompt_judge.core.context import PromptContext
from llm_prompt_judge.core.config import Config
from loguru import logger

# This is the output that goes to the harness endpoint
def run_harness(ctx: PromptContext, config: Config) -> PromptContext:
    # TODO: replace with real LiteLLM call
    # import litellm
    # response = litellm.completion(
    #     model=config.llm["model"],
    #     messages=[{"role": "user", "content": ctx.prompt}]
    # )
    # ctx.llm_response = response.choices[0].message.content

    logger.info(f"HARNESS | prompt={ctx.prompt[:60]} | sending to the harness endpoint")

    ctx.llm_response = "stub response from main LLM"   # stub for now
    return ctx