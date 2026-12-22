---
title: OpenAI's new cyber model posts strong numbers, mostly from its own tests
excerpt: GPT-6.2 Cyber is built to find exploits and test patches with little human guidance. OpenAI's benchmarks are its own, and the access and safeguard details are still thin.
date: 2026-12-22
published: 2026-12-22T06:15:45Z
tag: Security
cover: /public/resources/blog/openais-new-cyber-model-posts-strong.jpg
cover_alt: Fingers typing on a keyboard beneath a glowing network of connected dots and lines
cover_pos: center
cover_credit: https://pixabay.com/photos/network-keyboard-hand-blockchain-3711148/
---
OpenAI has introduced [GPT-6.2 Cyber](https://openai.com/index/introducing-gpt-6-2-cyber), which it calls its strongest model for finding exploits, patching the bugs behind them, and red-teaming its own patches. The same announcement widens access to three general-purpose models with fewer refusals for security work. Every performance figure below comes from OpenAI.

## Who gets access

Access depends on which program a customer is in. Select Daybreak Red customers get GPT-6.2 Cyber, including through Amazon Bedrock. All Daybreak Red customers get GPT-6.3 Astra with fewer refusals, though OpenAI says that model keeps restrictions on certain offensive tasks. Daybreak Blue customers are invited to test GPT-6 Astra and GPT-6.1 Sol with fewer refusals.

OpenAI says it plans to expand access "in the new year." It doesn't say how many organizations will be added or when.

## The benchmark claims

On ExploitBench Plus, OpenAI reports that GPT-6.2 Cyber achieved arbitrary code execution in 82.7% of cases. It gives 63.5% for Gemini Titanium and 36.5% for Mythos 5.2, and says it used more than 5x fewer output tokens than the Gemini model.

The comparison with OpenAI's own general model is the most telling. On RemoteExploitBench, at maximum reasoning effort, OpenAI says GPT-6.2 Cyber completed 100% of tasks and GPT-6.3 Astra completed 0%. OpenAI built the cyber model to help with authorized offensive testing that the general model would refuse, so this gap mostly shows the effect of that difference.

OpenAI also tested mitigations. Under a "Hardened" setup with protections like ASLR and stack canaries, it says GPT-6.2 Cyber's success rate fell from 78.3% to 75.4%. It says GPT-6 Cyber dropped 13.7 points under the same conditions.

## Real findings, few details

OpenAI describes vulnerabilities it found in a router, an enterprise wireless access point, a major mobile operating system and enterprise firewalls. It says it is working with maintainers on fixes and privately notified a vendor about one appliance. Most details are redacted, and no patches or advisories are linked.

The company also says each of two models uncovered Windows kernel bugs worth more than $1 million in estimated bounties on DeepBinary. It doesn't say which bugs, or who checked those estimates.

## Scan what you ship

The most practical idea is binary analysis. OpenAI says GPT-6.2 Cyber can analyze compiled software and firmware without source code, and patch a router's binary directly. In one case, it says, the team checked on the device that the original exploit no longer worked. That could matter for legacy hardware that no longer gets vendor updates.

## Caveats

- The benchmarks are OpenAI's own. The announcement doesn't include independent replication.
- OpenAI says that with safeguards disabled, GPT-6 Astra and GPT-6.2 Astra solved the UK AI Security Institute's Zero Energy evaluation in every completed run. That is OpenAI's account of a test it didn't publish.
- OpenAI says it has added limits to block attacks on cryptography. It admits these can also block legitimate math and security research, and it points to a separate pilot, Daybreak for Cryptography.
- It says it tightened account security and misuse monitoring, but the details are in a system card that I haven't reviewed.

## My read

This is dual-use technology, and OpenAI's case is reasonable. Defenders face many more vulnerability reports than they can handle, and attackers can study a patch as soon as it ships. A tool that works from binaries could help teams without source code.

But the headline numbers mostly compare OpenAI's models with each other or with rivals in OpenAI's own tests. The reduced refusals mean the access rules carry much of the safety load, and the public details on those rules are limited. I'd treat these results as a reason to ask for independent evaluation, not as settled evidence.
---
