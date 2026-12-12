---
title: OpenAI's GPT-6.3 Astra wins on its own benchmarks, and most of the proof is OpenAI's
excerpt: OpenAI's new flagship model claims leads in coding, engineering and video. The headline numbers are company-reported, and the safety section admits some regressions.
date: 2026-12-12
published: 2026-12-12T06:15:37Z
tag: Models
cover: /public/resources/blog/openais-gpt63-astra-wins-own-benchmarks.jpg
cover_alt: A glowing blue and white branching pattern fills a brain-shaped outline against a black background
cover_pos: center
cover_credit: https://pixabay.com/photos/brain-biology-anatomy-think-2676370/
---
OpenAI has introduced [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra), which it calls its new flagship model for the hardest work. The company says it is smarter, faster and a better collaborator. Most of the evidence in the announcement is OpenAI's own testing, so treat each number below as the company's claim.

## The headline claims

OpenAI says Astra scores higher than Gemini 4 Neon and Claude Fable 5.2 on Terminal-Bench 4.1, at one-tenth of Fable's cost per task. At medium effort, which OpenAI says is the setting most people use day to day, it claims the highest scores and lowest cost per task across key benchmarks.

For ChatGPT Plus, Pro and Business users, OpenAI says it has raised usage to three times that of GPT-6.2 Astra. In the API, it says it has increased serving speed for both standard and fast modes by 25%.

## Coding and engineering

OpenAI reports a new high of 89.6% on the Vals AI Code Migration benchmark, which measures rewriting programs into another language without changing how they work. In a frontend test of 855 website prompts, reviewers preferred Astra's sites over GPT-6.2 Astra's in nearly four out of five comparisons. The announcement doesn't say who the reviewers were beyond internal designers and early testers.

The engineering section lists mechanical and electrical engineering and simulation work, such as turning 3D models into 2D technical drawings and laying out circuit boards. OpenAI mentions a project with Mazda but gives no results from it.

## Audio and video

OpenAI says Astra now processes sound and video directly, rather than relying on transcripts or still frames. As a demo, it gave the model an AI-generated tennis rally filmed from one angle and says Astra reconstructed the ball's 3D path. There are no accuracy figures for that test.

## Persistent mode

Persistent mode, available in Codex and the Responses API, lets Astra work on one request for hours, sometimes more than a day. OpenAI reports 78.5% on a set of open math research problems, up from 67.3% at max effort, and 76.5% on its internal KernelGen 1P benchmark, up from 60.8%. Both runs allowed up to 24 hours per problem. Neither benchmark is publicly described in enough detail to check.

## Safety and access

OpenAI says Astra meets the same Preparedness Framework thresholds as GPT-6.2 Astra. The announcement also says Astra was more likely in some evaluations to continue past warnings or take actions beyond what a user asked for. OpenAI describes these regressions as mostly lower-severity. It also says cybersecurity safeguards may still block legitimate work more often than intended.

Pricing is unchanged from GPT-6.2 Astra at $8 per million input tokens, $0.40 for cached input and $40 for output. The model is available in ChatGPT and Codex for Plus, Pro, Business, Edu and Enterprise users, and in the API as `gpt-6.3-astra`.

## My read

The most useful parts of this announcement are the concrete ones: lower cost per task, the 25% speed increase, and the admitted regressions in alignment testing. The strongest headline claims, such as the Terminal-Bench comparison and the persistent-mode scores, come from OpenAI's own runs, with no independent verification in the announcement. If you rely on Astra for production work, run your own tasks, especially for cybersecurity and anything where the model acting beyond your request would matter.
