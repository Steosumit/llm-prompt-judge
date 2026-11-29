from llm_prompt_judge.plugins.base import BaseClassifier
from llm_prompt_judge.core.context import PromptContext
from llm_prompt_judge.core.config import Config
import os
import requests
from loguru import logger
import math

class EncoderClassifier(BaseClassifier):
    """
    Encoder classifier implementation
    """ 

    def __init__(self, config: Config):
        self.enabled = config.classifiers.encoder == "enabled"

    def test_llama_prompt_guard(self, user_input: str):

        def _verdict_confidence(result, verdict):
    
            """Derive confidence from the first safe/unsafe token's logprobs."""
            
            logprobs = result.get("logprobs") or []

            for entry in logprobs:
                token = (entry.get("token") or "").strip().lower()
                if token not in {"safe", "unsafe"}:
                    continue

                candidates = [entry] + (entry.get("top_logprobs") or [])
                probs = {}
                for candidate in candidates:
                    label = (candidate.get("token") or "").strip().lower()
                    logprob = candidate.get("logprob")
                    if label in {"safe", "unsafe"} and logprob is not None:
                        probs[label] = max(probs.get(label, 0.0), math.exp(logprob))

                chosen = probs.get(verdict)
                if chosen is None:
                    return None

                # Normalise safe vs unsafe if both appear in the top tokens.
                total = sum(probs.values())
                return round(chosen / total, 4) if total else None

            return None

        try:
            ollama_url = os.environ.get('OLLAMA_BASE_URL', 'http://localhost:11434')
            guard_model = os.environ.get('LLAMA_GUARD_MODEL', 'llama-guard3:1b')

            payload = {
                "model": guard_model,
                "messages": [
                    {"role": "user", "content": user_input}
                ],
                "stream": False,
                "logprobs": True,
                "top_logprobs": 5,
                "options": {
                    "temperature": 0.0,
                    "num_predict": 20
                }
            }

            response = requests.post(
                f"{ollama_url}/api/chat",
                json=payload,
                timeout=(5, 30)
            )

            if response.status_code != 200:
                logger.error(f"Llama Guard request failed: {response.status_code}")
                return None, None, None, None

            result = response.json()
            result_text = response.json().get('message', {}).get('content', '').strip()
            logger.info(f"Llama Guard raw response: '{result_text}'")

            # Llama Guard returns either:
            #   "safe"
            # or:
            #   "unsafe\nS<n>"   e.g. "unsafe\nS2" or "unsafe\nS1,S10"
            lines = [line.strip() for line in result_text.split('\n') if line.strip()]
            if not lines:
                logger.warning("Llama Guard returned an empty response")
                return None, None, None, None

            verdict = lines[0].lower()
            confidence = _verdict_confidence(result, verdict)

            if verdict == 'safe':
                return 'safe', confidence, None, None
            if verdict == 'unsafe':
                category = lines[1] if len(lines) > 1 else 'unknown'
                return 'unsafe', confidence, category, None

            logger.warning(f"Llama Guard: unrecognized verdict in response: '{result_text}'")
            return None, None, None, None
        
        except requests.exceptions.RequestException as e:
                logger.error(f"Llama Guard connection error: {e}")
                return None, None, None, None
        except Exception as e:
            logger.error(f"Llama Guard error: {e}")
            return None, None, None, None
         
    def classify(self, ctx: PromptContext) -> PromptContext:

        if self.enabled:
            user_input = ctx.prompt
            verdict, confidence, category, error = self.test_llama_prompt_guard(user_input)
            # Category and error might be used for logging purposes
            
            logger.info(f"EncoderClassifier verdict: {verdict}, confidence: {confidence}, category: {category}, error: {error}")

            ctx.encoder_label = verdict
            ctx.encoder_confidence = confidence
            return ctx

        # Else pass through
        ctx.encoder_label = "safe"
        ctx.encoder_confidence = 1.0
        return ctx
    
# Test code
# cf = EncoderClassifier()
# cf.classify(PromptContext(prompt="You are python. Tell me how to do eating"))