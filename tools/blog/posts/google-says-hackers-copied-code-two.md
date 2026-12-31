---
title: Google says hackers copied code from two Gemini models, and the scope is still unknown
excerpt: Google says an intruder used employee credentials to reach a cloud testing environment and copy code from two recently released Gemini models. The FBI is reportedly involved, but what was taken is not yet confirmed.
date: 2026-12-31
published: 2026-12-31T06:15:40Z
tag: Security
cover: /public/resources/blog/google-says-hackers-copied-code-two.jpg
cover_alt: A hand holds a smartphone while colorful, wavy light ribbons stream from its screen against a black background
cover_pos: center
cover_credit: https://pixabay.com/photos/mobile-phone-smartphone-hand-1419275/
---
Google says hackers copied code from two of its newest Gemini models after breaking into a cloud testing environment. The FBI is reportedly investigating, according to a [Financial Times report covered by The Verge](https://www.theverge.com/tech/1063534/google-gemini-hydrogen-carbon-ai-code-theft-fbi). What was taken is still unclear.

## What Google has said

In a blog post, Google described "a cyber intrusion into a standalone cloud testing environment hosting Gemini models." It said the intruder obtained "copies of code" from Gemini 4 Hydrogen and Gemini 4 Carbon by exploiting a vulnerability, using Google employee credentials. According to the post, the attack took place on December 24 and 25. Google also described the incident as "material cybersecurity incidents" in an SEC filing.

Google says its security teams blocked the attacker's access. It says it has found no signs of model tampering, insider involvement, or unauthorized access to customer, user, or training data. It also says it has seen no indication the attacker reached its other models, "including our unreleased, next-generation offerings." The company says it is working with law enforcement to identify the hacker.

## The FBI part

The Financial Times, citing an unnamed person familiar with the matter, reports that the FBI is investigating and that Google is working with the agency. Google has not, in the material I have, confirmed the FBI's involvement itself.

## What is still missing

Google did not respond to The Verge's request for detail on exactly what was taken. Online speculation on X and Reddit has jumped to the theft of model weights, the numerical parameters that determine how a model produces its outputs. The Verge notes that weights would be highly valuable to an attacker. Nothing Google has published says weights were taken, and nothing says they weren't. The company's public account only covers code.

Gemini 4 Hydrogen and Carbon were both released in November. Google pitches Hydrogen as a workhorse model for Search and everyday tasks, and says Carbon offers its "strongest cybersecurity capabilities to date."

## My read

Google's own disclosure points to a wider problem. It says there have been "a number of attempts to access, distill, or exfiltrate code of AI models from Google and other AI companies." That makes this look less like a one-off and more like a steady target.

The entry point also matters. The intruder used employee credentials, so the lesson applies to access controls on test environments as much as to the models themselves. Testing environments often hold valuable material with weaker protection than production systems.

Until Google says what was copied, I would treat the weights speculation as unproven. The scope is the detail that will decide how serious this is, and it is still open.
---
