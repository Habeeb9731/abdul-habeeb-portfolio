---
title: Thinking Machines' real-time model is out, but most developers are on a waitlist
excerpt: Inkling Interaction listens and talks at the same time and can pass tasks to background agents. The company's own benchmarks show a narrow lead over Google's Gemini 4 Live, and developers can't build on it yet.
date: 2026-12-18
published: 2026-12-18T06:15:38Z
tag: Models
cover: /public/resources/blog/thinking-machines-realtime-model-out-most.jpg
cover_alt: An older woman holds a laptop showing two smiling older adults on a video call while a young child looks on
cover_pos: center
cover_credit: https://pixabay.com/photos/grandparents-grandchildren-remote-1131890/
---
Thinking Machines Lab (TML) has released a limited public preview of its real-time AI model, Inkling Interaction. [TechCrunch reports](https://techcrunch.com/2026/12/17/thinking-machines-launches-its-real-time-ai-model-in-limited-preview-about-seven-months-after-first-showing-it/) that the company first showed the model in spring, when it said a limited preview would come within months.

## What it does

Inkling Interaction handles voice, video and screen-sharing. It stays on continuously and decides from context whether to speak or stay quiet. It can also hand harder tasks to background agents while the conversation keeps going, according to the company.

The company's blog post includes two examples. In one, a tutor built by the learning platform Brilliant interrupts a "student" (a Brilliant employee) working through a math equation, steering him toward the answer rather than giving it. In the other, a spoken idea becomes a chart, a 3D model and a web page at the same time.

## Who can use it

People in the U.S. can try a free web demo now. Each session is capped at six minutes, and each person gets up to 15 sessions a day.

Developers who want to build products on the model have to join a waitlist. TML says it plans to open access to everyone in the coming months. It hasn't given a more specific date.

## The benchmarks

The company's own numbers put the model slightly ahead of Gemini 4 Live on a speech-to-speech index, 86.9 to 86.6. It is slower to start speaking, at about 0.55 seconds against 0.41. These are TML's benchmarks, and I haven't seen an independent test yet.

TML also lists its own limits. The model often waits until the user stops talking before it starts a task such as a lookup. In the web demo it checks video only once per second, so it can miss fast movement.

The new model is also larger, at about 410 billion parameters, up from 276 billion in May.

## The company around it

Wired reports that TML is raising money at a valuation of about $40 billion. That is below the $50 billion it was reportedly aiming for earlier. Several co-founders have left this year. Murati told Wired that the departures were "very painful."

Murati is also in the news for another reason. She is played by Monica Barbaro in *Artificial*, a film about the OpenAI turmoil of late 2023, when Murati briefly served as interim CEO. She told Wired's Steven Levy that she finds the portrayal "odd," and she said she did not betray anyone during that episode. The film opens next week.

## My read

A model that listens and talks at once is a real product direction, and the demo is a fair way to test it. But the claims that matter most for developers, such as how it compares with rivals and how it performs outside the company's own tests, can't be checked yet. With the API behind a waitlist, the first useful test is the one developers run after access opens. Until then, the benchmark lead is a number from the company, not a result anyone else has confirmed.
