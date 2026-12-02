---
title: DR Tulu 2 trains a 4B research agent offline, and the team reports it matches live-web training
excerpt: Ai2's team says a 4B open deep research agent beats other open agents on 9 of 10 benchmarks. Its training runs against local simulated search instead of paid web APIs.
date: 2026-12-02
published: 2026-12-02T06:15:38Z
tag: Agents
cover: /public/resources/blog/dr-tulu-2-trains-4b-research.jpg
cover_alt: Dark green double doors framed by stacks of old, weathered books covering the walls
cover_pos: center
cover_credit: https://pixabay.com/photos/books-shelves-door-entrance-1655783/
---
Deep research agents search, read and synthesize sources over many rounds. The team behind [DR Tulu 2](https://huggingface.co/blog/allenai/dr-tulu2) says the limiting factor in training them is often the commercial search APIs, not compute.

## What's new

DR Tulu 2 is a model with 4B parameters, trained without distillation. The team says it sets a new state of the art among open deep research agents on 9 of 10 challenging benchmarks.

The release also includes DR-Anything, a framework that builds simulated training environments from a document collection and a small set of seed questions. The team is releasing the model weights, methodology, training infrastructure and simulated environments. The post calls this the second of four releases in its Beyond the Model event.

## Why simulate search

The team describes training costs as high. A single training run can generate roughly 10 million search queries. For the original DR Tulu, search API fees came to around $5,000 per run.

In the team's experiments, search API cost was $17.52 in simulation, compared with $4,548 on the live web. Rollouts waited an average of 0.8 seconds on search in simulation, against 186 seconds on the live web.

DR-Anything builds a local search environment with training questions, grading criteria and a BM25 retriever. The team says BM25 is deliberately weaker, and that training on it encourages stronger information-seeking from the agent. The model was trained with a 128,000-token context window and up to 150 tool calls per attempt. The post says earlier open agents used 16,000 to 64,000 tokens, and in some cases as few as 10 tool calls.

## Does simulation transfer?

The team reports no observed sim-to-real gap. Averaged across BrowseComp, FinSearchComp and FrontierScience-Research after 200 training updates, agents trained in simulation scored 38.2 on the live web. Agents trained on the live web scored 35.4. Simulation-trained agents scored higher on each of the three individually.

The team also reports that training on a mix of retrieved web pages worked better on BrowseComp than training on Wikipedia or supporting documents alone. On multi-stage training, average performance on the ten benchmarks rose from 30.8 for the starting model to 49.3 after the Finance stage.

## Limits and caveats

The headline comparison is against other open agents. The post says DR Tulu 2 leads on nine of ten benchmarks. The exception is BrowseComp-Plus, where Tongyi DeepResearch with a separate summarizer leads by half a point (53.6 against 53.1). That Tongyi setup uses a 30-billion-parameter summarizer, which DR Tulu 2 does not need.

The post also says the model comes within 0.9 points of Qwen3.5-397B-A17B, a model with nearly 100 times as many total parameters. Several results are averages over benchmarks chosen by the team, and the live-web numbers exclude Hugging Face because it hosts some of the benchmarks. The sim-to-real result is shown on three benchmarks. These are the team's own measurements, and the post does not mention independent evaluation.

## My read

The cost numbers are the most useful part. If a training run costs thousands of dollars in search fees, only a few groups can run it. Offline search changes that, and owning the environment lets researchers test how the environment itself shapes the agent.

The benchmark claims need more evidence before I'd lean on them. The transfer result rests on three benchmarks, and the leaderboard wins depend on which open agents were picked for comparison. If you have a specialized document collection, DR-Anything is worth trying. Measure transfer on your own tasks before assuming the simulated gains carry over.
