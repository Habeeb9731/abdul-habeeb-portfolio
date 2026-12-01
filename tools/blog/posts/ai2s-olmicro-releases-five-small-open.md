---
title: Ai2's Olmicro releases five small open models, but its memory and accuracy claims are its own
excerpt: Ai2 has released five open base models from 275 million to 2.7 billion parameters, with training data and checkpoints. Its accuracy, memory and post-training results come from its own evaluations.
date: 2026-12-01
published: 2026-12-01T06:15:48Z
tag: Models
cover: /public/resources/blog/ai2s-olmicro-releases-five-small-open.jpg
cover_alt: Close-up of a microscope objective lens above a illuminated stage on a blue background
cover_pos: center
cover_credit: https://pixabay.com/photos/analysis-biochemistry-biologist-2030265/
---
Ai2 has released [Olmicro](https://huggingface.co/blog/allenai/olmicro), a suite of five fully open base language models ranging from 275 million to 2.7 billion parameters. The company says they are meant for researchers and developers who want to study or adapt language models on modest hardware.

The release is modeled on Pythia, a widely used suite from 2023 that shared one training recipe across sizes and published intermediate checkpoints. Ai2 says Pythia's largest model scores around chance on MMLU and supports only a 2,048-token context. Olmicro keeps the consistent-recipe approach and extends the context to 64K tokens.

## What's in the release

All five sizes use a hybrid architecture. It is 80% recurrent Gated DeltaNet layers and 20% full attention, building on Ai2's Olmo Hybrid. Ai2 also removed positional encodings, which it says simplifies long-context extension.

Ai2 is releasing the models, 1,707 intermediate checkpoints, training data, code and evaluation results. Pretraining uses between 423 billion and 5.07 trillion tokens, depending on size, followed by mid-training and long-context extension. Ai2 says the smallest model takes about a day on one eight-GPU node. The 2.7B model takes about a week on 16 nodes.

## Accuracy: competitive, not leading

Ai2 compared the models with 37 other open base models on OlmoBaseEval, a benchmark suite it introduced with Olmo 3. Its 2.7B model averages 56.5, close to SmolLM3 3B at 56.7. Ai2 says the 2.7B model used 5.27 trillion training tokens, against 11.2 trillion for SmolLM3.

Ai2 also says Olmicro trails some base models that put more emphasis on math and code. Its own estimate of compute puts only Falcon-H1 ahead at a similar budget, among non-distilled models with published token counts.

## Memory for long inputs

Ai2 estimates that at 65,536 tokens, the 2.7B model needs 1.55 GiB of context memory. It gives 7.50 GiB for an equivalent all-attention model, 4.50 GiB for SmolLM3 3B and 7.00 GiB for Llama 3.2 3B.

At 32,768 tokens, Ai2 says Qwen3.5, Gemma 4 and Granite 4.0 H score higher on aggregate long-context results at similar or lower memory cost. It says the 2.7B model does better than Qwen3.5 4B and Gemma 4 E4B on long-document question answering and in-context learning.

## Post-training results

Ai2 ran reinforcement learning directly on the base models for math. It says this at least doubled MATH-500 accuracy across all five sizes in 400 steps. The 2.7B model went from 37.4% to 77.3%. Its AIME 2026 pass@1 rose from 1.5% to 14.5%.

Ai2 also fine-tuned the models on Dolci 3 Think SFT data, the dataset behind Olmo 3's reasoning training. It reports 35% on AIME 2026 for the 2.7B model, against 38.9% for Qwen3.5 4B.

## My read

The most useful part is the openness. Public checkpoints across training, plus a consistent recipe across sizes, is what made Pythia useful for research, and a 275M model that takes about a day on one node is a realistic thing to experiment with.

The numbers need care. Nearly every comparison here is Ai2's own run, on Ai2's own benchmark, and the memory figures are estimates. Matching SmolLM3 3B on average is a fair result, but it isn't a lead. If you're picking a model for a real task, test it on that task first.
