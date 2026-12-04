---
title: Qwen4-35B-A3B is out, and Hugging Face says it is built for local setups
excerpt: Alibaba's Qwen Team released a 35B-parameter multimodal mixture-of-experts model under Apache-2.0. Hugging Face's launch post covers the architecture, inference support and a reinforcement learning demo, but most of the benchmark numbers are in the model card, not the post.
date: 2026-12-04
published: 2026-12-04T06:15:43Z
tag: Models
cover: /public/resources/blog/qwen435ba3b-out-hugging-face-says-built.jpg
cover_alt: Misty lake reflects autumn trees and a forested hill under a pale, cloudy sky
cover_pos: center
cover_credit: https://pixabay.com/photos/lake-fog-autumn-autumn-nature-10349715/
---
Hugging Face has published a launch post for Qwen4-35B-A3B, a model from the Alibaba Qwen Team. The post says the model is [out on Hugging Face now](https://huggingface.co/blog/qwen4), with Apache-2.0 licensed weights. Hugging Face says it worked with the Qwen Team to ship day-0 support across several inference tools.

## The specs

According to the post, the model has about 35B main parameters, about 3.8B active per token, and about 20.5B per-layer n-gram embedding (PLE) parameters, for roughly 56B in total. It accepts text, image and video input, returns text, and has a 1M-token context window.

The post describes the text decoder as a four-layer pattern repeated ten times. Three layers use Gated DeltaNet, which keeps a fixed-size memory. The fourth uses what the Qwen Team calls Qwen Sparse Attention, which lets each token look back at selected tokens anywhere in the context. The post also describes a PLE table in the second decoder layer, where each token reads 16 rows.

## Running it

The post lists BF16, FP8, OMLX and GGUF checkpoints. For llama.cpp, it names three quantized GGUF versions: Q4_K_M, Q6_K and Q8_0. It says MTP speculative decoding works out of the box. With 3 draft tokens, Hugging Face reports a 22% gain in generation speed on an Apple Silicon M5 using the Q4 quant. That is one hardware setup, reported by the people who ran it.

In transformers, reasoning effort takes "xhigh", "high", "low" or "off", and defaults to high. The post includes code for text, image, video and tool calling. For SGLang and vLLM, it points readers to those projects' own docs instead of giving commands.

## Benchmarks

The post says the Qwen Team published benchmarks in the model card, and Hugging Face selected some "community favorites". It says the model is comparable to the much larger Qwen 3.8 Flash Next, and better on some tasks. The scores themselves are not in the post's text, so comparisons need the model card.

## The cyber demo

The post also walks through a training recipe that uses TRL's AsyncGRPOTrainer to teach a LoRA adapter to triage security alerts. On 12 held-out tasks, the base model passed 4, the update-50 adapter passed 6, and the update-100 adapter passed 3. The post says the earlier checkpoint did best on this sample, even as overall training reward rose. Twelve tasks is a small sample.

## My read

The architecture details are the most specific part of the post, and they are useful if you want to understand how the model works. The benchmark claims are the Qwen Team's, and the post does not show the numbers in its text. The local-performance claim rests on one hardware test.

The 12-task result is the most useful warning in the post. A checkpoint that scored higher on training reward did worse on the held-out check. If you pick a model for a specific job, check the model card, then run your own tests on your own tasks before you trust the results.
---
