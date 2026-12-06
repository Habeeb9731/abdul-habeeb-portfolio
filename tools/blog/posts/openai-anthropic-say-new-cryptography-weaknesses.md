---
title: OpenAI and Anthropic say the new cryptography weaknesses aren't an immediate threat
excerpt: US security agencies and a group of tech companies have responded to recent cryptography research. The companies say the weaknesses are not an immediate threat, but they have not published the details.
date: 2026-12-06
published: 2026-12-06T06:15:43Z
tag: Security
cover: /public/resources/blog/openai-anthropic-say-new-cryptography-weaknesses.jpg
cover_alt: Soft pink and white circular bokeh lights blur across a dreamy background
cover_pos: center
cover_credit: https://pixabay.com/photos/bokeh-lights-background-wallpaper-2072271/
---
OpenAI and Anthropic have issued a [joint statement](https://techcrunch.com/2026/12/05/openai-and-anthropic-say-newfound-cryptography-vulnerabilities-arent-an-immediate-threat/) on recent cryptography research. The research apparently alarmed federal security agencies, and the statement is the companies' response.

## What the agencies said

The National Security Agency, along with other security agencies, released a statement referring to "recent advancements in Super Intelligence." That is the Trump administration's preferred term for artificial intelligence. The agencies said these advancements "do not present an immediate and widespread threat" to existing cryptography. They also said it is "incumbent upon industry and the government to work together to expeditiously upgrade our digital infrastructure and cybersecurity capabilities."

Nine companies then issued their own brief statement. Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI and Oracle said they "strongly support" the government's guidance. They also said they are working to "accelerate the transition" to post-quantum cryptography.

## The confusion

Cloudflare CEO Matthew Prince posted on X that people should assume "anything that uses RSA or Elliptic Curve cryptography" could be affected. In a later post, which has since been deleted, he answered a question about whether RSA 2048 had been cracked by saying, "There are things worse than that."

According to the reporting, cryptocurrency prices sold off as traders worried that Bitcoin and other coins might be newly vulnerable to AI-driven attacks. Sociologist Zeynep Tufekci called the reaction a "fake" freakout based on "a maybe of a maybe of a maybe squared." She still said the industry needs "accountability, standards, monitoring and liability."

## What OpenAI and Anthropic say

The two companies say researchers at each of them "separately found weaknesses in some of the cryptography that protects the internet." They say these weaknesses "are in the underlying mathematics and have always existed," and that the discoveries "aren't an immediate threat to the public." They also say they have been "working closely with the US government."

The companies say they have "restricted access to these findings, tightened security around our most capable models, and are not publishing our methods or exact discovery timelines." They argue that slowing legitimate research will not stop adversaries from making similar discoveries, and they cite cryptographer Shafi Goldwasser's recent writing on that point.

They also back the move to new standards, saying they "rely on different math principles that do not share the same weaknesses."

What isn't in the statements: the specific systems the weaknesses affect, how severe they are beyond the companies' description, and the methods behind the findings. None of that has been published, so the claim that the threat is not immediate can't be checked independently yet.

## My read

The agencies and the companies agree on the near-term point, and that's the part that matters most right now. The open question is the long term, which the agencies themselves flagged. Both sides are also pointing to the same practical fix: move to post-quantum standards.

If you rely on RSA or elliptic curve encryption, that migration is worth tracking, whatever the timing turns out to be. A single deleted post shouldn't drive decisions, and neither should a company statement that withholds the details. Ask for the specifics before you change anything based on either.
