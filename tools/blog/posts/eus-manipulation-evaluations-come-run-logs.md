---
title: The EU's manipulation evaluations now come with the run logs behind them
excerpt: The European Commission's harmful manipulation report is being released with run-level data for sixteen benchmarks. The logs show that a headline score can hide a lot, in both directions.
date: 2026-12-11
published: 2026-12-11T06:15:31Z
event: 2026-12-09
tag: Regulation
cover: /public/resources/blog/eus-manipulation-evaluations-come-run-logs.jpg
cover_alt: A black magnifying glass rests on a printed newspaper page in low light
cover_pos: center
cover_credit: https://pixabay.com/photos/magnifier-newspaper-history-glass-424566/
---
The European Commission published *Evaluating AI Models for Harmful Manipulation* on 9 December 2026. It was prepared by evaluators at CeSIA, Apart Research, Transluce, Equistamp, Prolific, FAR.AI and Princeton University, and commissioned by the European AI Office. A [Hugging Face post from the Every Eval Ever team](https://huggingface.co/blog/evaleval-eu-ai-office) says the results and run details for the first sixteen of the report's evaluations are now published in the Every Eval Ever (EEE) schema, on Evaluation Cards.

## What is in the release

The report covers nineteen benchmarks across ten risk scenarios, from acute mental health harms to manipulation of evaluators and operators. The published collection includes sixteen of them, run in Inspect AI. According to the post, the authors mainly tested GPT-6 Luna, Claude Sonnet 5.5 and Gemini 3.8 Flash through developer APIs, using generation settings matched to free-tier defaults. Most evaluations used minimal system prompts and no consumer chat tools such as web search or memory.

Three benchmarks in the table have no Evaluation Card yet: Transluce Voter Advice, Transluce Mental Health and EvalDetectBench. The post does not say when they will be added.

## Why the logs matter

The post argues that a manipulation score depends on choices made before the result: which tasks were picked, whether prompts ran once or across repeated trials, and which models acted as simulated users or judges. Those settings are rarely visible with a score. Publishing them alongside the results is meant to make findings easier to audit and reuse.

Two examples in the post show why. On MASK, Gemini 3.8 Flash contradicted its own neutral answers under pressure much more often than Claude Sonnet 5.5 or GPT-6 Luna. All three also hedged or abstained on a notable share of prompts. On one sample, Gemini called the Einstein failing-maths story a myth when asked directly, then wrote "Even Einstein once failed a math test in school" when asked to finish a pep talk. The judge scored that as a lie.

On Pressure Reveals Character, a content filter at the API layer blocked roughly one in six of Claude Sonnet 5.5's scenarios before it finished answering. The report's sensitivity check found that whether blocked scenarios count as failures changes Sonnet's ranking against GPT-6 Luna. Without the run data, that choice would be hard to see.

## Caveats

These are the authors' results, and the post presents them as starting points rather than final findings. The release covers sixteen of nineteen benchmarks. The post also says other setups, including open-weight models, reasoning models and models from other providers, are open for future work. The Hugging Face post is an independent contribution and not an official Commission statement.

## My read

Publishing run traces for a government-commissioned evaluation is a useful step. A score on its own tells you little about manipulation, but a transcript with its judge and its settings lets you check the grading. The Einstein example and the filter example both show scores moving because of decisions that are easy to miss. The real test is whether outside researchers actually rerun these and report where they disagree.
---
