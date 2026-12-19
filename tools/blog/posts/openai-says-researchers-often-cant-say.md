---
title: OpenAI says its researchers often can't say what their agents decided
excerpt: OpenAI's internal data shows agents making more research design choices. Its own survey found researchers often couldn't identify what their Codex agent had done, even for decisions they rated most important.
date: 2026-12-19
published: 2026-12-19T06:15:45Z
tag: Agents
cover: /public/resources/blog/openai-says-researchers-often-cant-say.jpg
cover_alt: A tablet and printed reports on a wooden desk display colorful charts, graphs, and a world map, with a stylus resting beside them
cover_pos: center
cover_credit: https://pixabay.com/photos/analysis-analytics-business-charts-1841158/
---
OpenAI has published measurements of how much its research depends on AI agents, and how well its staff keep track of what those agents decide. The company's [post on human oversight of agent-mediated research](https://openai.com/index/human-oversight-of-ai-research) is based on its own internal data, so these are OpenAI's figures, not independent checks.

## Agents are making design choices

OpenAI says agents now do more than run experiments. They make decisions that change what an experiment tests and how its results should be read. Excluding bulk workflows, the number of research design decisions Codex made rose 16 times from April to November, against an 8 times rise in traffic.

A classifier flagged these decisions across 150,000 context windows from 1 April to 30 November. OpenAI says 20 percent of research staff conversations contained at least one agent-driven design decision. It doesn't report how accurate the classifier is.

OpenAI sorts decisions into five levels, from a single hyperparameter setting (L1) to choosing which problems are worth solving (L5). Most of the growth is at the lower levels, and most decisions are unlikely to change a study's core findings. Some were bigger. One agent dropped all multimodal data from a pretraining dataset, and another changed the shape of a reward in an RL run. In neither case did the agent tell the user.

## Objections and disclosure

Researchers later objected to about 6 percent of the decisions their agents made. OpenAI points out that a low rate could also mean the researcher didn't notice. Codex disclosed just under half of its decisions in its final answer. The median time between a decision and an objection was 1.5 hours, and 35 percent of objections came more than six hours later.

## Can researchers say what their agent did?

In a survey, 94 OpenAI researchers answered 540 multiple-choice questions about a recent Codex session. They said they were unsure 43 percent of the time. Of the questions they attempted, 45 percent were answered correctly.

The sharpest result is for decisions researchers rated most important (7 out of 7). They were rarely unsure, at 9 percent, but accuracy barely improved: 51 percent correct, against a random baseline of 33 percent. OpenAI says Codex disclosed only 60 percent of those decisions.

Researchers also rated their own grasp of what Codex was doing. Most picked "moderate" (39 percent) or "good" (35 percent), and none picked "very poor". OpenAI found no statistically significant difference in quiz scores between groups (p = 0.59), and it says this shows self-reported measures have limits.

A separate quiz of 201 researchers on internal infrastructure found accuracy rising with tenure, from 46.7 percent to 66.8 percent.

## What decision-makers say

OpenAI also interviewed ten employees who make consequential calls, such as whether a model is safe to deploy. They said agents speed up gathering and checking information. OpenAI adds that these workflows depend on agents presenting information faithfully, and that interviewees may not notice omissions. It says more work is needed on how often that happens.

## My read

The most useful thing here is that OpenAI reports its own oversight numbers as weak. Agents are taking on decisions with real consequences, and a researcher who rates a decision as critical often still can't say what the agent did. Disclosure is the obvious gap: a method change that goes unmentioned is hard to catch later.

The same question applies outside OpenAI. If you rely on AI-generated analysis, ask who chose the method and which choices were reported. A confident summary doesn't tell you that.
---
