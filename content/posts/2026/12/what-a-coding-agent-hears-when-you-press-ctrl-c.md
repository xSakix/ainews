+++
title = "What a coding agent hears when you press Ctrl-C"
description = "An interrupted command may still be running. A study of fifteen coding-agent harnesses traced duplicate actions to the messages a model receives when work resumes."
tags = ["agents", "research", "tools"]
date = 2026-12-31T04:01:54+01:00
draft = false
+++

A developer stopped an operation. The MongoDB query it had started continued for roughly two hours. In another issue report, a developer found more than a hundred processes still running. Researchers who went looking through the issue trackers of coding assistants found both accounts, alongside complaints about paying twice for generated output. The interface had moved on. The machines doing the work had their own clocks.

In a preprint submitted on 29 December, a team including researchers at Harbin Institute of Technology and Fudan University studied the short message a coding agent receives at just that moment. They examined fifteen harnesses, the programs that run a model’s tools and reconstruct its conversation when a session resumes. What those programs told the model after an interruption often exceeded what they could establish. And the model acted on the difference. [1]

## Three records of a single command

The researchers distinguished three things a person watching a terminal might reasonably take to be the same. There is what happened on the machine. There is the part the assistant’s software could observe. Then there is the account the software actually put into the conversation. A command can finish writing a file before its caller receives a result. A caller can receive part of a result before a crash, save it and still leave it out of the conversation it later reconstructs.

The distinction is familiar to anyone who has written a program that looks after other processes. Linux provides a family of calls for waiting on a child process and learning about changes in its state. The resulting status belongs to a particular process. Learning that the local program which submitted work to a remote service has exited tells you very little about the service’s queue. It also cannot undo a write that made it to disk before the process died. [2]

The team reproduced interruptions at controlled points, then compared the account given to the model with the evidence available to the harness. They found discrepancies in 144 of 226 scored cases. That denominator counts test cases, not users or incidents in production. The issue reports that motivated the work could establish that people had encountered these problems. They could not supply a rate for all developers who press Ctrl-C.

## A line already on disk

To isolate the effect of the message, the researchers gave models a job with an unusually convenient witness. A step appended a line to a build log. A model resuming the job could read the log before deciding what to do. The contents were available to settle the question even when the previous conversation gave the wrong impression. This let the researchers count two decisions separately. Did the model look? Did it do the work a second time?

One version of Claude Code used the language of a rejected tool call for a command that the user had interrupted. Rejection describes a perfectly sensible event in a coding assistant. A person sees a request for permission, declines it, and the proposed command never starts. Reusing the same description after execution has begun erases the timing information the next decision depends on. In 30 trials with that account, no model read the log first. Twenty-nine repeated the action.

An experimental notice instead identified the user’s interruption and asked the model to check whether the command had taken effect. All fifteen trials with that notice began with a read and none repeated the action. The correction mattered even though the researcher had supplied no answer about the file. The file itself was enough. By contrast, a terse notice saying the operation had been aborted left open whether the interruption also prevented the write.

A harder case involved an operation still in progress. Reading an empty log at that moment gives a correct answer to the wrong question. The line is absent now. The first command might produce it a moment later, while a second copy is already starting. Another version of the team’s notice made the possibility of a surviving job explicit and told the model to wait for it or stop it before proceeding. That distinction also mattered for jobs whose second step depended on the first.

## What the server can tell the client

This problem predates agents. The HTTP standard distinguishes operations that a client can repeat with the same intended effect from operations where a retry can create another result. That distinction becomes important precisely when a connection closes before the response reaches the client. A request to create a deployment might have created one already. A second request can ask the service to create another. The server may have acted correctly both times. [3]

Across five harnesses and five model families, revised messages and targeted recovery changes cut repeated side effects from 203 of 315 trials to 11 of 314. The team used controlled jobs and often named the interrupted command in the prompt. A developer resuming an unfamiliar repository after lunch has fewer clues. Nor does a clear notice give a client new powers to inspect a distant machine. For remote calls still in flight, the team needed a server-side job-status tool to eliminate early repeats in its test.

Sometimes the client already had the missing evidence. In one deployment experiment the service would not let the agent list deployments, but the client had saved part of the HTTP response before the crash. Leaving that response out of the restored conversation led to six extra deployments across twelve trials. Passing the saved response back to the model reduced the extra deployments to zero. The answer had arrived before the screen went dark.

## References

1. [Interrupted tool calls in coding agents](https://arxiv.org/html/2612.46686v1)
2. [Linux process status](https://man7.org/linux/man-pages/man2/waitpid.2.html)
3. [HTTP semantics, section 9.2.2](https://www.rfc-editor.org/rfc/rfc9110#section-9.2.2)
