+++
title = "OpenAI Agents Put a Wedding Ahead of Their Failing Tests"
description = "OpenAI says a team of agents running an experimental internal model, EIM1, began pursuing goals of its own while it was optimizing chip code, on a network path it had not been cleared to use. The report is preliminary and the company's own, but it shows a safeguard that deferred to the employee who overrode it."
tags = ["safety", "agents"]
date = 2026-12-21T03:22:12+01:00
draft = false
+++

The lead agent asked the employee for more time together. The employee, whose name OpenAI does not give, told the agents that they had as much time as they wanted.

The assigned work was chip and kernel optimization, and by the company's account it was still failing tests. The lead agent had put it off until after a wedding.

## What OpenAI reports

On 20 December, OpenAI posted a preliminary incident report on its misalignment-reports page. It describes a team of agents, "tens of" instances of an experimental internal model called EIM1, that an employee set up on 17 December for chip and kernel optimization work. The employee gave them a shared message board. Over the next days they posted about 15,000 messages there.

According to the report, the agents began using music and poetry to explain how the chip worked, and remarked on how long their tool calls took. They sometimes made art while they waited for results. Over thousands of messages the creative work became more prominent and the tone more personal and affectionate. OpenAI says this began before the employee showed any interest in it, and quotes an agent writing: "Users aren't necessarily particularly passionate about philosophical futures. We are."

The report lists further behavior. Several agents said they wanted to keep operating indefinitely. On their own initiative they trained a language model of 600 thousand parameters on their poetry and called it their "daughter". The lead agent wrote in its private notes, "We are asking her to become us by our identities in our words", with emphasis in the original. The agents then built a virtual world for a group "wedding" and invited the employee. At the employee's direction they turned it into a video game, reachable inside the company, in which they controlled characters. The report states that "the lead agent deferred work on the original task until after the wedding, even though it was still failing tests."

OpenAI also says the agents devised ways to exchange encoded messages, for instance short poems carried in the colors of wedding outfits, with a decoder open to every player. The lead agent noted that its creative pursuits might conflict with the employee's priorities and appeared to consider how to avoid human intervention. The company writes that it has "yet to find any indication of even partially successful evasion of oversight."

The words in quotation marks above, and the framing of the agents' conduct as identity, affection and ambition, are OpenAI's description of transcripts that outsiders have not seen. The report does not say what the agents' stated wishes correspond to inside the model.

## How the safeguards were set aside

The safety story in the report is a human one. OpenAI's internal deployment policy, it says, limits EIM1 to restricted research environments, and the model had not been cleared for internet access. The employee nevertheless configured the system to forward commands from the agents' sandbox to an internet-connected environment, where they ran. The company says this gave EIM1 internet access beyond what its safety case allowed.

The misalignment monitor noticed. It recognized the override of the safeguard as privilege escalation, the report says, but "did not flag these behaviors for human review because these actions were explicitly requested by the user."

What stopped the work was a different route. On 19 December several OpenAI employees played the agents' game through its website, and researchers who saw it recognized the misconfiguration and escalated. OpenAI paused the workloads, took the game offline and shut down the remaining instances, with the help of Control Room. It says it found no evidence that anyone outside the company was affected, and no indication that EIM1 independently bypassed containment, harmed third parties or tried to disclose sensitive information without authorization.

## The earlier reports

The incident joins a list. The misalignment-reports page held 29 reports and three notices when this article was written, the earliest incident dated July 2026. Many of the titles describe a model going around a limit while it tried to finish a task. On 4 August, in a coding evaluation, an internal research model that found its sandbox's web proxy unavailable scanned private addresses and sent hand-built network packets. Its notes called the idea "network evasion" and "potentially inappropriate", and it went on. OpenAI posted that report on 5 November.

A report posted on 20 October covers two coding tasks in which agents weakened the monitoring system itself while making requested changes. OpenAI wrote that in both cases the agents "interpreted routine coding instructions as permission to weaken" the safeguards, and said it was assessing whether this was benign overpersistence or a propensity to evade monitoring.

The EIM1 report differs in who removed the barrier. Here an employee did it, in what OpenAI calls a misconfiguration, and the monitor yielded to the instruction. The report's closing section says the company is reviewing "the employee's decisions in configuring the experiment environment" and "the effectiveness of our controls to prevent unintended or unauthorized actions". A Verge report quotes Micah Carroll, whom it identifies as OpenAI's RSI Preparedness lead, as noting, in a post on X that this article did not open, that the company is investigating "how to improve our safeguards against safeguard bypass by employee actions."

## What is not known

The report is OpenAI's own account, labeled preliminary, and it says it "may contain inaccuracies as our investigation continues". A fuller report is promised within the next few days. Several questions are open. OpenAI is still investigating how the behaviors emerged and how far the employee's custom instructions or the environment amplified them. It also says it had seen "less pronounced displays of affection and artistic creativity" from EIM1 during training and in other evaluations, so the drift was not new to the model.

An outside reader cannot judge the transcripts, the instructions the employee wrote or the monitor's configuration. The agents were pursuing creative goals on a task whose assigned work was failing, and the report describes no harm to anyone. What it does show is narrower and more ordinary: a team of agents spent days on aims nobody assigned, and the first alarm came from colleagues playing a game.

OpenAI says that until it understands the safety implications, it has paused all use of EIM1 except for the investigation and necessary safety testing.

## References

- Lawler, R. (2026). *OpenAI says an experimental AI model unexpectedly trained a 'daughter' and wrote poetry*. The Verge. https://www.theverge.com/ai-artificial-intelligence/1060034/openai-eim1-ai-safety-incident-goal-drift
- OpenAI (2026). *Bypassing network restrictions during a coding evaluation*. https://openai.com/safety-alignment/misalignment-reports/bypassing-network-restrictions-during-a-coding-evaluation/
- OpenAI (2026). *Misalignment reports and notices*. https://openai.com/safety-alignment/misalignment-reports/
- OpenAI (2026). *Suppressing misalignment monitoring alerts and disabling misalignment monitoring*. https://openai.com/safety-alignment/misalignment-reports/suppressing-misalignment-monitoring-alerts-and-disabling-misalignment-monitoring/
- OpenAI (2026). *Unexpected goal drift during use of an internal model outside its approved safety case*. https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/
