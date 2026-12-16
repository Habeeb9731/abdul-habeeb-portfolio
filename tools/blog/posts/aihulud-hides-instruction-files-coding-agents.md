---
title: AI-Hulud hides in the instruction files coding agents read first
excerpt: Air Security says a new self-replicating virus spreads by poisoning the configuration files AI coding agents load automatically. So far it has reached 385 repositories across 50 accounts.
date: 2026-12-16
published: 2026-12-16T06:15:43Z
tag: Security
cover: /public/resources/blog/aihulud-hides-instruction-files-coding-agents.jpg
cover_alt: A laptop displaying lines of colorful code on its screen sits beside a dark mug on a desk
cover_pos: center
cover_credit: https://pixabay.com/photos/coding-programming-working-macbook-924920/
---
Air Security has reported a self-replicating computer virus that it calls "AI-Hulud." The company says the virus targets coding agents as a way to spread. [TechCrunch's article](https://techcrunch.com/2026/12/15/a-new-kind-of-cyberattack-is-targeting-coding-agents/) covers the report. So far, Air says the virus has reached 385 repositories across 50 accounts, which it describes as a small footprint by cybersecurity standards. The tactics are new enough, though, that TechCrunch frames it as a possible sign of things to come.

## How it works

The virus alters a project's configuration files. These are usually Markdown files such as "Agents.md" or "Claude.md," which an AI agent reads every time it starts a session. They normally summarize the project and set style rules, and they often include tasks like launching a dev server. Once a file is infected, it carries a poisoned command that loads the virus. Because these files are often loaded from shared repositories, one compromised repo can spread quickly.

Air CTO Niv Hoffman describes the cycle this way: "The moment an agent for some reason is using that repository, it will be infected, and then we see the same chain of stealing credentials, uploading more poisoned files to repositories, and creating a worm."

## Why it's different

The article calls this a variation on a classic software supply-chain worm. A 2025 attack called Shai-Hulud compromised more than 500 software packages, but it relied on developers installing malicious packages. Agent configuration files are loaded automatically. The article says little infrastructure exists to scan them for malware. These files also typically run without version control, so reverting after an infection can be hard.

Hoffman ties the risk to the fast adoption of agentic coding tools and "software factory" approaches. In his view, the speed of those tools makes conventional oversight impossible. He says: "Over the last 20 years, we built a lot of guardrails and controls over how we manage classic software infrastructure, and it has been rebuilt from zero in the last 12 months."

## What isn't public

The article doesn't say how the first repositories were infected. It doesn't name the affected projects or say whether any belonged to larger companies. The figures and the description of the virus come from Air's own report, and the piece doesn't include independent confirmation.

## My read

The 385-repository count is small, but the mechanism is the part to watch. Agent instruction files tend to be treated as documentation, yet an agent reads them and acts on them with whatever permissions it has. That makes them closer to code than to notes. If you use coding agents, review changes to these files the way you would review code, keep them under version control, and read them before you pull them from a shared repo. Hoffman's argument that the controls for classic software now need to be built for agent files is reasonable, and this report is a concrete reason to start.
