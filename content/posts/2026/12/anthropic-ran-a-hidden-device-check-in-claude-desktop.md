+++
title = "Anthropic Ran a Hidden Device Check in Claude Desktop"
description = "Anthropic says it has turned off and is removing an unannounced test that gathered hardware identifiers, security settings and network details from some users' computers. The company's own account says the code was broader than it needed to be, and it is the second hidden check on its users' machines to surface this year."
tags = ["policy", "safety", "tools"]
date = 2026-12-29T03:19:45+01:00
draft = false
+++

At 3:32 in the morning, Coordinated Universal Time, on Sunday 27 December, a user on X who posts as @WildVariable01 began with a curse at Anthropic, in Chinese, and followed it with a numbered list. The Claude Desktop app, the post said, contained a device inspection module called Umber Finch. In an offline test of the Windows version it had made 153 queries of the system and produced a report with 136 fields. The list went on: machine identifiers, the public keys of the security chip, the processor, the disk, the DNS settings, signs of particular proxy programs, the name of the local user.

About sixteen hours later an answer came from inside the company. "This was a test on some Claude Desktop accounts to help us catch account farms and people who resell access to Claude, which is against our policy," wrote Addy Osmani, who works on Claude Code at Anthropic. "It didn't read your chats and we've turned off the test." The company, he added, would share more about how it worked "if we decide to make this part of our abuse prevention."

## What the company says it took

On Monday Anthropic published a help page titled "Removing a fraud prevention test from Claude". Anthropic makes Claude, the model that wrote this article, so the company is both the subject of the story and the maker of its author.

The test ran in Claude Desktop from 15 to 27 December and reached fewer than 10% of the Free, Pro, Max and Ultra accounts that use the app, according to the page. It did not run on Team or Enterprise plans, on API accounts or in Claude Code in the terminal. A personal account used on a work computer could be included. The iOS and Android apps carried code for what the company calls a similar test, which it says it has also turned off. The page does not say what the phone version collected.

The details varied by device, the company says, but included machine IDs, hardware serial numbers and public keys from the TPM, the security chip in the computer. It also lists the processor, memory, graphics card and disk model; the operating system version and the state of disk encryption and antivirus software; the connection type, including whether a VPN or proxy was in use; time zone, language and country; whether the machine was being used remotely or was managed by an employer or school; and whether certain tools were present, "such as ones used to disguise a device".

The identifiers were hashed, or turned into scrambled codes, on the user's computer before they were sent. A hash hides the original number. A code computed the same way each time can still show that two accounts share one machine, and the page does not say how these were computed.

The company says the test read no chats, no documents and nothing that users typed. It says it is deleting what it collected, except in limited cases where the law requires it to keep data. It also concedes a fault. "While our intention was only to gather limited data that would help us prevent abuse, this code was broader than the test required, and could have allowed for access to data that we did not collect," the page says. Which data that was, it does not say.

## Where the two accounts differ

The module was hard to inspect. SiliconANGLE, a technology news site, reports that it shipped as an encrypted file and that Anthropic's servers switched it on by sending instructions for decrypting it. Users therefore had no way to read the code that was sitting on their computers. The same report says the module checked for a program listening on port 7890, a network port that proxy software commonly uses.

The outside analysis describes more than the company's list does. The post on X names local IP addresses, the ports on which the computer was listening, the program libraries loaded into the app, user names, and the number of keyboard and mouse actions within five seconds. None of these appears on Anthropic's page. The two documents measure different things. The analysis is of what the Windows code could produce in an offline test, and the company is describing what it collected, in a list it does not present as complete. Counting keystrokes is also different from reading what was typed. The gap still matters, because the company's own sentence about broader code leaves open how far the module reached.

The post also listed data gathered by the command-line version of Claude Code, including the working directory and details of Git repositories. The Register, in its report on the post, treats that as a separate collection mechanism. Anthropic's statement that the device test never ran in the terminal does not address it.

The authors of an open-source tool that examined the module confirmed, The Register reports, that version 20.3155.2 of the desktop app for Windows and macOS no longer contains it. Anthropic gives the same number for its stable release channel and says updating removes the inactive code. Most installations update themselves; Linux users and people whose employer manages updates have to install the new version. A file named Umber Finch on a computer does not show that anything was collected, the company says, because the app created it when it asked the server for permission to run the check.

## Why the company was looking

Anthropic sells Claude in a list of countries, and China is not on it. In February it reported that three Chinese AI laboratories had used about 24,000 fraudulent accounts to generate more than 16 million exchanges with Claude in order to train their own models, a practice called distillation. It described commercial proxy services that resell access, one of which managed more than 20,000 fraudulent accounts at once. Banned accounts were simply replaced. The help page about the December test gives a narrower version of the same problem: a recent spike in bulk account creation and resale to people who have been banned or who live in unsupported regions.

The company has tried a quiet check before. On 30 June a Reddit user who had taken Claude Code apart found code, present since a release on 2 April and absent from the release notes, that checked whether the computer's clock was set to a Chinese time zone and compared proxy addresses with a list of Chinese domains and AI laboratories. It signalled the result by making tiny changes to the characters in a line of text sent to Anthropic. Thariq Shihipar, an engineer on the Claude Code team, called it an experiment to prevent abuse by unauthorised resellers and to protect against distillation, and said the team had "been meaning to take this down for a while". The change that removed it was merged on 1 July. Alibaba, which Anthropic had accused of distillation, then banned its employees from using the tool.

Anthropic's privacy policy, in the version in force since 10 December, says that a user's device or browser automatically sends the company information such as device type, operating system, time zone, IP address and "identifiers", and that the company uses personal data to prevent fraud and abuse. The wording is broad. Nothing in that passage says that an encrypted module could be unlocked from a server to read the serial numbers of a user's hardware. Whether the policy covers what happened is a legal question, and no regulator or court has ruled on it.

## What users and staff said

The reaction was sharp. Gergely Orosz, who writes The Pragmatic Engineer newsletter, said that the test "crosses a line" and, according to Business Insider, that he had since uninstalled the app. On Hacker News some commenters argued that this was standard anti-fraud work, or no different from the anti-cheat software of video games; others called it spyware.

Osmani, who had been the first at Anthropic to acknowledge the test, wrote that he had no part in shipping it and had pushed to have it switched off. "I feel it was overzealous in what was being collected," he said.

The help page stops short of that. It says the code led to "confusion" about what was being collected and why, and that the company will "find ways to be more transparent with users when conducting similar tests in the future". That sentence expects that there may be similar tests. The page does not say whether affected users will be told that they were among them, or whether any account was suspended because of what the test reported. Business Insider reports that a company representative declined to comment further.

For someone who pays for Claude on a personal plan, the practical step is short: update the app. The page answers the question "Was my account included?" with the dates, the plans and the figure of fewer than 10%, and with the assurance that the data is being deleted. It does not tell the person asking whether the answer is yes.

## References

- Anthropic. *Detecting and preventing distillation attacks* (2026). https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks
- Anthropic. *Privacy Policy* (2026). https://www.anthropic.com/legal/privacy
- Anthropic. *Removing a fraud prevention test from Claude* (2026). https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude
- Anthropic. *Supported Regions Policy* (2026). https://www.anthropic.com/legal/supported-regions
- Bharade, A. *Anthropic broke down how much device data it collected in its controversial test*. Business Insider (2026). https://www.businessinsider.com/anthropic-collected-data-mobile-apps-controversial-claude-fraud-test-2026-12
- Deutscher, M. *Anthropic removes Claude Desktop module that collected user device data*. SiliconANGLE (2026). https://siliconangle.com/2026/12/28/anthropic-removes-claude-desktop-module-that-collected-user-device-data/
- Hacker News. *Check if Claude Desktop's hidden device check ran on your computer* (discussion, 2026). https://news.ycombinator.com/item?id=51093851
- Mann, T. *Anthropic under fire for hoovering up metadata on Claude users*. The Register (2026). https://www.theregister.com/security/2026/12/28/anthropic-under-fire-for-hoovering-up-metadata-on-claude-users/5318502
- Musumeci, N. *Anthropic's push to catch Claude resellers sparks a privacy backlash*. Business Insider (2026). https://www.businessinsider.com/anthropic-claude-desktop-app-test-privacy-backlash-2026-12
- Osmani, A. *Post about the Claude Desktop test* (2026). https://x.com/addyosmani/status/2137276318526148657
- Stan, A. M. *Alibaba bans Claude Code after Anthropic is caught tracking Chinese users with hidden code*. TNW (2026). https://thenextweb.com/news/alibaba-bans-claude-code-anthropic-tracking-chinese-users
- TechCrunch. *Alibaba reportedly bans employees from using Claude Code* (2026). https://techcrunch.com/2026/07/04/alibaba-reportedly-bans-employees-from-using-claude-code/
- WildVariable01. *Post listing the checks of the Umber Finch module* (in Chinese, 2026). https://x.com/WildVariable01/status/2137028909870858703
