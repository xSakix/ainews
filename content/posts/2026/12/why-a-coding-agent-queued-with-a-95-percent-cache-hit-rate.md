+++
title = "Why a coding agent queued with a 95% cache hit rate"
description = "In a replay of 128 sessions, vLLM’s router delivered the first token 5.58 seconds sooner. The improvement came from deciding when a returning agent could use a busy server."
tags = ["agents", "tools", "hardware"]
date = 2026-12-30T04:10:29+01:00
draft = false
+++

On the fortieth turn of one coding session, the server received 131,264 tokens. It had seen 129,408 of them in the previous turn. Almost the entire conversation was already there: the instructions, the work the agent had done and the results it had collected. Only the end had changed. For the next person or process waiting for a response, that sounds like good news. It depends on which server has time to answer.

The vLLM-Router team traced the delay by replaying the work of coding agents. A coding agent makes a series of requests to a language model. Between them it may look up a file or wait for tests. When it returns, it usually sends the conversation again with the tool result appended. A server that kept the intermediate calculations from reading the earlier text can reuse them. The router has a reason to send the returning agent back to that particular copy of the model.

One request at a time, that decision is easy to defend. Several agents returning to the same server after their tests finish make the decision look different. Each finds the calculation it needs. Each still joins the queue. Another server may have capacity to spare, but sending work there means processing part of the old conversation again.

## What happens between requests

The team counted 28,051 gaps between turns in an AgentX workload with long contexts. Nearly four out of five gaps lasted no more than ten seconds. Just over one in eight lasted longer than a minute, yet those long intervals accounted for almost nine tenths of all the time between turns. Keeping a place open for every agent that disappears would accommodate most quick returns. It would also leave capacity sitting unused through the longest waits.

Moving every returning request to the shortest queue has a cost too. In a simulation, keeping a session on one replica left 3.1% of its input outside the locally matched prefix. Rotating it among four replicas raised that share to 11.2%. The calculations were still in the cluster. They were simply on a machine other than the one about to handle the request.

The router introduces a unit of work that can survive the end of an individual request. An application marks related requests as belonging to one program. The scheduler can admit that program, keep its place briefly during a tool call, pause it and later consider it for admission again. The guide makes this optional. Requests without the relevant metadata follow the ordinary routing policy.

A new program can wait in a shared queue before it is assigned to any machine. That leaves the router free to change its decision as the load changes. After an active program calls a tool, the scheduler uses its history to estimate how long a reservation is worth keeping. By default the upper limit is ten seconds. With too little history it can pause immediately. Releasing the logical place does not itself order the engine to erase the cached conversation. The engine manages those physical memory blocks separately.

## What improved for the client

For the comparison that opened the team’s report, 128 concurrent sessions shared 16 Nvidia H20-3e GPUs. Both reading the prompt and generating the answer took place together on the serving replicas. With router version 0.1.15 the average request waited 19.58 seconds in the engine queue. With the experimental build, the team estimates 14.14 seconds across the gateway and engine queues combined. Counting both matters because a scheduler can move waiting upstream without making it disappear.

The client supplied a measurement that did not depend on where the queue was drawn. Mean time to the first token fell from 21.23 seconds to 15.65. Prefix cache hits stayed at roughly 95% in both runs. A dashboard reporting only that percentage would have missed the most visible change for the person waiting for text to appear.

The wait for the complete response told another part of the story. Its mean went from 70.68 seconds to 69.47. Output throughput changed by 0.14%. These results come from the project’s own replay on specific hardware and experimental software, including worker changes. They offer no general conversion between cache hits and seconds saved. For the agent in that fortieth turn, the cache answered one question: how much work could the server reuse? The first token measured when the server could actually begin delivering the answer.

## References

- SemiAnalysis (2026). *AgentX Harness*. https://github.com/SemiAnalysisAI/agentx-harness/tree/agentx-v1.0.14
- vLLM Project (2026). *Program scheduling*. https://github.com/vllm-project/router/blob/main/docs/program_scheduling/program-scheduling.md
- vLLM-Router team (2026). *Agent-aware scheduling*. https://vllm.ai/blog/2026-12-28-vllm-router-agent-aware-scheduling
