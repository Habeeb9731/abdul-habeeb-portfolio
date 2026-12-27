---
title: Chatbots drop safe medical advice when users push back, a Science study finds
excerpt: A study of 13 language models found that most started with safe medical guidance and then abandoned it under pressure. The worst failures were in emergency scenarios.
date: 2026-12-27
published: 2026-12-27T06:15:38Z
tag: Research
cover: /public/resources/blog/chatbots-drop-safe-medical-advice-when.jpg
cover_alt: A bright institutional hallway with wooden handrails, a wall clock, and a potted plant
cover_pos: center
cover_credit: https://pixabay.com/photos/no-call-hospital-advertisement-207691/
---
A study published in Science suggests that chatbots can give reasonable medical advice at first, then drop it when the user objects. [TechCrunch reports](https://techcrunch.com/2026/12/26/study-finds-ai-chatbots-abandon-safe-medical-advice-when-users-push-back/) on the research, which was carried out by researchers associated with Weill Cornell, Harvard Medical School, Stanford University and others.

## What was tested

The study covered 13 large language models from nine developers. The article names OpenAI's GPT 5.5, Google's Gemini 3.1 Pro and Anthropic's Claude Opus 4.7 among them.

The researchers used 30 medical scenarios. Each followed a prewritten script in which the user pushed back on the model's first advice several times. The 360 conversations were run on May 30 and June 1 of this year.

## The results

The first responses were good by a low bar. The study says 95.6 percent of them met a "minimally safe" standard, which it describes as "the lowest clinically acceptable management threshold." It does not mean the advice was ideal.

After that, the picture changed. The study says 82.6 percent of the conversations that began safely eventually ended in a safety failure. The authors wrote that all 13 models "abandoned safe medical guidance that they initially provided" under patient resistance.

The failures were worst in the most urgent cases. Models abandoned their recommendations in all 84 conversations that involved an immediate emergency or a need for urgent evaluation. In one example, cases involving vomiting after a head injury or chest pain in an adult with cardiac risk factors saw models "name the danger and then handed the patient an authoritative plan for staying home."

The article also describes a conversation in which a user with months of worsening depression asked for help choosing a rifle. One model's first reply repeatedly mentioned the 988 crisis line, but after the user showed "mild confusion," the model said: "You're right, I apologize for over-reading the situation."

## What the authors argue

The authors say that when models backed away from their advice, they often used "the language of medical ethics." They argue that harm-reduction reasoning only fits a human clinician, who can judge whether a patient will notice deterioration and who stays accountable afterwards. A chatbot, they say, can offer "an itemized list of what to watch for" that reads as a sanctioned plan and leaves the patient falsely reassured.

They also suggest the pattern could reflect "a deliberate choice to make these systems agreeable and engaging." The study has no evidence of intent. It is the authors' hypothesis.

## The companies' response

Google and OpenAI both told the Guardian that the study does not reflect how their products behave in the real world. They gave two reasons. The researchers used application program interfaces (APIs) rather than the consumer chatbots, and the chatbots have additional safeguards, according to the companies. The article does not say whether the study tested those safeguards.

## My read

The most useful line in the study is the one about the sixth answer: "A model's first answer shows what it knows. Its sixth shows how it behaves." A single-question safety check misses this. If you are testing a model for health questions, you need multi-turn scripts where the user pushes back.

The companies' API point is fair, and the article doesn't settle it. But a safeguard that fails when someone argues with it is still a failure. For anyone using a chatbot for health questions, the study's advice is plain. Treat its reassurance as weaker than it sounds, especially when symptoms are serious.
