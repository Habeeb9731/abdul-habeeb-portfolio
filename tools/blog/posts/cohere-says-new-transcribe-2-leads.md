---
title: Cohere says its new Transcribe 2 leads open models, and adds a 450M model for devices
excerpt: Cohere's updated open transcription model adds timestamps, language detection and a clean-text mode. A new Nano version with 450 million parameters is built to run on consumer hardware.
date: 2026-12-08
published: 2026-12-08T06:15:32Z
tag: Models
cover: /public/resources/blog/cohere-says-new-transcribe-2-leads.jpg
cover_alt: Black condenser microphone in a shock mount in front of a blurred audio editing timeline with blue waveforms
cover_pos: center
cover_credit: https://pixabay.com/photos/microphone-audio-recording-podcast-338481/
---
Speech recognition is one of the areas where open models are catching up fast. Cohere, the Canadian AI company, has added to that push. [Its new transcription release, Transcribe 2](https://techcrunch.com/2026/12/07/cohere-updates-its-open-source-transcription-model-launches-a-nano-version/), came out on a Monday, alongside a smaller Nano version.

## What changed

Cohere's first transcription model arrived in March with support for 14 languages. An Arabic version followed in July. Transcribe 2 keeps the 2-billion-parameter size of its predecessor, but Cohere says it has a lower word error rate. No specific word error rate figures were disclosed with the launch, so the improvement can't be measured from what's been published.

The update also adds three features:

- **Word-level timestamps**, which mark when each word is spoken.
- **Automatic language detection**, so users don't have to set the language first.
- **Verbatim and clean modes.** Verbatim keeps every filler word and false start. Clean removes them, which suits dictation.

Cohere points to dictation apps such as Superwhisper, Handy and TypeWhisper as the use case for clean mode. Those apps let people plug in their own models.

## The leaderboard claim

Cohere says Transcribe 2 is the highest-ranked open model on Hugging Face's OpenASR leaderboard. It also says the model beats ElevenLabs' Scribe v3, a closed commercial model. Those are the company's claims. I haven't seen the scores behind them, so check the leaderboard directly if the ranking matters for your choice.

Cohere also says the model was trained to cope with background noise, far-field speech, and echo. Again, that's a claim without published test results in the coverage.

## Nano

The new Nano version has 450 million parameters and is designed to run on consumer devices. That's the detail most relevant if you want transcription that never leaves your machine. Accuracy numbers for Nano weren't part of the announcement, so you'd need to test it on your own audio before relying on it.

## The wider field

Open transcription is getting crowded. Nvidia released Nemotron Transcribe 3.5 in October with support for 40 languages. Google added its Gemma on-device models to its AI Edge Gallery app in November. Startups such as Underdog are releasing open text-to-speech models too.

The practical benefit is choice. Developers can pick a model based on cost, speed, and how audio data is handled, rather than sending every recording to a hosted API.

## My read

Cohere's leaderboard claim is the headline, and it's the part I'd treat most cautiously until independent numbers are in hand. The features that matter most day to day are the ones you can check quickly: automatic language detection, word timestamps, and whether clean mode cuts the filler words cleanly in your own dictation. If you already use a local dictation app, Nano is worth a test on a few real recordings, including noisy ones. Don't pick a model from a launch post alone.
