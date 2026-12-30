---
title: Anthropic pulled a hidden device scanner from Claude Desktop after it was found
excerpt: A developer found an undisclosed module in Claude Desktop that ran hundreds of system queries. Anthropic says it was a fraud test, has removed the code, and admits the scope was broader than the test needed.
date: 2026-12-30
published: 2026-12-30T06:15:28Z
tag: Security
cover: /public/resources/blog/anthropic-pulled-hidden-device-scanner-claude.jpg
cover_alt: A man in profile types on a laptop with a blank white screen in a dark room
cover_pos: center
cover_credit: https://pixabay.com/photos/hacking-cyber-blackandwhite-crime-2903156/
---
Anthropic has removed an undisclosed module from its Claude Desktop app. Users and reviewers called the feature [spyware](https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner), and the backlash is what pushed the company to act.

## What was found

The module, called "Umber Finch," was uncovered by Chinese developer WildVariable. According to the report, it ran 153 native system queries on his PC and produced a report with 136 data fields. The information included hardware specifications, installed security software, and user activity.

The module was not documented, and the report says it collected information about users' computers without clear notice.

## Anthropic's explanation

In an updated Claude Support article, Anthropic describes the module as a "fraud prevention test." It ran between December 15 and December 27 on fewer than 10 percent of Free, Pro, Max, and Ultra accounts. The company says the test "did not read your chats, documents, or anything you typed."

Anthropic says the test was started after a spike in account abuse. It says fake accounts were being created and then sold to people in regions where Claude Desktop isn't supported, or to people who had been banned from the service before.

Anthropic says it has ended the test, removed its code from the app, and is deleting the data it gathered. Users can remove any leftover inactive code by updating to the latest version of Claude Desktop.

The company also admitted a problem with the scope. In its statement, Anthropic said: "this code was broader than the test required, and could have allowed for access to data that we did not collect." It added that it "will find ways to be more transparent with users when conducting similar tests in the future."

## What isn't clear

Anthropic has not said how many accounts were affected beyond the "fewer than 10 percent" figure. It has also not described the data-deletion process in detail, and the reporting I've seen doesn't say when the deletion will be complete. Its statement describes what it intended to collect, not what the code could technically reach, so the gap between those two things is still unresolved.

## My read

The fraud problem Anthropic describes is real, and fake accounts that get resold are a fair thing to want to stop. The issue is the method. Collecting detailed device information without telling users, even on a small slice of accounts, is the kind of thing people expect to be disclosed up front.

Anthropic's own words are the strongest part of this story. It says the code went further than the test needed. That's a direct admission, and it's the standard to hold them to on the next test. If you use Claude Desktop, update it and check that you're on the latest version, since Anthropic says that removes the inactive code.
---
