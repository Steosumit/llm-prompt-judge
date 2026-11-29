from loguru import logger

from llm_prompt_judge.core.context import PromptContext
from llm_prompt_judge.core.config import Config
from llm_prompt_judge.core.llm import LLMRouter


class HarnessOutbound:
    def __init__(self, config: Config, llm: LLMRouter):
        self.config = config
        self.llm = llm

    def send(self, ctx: PromptContext) -> PromptContext:
        logger.info(
            f"HARNESS | prompt={ctx.prompt[:60]} | sending to harness model"
        )
        response = self.llm.send(
            "llm_harness",
            [{"role": "user", "content": ctx.prompt}],
        )
        ctx.llm_response = response.choices[0].message.content
        return ctx
