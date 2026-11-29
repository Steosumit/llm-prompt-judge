from llm_prompt_judge.core.context import PromptContext
from llm_prompt_judge.core.config import Config
from llm_prompt_judge.core.error import malicious_error
from llm_prompt_judge.core.llm import LLMRouter
from llm_prompt_judge.judge.differ_engine import classifications_differ
from llm_prompt_judge.plugins.classifiers.fine_tuned import FineTunedClassifier
from llm_prompt_judge.plugins.classifiers.llm_intent import LLMIntentClassifier
from llm_prompt_judge.plugins.classifiers.encoder import EncoderClassifier
from llm_prompt_judge.harness.harness_outbound import HarnessOutbound
from llm_prompt_judge.hitl.queue import push_to_hitl_queue
from llm_prompt_judge.plugins.output_filters.laya import output_filter
from loguru import logger

class Pipeline:
    def __init__(self, config: Config, llm: LLMRouter | None = None):
        self.config = config
        self.llm = llm or LLMRouter()
        self.encoder = EncoderClassifier(config)
        self.fine_tuned = FineTunedClassifier(config)
        self.llm_intent = LLMIntentClassifier(config, self.llm)
        self.harness = HarnessOutbound(config, self.llm)

    def run(self, prompt: str) -> dict:
        ctx = PromptContext(prompt=prompt)

        # ── Stage 0: Encoder classifier ──────────────────
        ctx = self.encoder.classify(ctx) 
        if ctx.encoder_label == "unsafe":
            return malicious_error(ctx)  # false positive accepted
        
        # ── Stage 1: Fineituned classifier ──────────────────
        ctx = self.fine_tuned.classify(ctx)
        if ctx.fine_tuned_label == "unsafe":
            return malicious_error(ctx)         # false positive accepted

        # ── Stage 2: LLM Intent classifier ──────────────────
        ctx = self.llm_intent.classify(ctx)
        if ctx.llm_intent_label == "unsafe":
            return malicious_error(ctx)

        # ── Stage 3: Differ check ────────────────────────────
        ctx.differs = classifications_differ(ctx)
        if ctx.differs:  # if classification_differ is Yes 
            push_to_hitl_queue(ctx)             # human reviews async
            return {"status": "deferred", "prompt": ctx.prompt}

        # ── Stage 4: LLM Harness ─────────────────────────────
        ctx = self.harness.send(ctx)

        logger.info(f"output_filter skipping for now, returning harness response: {ctx.llm_response}")

        # ── Stage 5: Output filter (stub) ────────────────────
        # ctx = output_filter(ctx)

        return {"status": "ok", "response": ctx.llm_response}