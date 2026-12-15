---
title: IBM's ProgInf checks a model's answer inside a program, with gains measured by IBM
excerpt: IBM Research's Programmatic Inference has a trained model write a Python program with checks and retries around each model call. The reported gains on instruction-following tests come from IBM's own evaluation.
date: 2026-12-15
published: 2026-12-15T06:15:37Z
tag: Research
cover: /public/resources/blog/ibms-proginf-checks-models-answer-inside.jpg
cover_alt: Close-up of a dark screen displaying colorful PHP and HTML source code with line numbers
cover_pos: center
cover_credit: https://pixabay.com/photos/code-coding-computer-data-1839406/
---
Language models sometimes get the substance of a request right and still miss a checkable rule, such as a word limit, a row count, or a total that doesn't match a table. [IBM Research's post on Programmatic Inference](https://huggingface.co/blog/ibm-research/programmatic-inference) describes an approach that tries to catch these misses while the model is still answering.

## How it works

Programmatic Inference (ProgInf) has two parts. A Program Generator writes a Python program for each request, using Mellea, an open-source library for model calls, checks and repair. An Executor answers the program's model calls.

IBM says the generator is a LoRA adapter trained on Granite 4.1. The executor is the base Granite model, with no adapter or extra training. When a check fails, the program retries the related call with feedback, up to a fixed attempt budget. The endpoint returns the answer along with the code and a trace of which checks ran.

## What IBM reports

Across seven instruction-following benchmarks, IBM says ProgInf raises average scores by 4.7 points at 3B and 5.3 points at 8B, compared with the same models answering directly. It says 3B with ProgInf (42.1) reaches the average of direct 8B (41.0) on those seven.

Across all ten benchmarks, which add three capability probes, IBM reports the 3B average rising from 42.8 to 47.2 and the 8B average from 48.4 to 53.4.

The gains are not even. On TreB, ProgInf is slightly behind under the LLM-judge score, at -0.3 for 3B and -2.4 for 8B, and ahead under exact match. IBM says ProgInf helps most on requests that stack checkable requirements, such as counts, lengths, formats and several rules at once.

IBM also says local repair does real work. Holding the generated programs fixed, repair adds 2.3 points at 3B and 1.7 at 8B on instruction following. IBM says this matches Best-of-N and rejection sampling while generating fewer extra tokens.

## Limits

IBM's own caveats matter here. The trace shows which generated checks ran. It cannot show a requirement the program left out or misread. If the attempt budget runs out, the returned answer may still fail a check. The team also notes that each run of its hosted demo may generate a different program, so results can vary.

The evaluation is described in a preprint, and IBM says no benchmark appears in training. IBM says it plans to share the ProgInf adapter and a toolkit for running the endpoint, but the post gives no date for that.

## My read

The core idea is concrete. If a check fails, the program retries that one call, not the whole answer. That is easier to inspect than a model asked to critique its own output. The worked example, a table request where the first attempt returned only a header and the second passed both checks, shows the mechanism at small scale.

The numbers are the part I trust least until someone else runs them. They come from IBM's evaluation, and the TreB dip under the LLM judge shows the method doesn't win everywhere. For your own use, the question is whether the generator recognises the requirements in your requests. The trace can't reveal the ones it missed, so you would need your own test set to find out.
---
