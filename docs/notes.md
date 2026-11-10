
# What work has been already done

## Encoder

- Transformer encoders
- combine embeddings with traditinal ML algorithms

Meta Prompt Guard 2, ProtectAI

Limitation: semantic understanding

## Decoder only
- retain the LLM architecture but fine tuned to predict safety labels

Qwen3Guard, gpt-oss-safeguard

Limitation: not zero-shot adaptabilitiy of generalist LLMs

## Generalist LLM to analyse intent before processing

- Use LLM to classify intent before down stream processing
- Outputs binary Yes/no

Paper purposes a CoT reasoning to deconstruct intent, verify safety, self-reflect before commiting to verdict

Ensemble Model improve performance in Traditional ML, explore performance of ensemble of LLM judge

Ref: https://arxiv.org/pdf/2603.25176
