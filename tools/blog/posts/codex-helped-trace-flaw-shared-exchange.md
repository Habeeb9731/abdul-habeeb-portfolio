---
title: Codex helped trace a flaw shared by Exchange and SharePoint, OpenAI says
excerpt: OpenAI describes how Codex and its Daybreak models helped with NemesIIS, a chain of logic flaws in code shared by Exchange and SharePoint. The two products differed in how easily an attacker could exploit it.
date: 2026-12-09
published: 2026-12-09T06:15:56Z
tag: Security
cover: /public/resources/blog/codex-helped-trace-flaw-shared-exchange.jpg
cover_alt: A man in a suit works before monitors showing security icons and stock charts
cover_pos: center
cover_credit: https://pixabay.com/photos/business-portrait-cybersecurity-10281354/
---
OpenAI has published an account of its role in a vulnerability disclosure involving Microsoft products, and of what it says its AI tools contributed. The [company's post on coordinated vulnerability response](https://openai.com/index/vulnerability-response-with-ai) is mostly a description of its own process, so the claims below are OpenAI's.

## The NemesIIS flaw

According to OpenAI, Adam Kues of Searchlight Cyber's research team found the vulnerability in .NET on Windows using Codex and OpenAI's Daybreak models. The issue, called NemesIIS, is a chain of logic flaws in software shared by Microsoft Exchange Server and SharePoint Server.

The two products use that shared software differently, so confirming a problem in one said little about the other. OpenAI says it used Codex to analyze the binaries for both products, then verified the findings itself in controlled research environments on systems it owned.

## What differed between the products

On the Exchange server OpenAI tested, an attacker could run code without signing in, which is unauthenticated remote code execution. On the SharePoint server it tested, the attacker needed an account with permission to add or edit site content.

OpenAI says that difference matters for a security team deciding which servers to prioritize and how to protect them.

## Reporting and temporary protections

OpenAI says it reported the findings to Microsoft jointly with Searchlight Cyber and notified CISA, the U.S. Cybersecurity and Infrastructure Security Agency. Microsoft developed a patch. While that work was underway, OpenAI says it used Codex to design and test temporary protections in its lab. It describes this as especially useful for organizations that need time to test and deploy an update across their systems.

The post doesn't give a disclosure date, a CVE identifier, the affected version numbers, or details of the temporary protections. Those haven't been published in the post.

## Other work OpenAI highlights

The post also describes a critical PHP vulnerability that researchers at Calif found using one of OpenAI's models. PHP's maintainers led the fixes. OpenAI says it helped coordinate the response with Wiz, Cloudflare and others, worked with maintainers to test fixes, and released a tool that helps organizations identify potentially vulnerable PHP versions.

OpenAI also says it has expanded Daybreak access to trusted security researchers, security companies, open source maintainers and organizations that protect essential services. Through its Patch the Planet program, it says it is helping open source maintainers investigate vulnerabilities and develop and test patches.

## My read

The most useful detail for me is the gap between the two products. A flaw in shared code can exist in two products and still carry very different risk, depending on who can reach the vulnerable functionality. Any team running both servers should read the Exchange and SharePoint conditions separately rather than treating them as one bug.

The broader claims, that AI will shorten the time from discovery to fix and that attackers will get the same tools, are OpenAI's forecasts. The post offers no timelines or measurements to test them. Treat it as one vendor's view of where things are heading. For patch specifics, go to Microsoft's own security guidance.
