+++
title = "Ai2 Trained a Research Agent Without the Live Web"
description = "Ai2 trained its 4B DR Tulu 2 agent in locally simulated search environments, cutting reported search costs from $4,548 to $17.52. The open release shows how controlled practice can replace live web access during training, while leaving the transfer claim to author-run benchmarks."
tags = ["research", "agents", "models"]
date = 2026-12-02T03:58:34+01:00
draft = false
+++

A research agent began with a question about capybaras. It searched a collection of scientific papers 35 times, read 17 pages and assembled 75 facts from 50 documents. Then it wrote a new research question, a grading rubric with 20 items and the search trail that another agent would have to follow.

That example comes from Ai2's new DR-Anything framework, which generates practice environments for deep-research agents. Ai2 used those environments to train DR Tulu 2, a 4-billion-parameter model that searches, reads and writes reports. The institute released the weights, code, training data and environments on 1 December.

## Search became the training bottleneck

Deep-research agents learn through repeated attempts. They issue queries, open pages, collect evidence and receive a reward for the final answer. That process can require more than 100 searches for one attempt and roughly ten million queries across a training run, according to Ai2.

The original DR Tulu searched the live web through commercial APIs. Ai2 says that the search bill reached about $5,000 for one run. Rate limits also left training hardware waiting: in the comparison behind DR Tulu 2, a live-web rollout waited an average of 186 seconds for search.

DR-Anything moves that activity into a local environment. It starts with a document collection and a small set of seeds, which can be names, facts or documents that users have opened. A pretrained research agent searches the collection, gathers evidence and generates questions. Short questions receive reference answers; longer reports receive grading rubrics.

The framework does not leave the agent with a clean folder of supporting documents. For every generated question, it proposes likely searches, retrieves the top ten results and adds those pages to the collection. Distracting and irrelevant material stays in the environment. The local search engine uses BM25, an established term-matching method that is weaker than modern semantic retrieval but cheap enough to run at scale.

## A weaker search engine made harder practice

Ai2 deliberately kept the retriever simple. When evidence is easy to retrieve, a model can succeed without learning how to reformulate a query or follow a longer trail. A weaker retriever forces the policy to try more searches, read more pages and decide when the evidence is sufficient.

The team built three environments. General Web trained the agent to connect evidence across sources. Finance used long financial documents. Science required synthesis of research findings. DR Tulu 2 began from Qwen3.5-4B and trained through reinforcement learning on those environments in sequence.

Unlike several open research agents, the process used no supervised fine-tuning on teacher-written answers and no distillation from a larger model. Each environment exposed two tools. Search returned snippets from ten results. Webterminal fetched full pages and let the agent inspect them with ordinary command-line tools such as `grep` and `head`.

The setup supported a 128,000-token context and as many as 150 tool calls per attempt. Earlier open agents commonly trained with contexts from 16,000 to 64,000 tokens and sometimes allowed only ten tool calls, according to Ai2's comparison.

## The cost moved from queries to preparation

Ai2 reports that constructing and using the simulated environments cost $17.52 in search API fees, compared with $4,548 for equivalent live-web training. Training searches then ran locally. Average search wait fell from 186 seconds to 0.8 seconds.

The saving does not make the environment free. Documents must be collected, indexed and stored. A capable model generates the questions and rubrics. Training still consumes accelerator time. The comparison isolates the recurring search bill and the delay that it imposes on long agent rollouts.

Local environments also change what researchers can control. They can inspect the documents that produced a reward, reproduce an agent's search results and construct specialised collections. Ai2 reports that as few as 100 generated questions improved performance in a new research domain.

Control creates another risk. An agent could learn the quirks of the simulator rather than a general research strategy. The central test was therefore whether a policy trained against local BM25 search could work against the live web.

## The model transferred in Ai2's tests

Ai2 trained matched agents on the same questions with simulated and live search. After 200 updates, the simulated agent scored 37.3 on BrowseComp against 34.4 for live-web training. It scored 53.5 against 49.1 on FinSearchComp and 23.7 against 22.7 on FrontierScience-Research. Averaged across the three tests, the simulated policy reached 38.2 on live-web evaluation, compared with 35.4 for the agent trained on the live web.

The authors describe that result as no observed gap between simulation and the real environment. It is narrower than a general claim that synthetic practice always transfers. The same team selected the environments, ran the training and evaluated three benchmarks. The result has not received independent replication.

Across a broader set of ten benchmarks, Ai2 reports an average score of 49.3 for DR Tulu 2. The starting model scored 30.8. Tongyi DeepResearch with a separate page summariser scored 39.6, leaving the new model 9.7 points ahead. On BrowseComp-Plus, Tongyi remained slightly ahead, 53.6 to 53.1.

Size makes the comparison interesting. DR Tulu 2 has 4 billion parameters. Ai2 reports 49.3 for the 397-billion-parameter Qwen3.5-397B-A17B in the same table, a difference of 0.9 points. A proprietary system still leads: GPT-6.1 Sol scored 65.7 across nine search benchmarks against 48.8 for DR Tulu 2.

Those are Ai2's measurements. Some baselines use a 30-billion-parameter page summariser that can add between 2.0 and 11.7 points. Pricing comparisons assume cached prompts and price post-trained agents as their base models. The released artifacts make the claims inspectable, but reproduction will determine how much comes from the model, the environments and the evaluation harness.

## A training environment becomes a product

The release treats the environment as part of the model. DR-Anything contains the machinery that collects pages, creates tasks, builds grading criteria and serves search. Developers can replace Ai2's collections with their own finance, science or internal documents, then train an agent on questions that the collection can support.

That approach resembles simulation in robotics and generated repositories for coding agents. The model learns from a world that researchers can reset, inspect and reproduce before it enters the less controlled world where it will work. The valuable artifact is therefore more than one 4B checkpoint. It is a method for manufacturing practice without paying for every live interaction.

The capybara question ended as a small environment of its own: 73 additional web pages, eleven simulated queries and a rubric assembled from the evidence. No live search bill arrived when the next agent began to learn from it.

## References

- Ai2. (2026). *Introducing DR Tulu 2: An Open Deep Research Agent Trained in Diverse Simulated Environments*. https://allenai.org/blog/dr-tulu2

- Ai2. (2026). *DR Tulu 2 Code and Training Infrastructure*. https://github.com/allenai/dr-tulu

- Ai2. (2026). *DR-Tulu2-4B Model Card*. https://huggingface.co/allenai/DR-Tulu2-4B

- Robertson, S., & Zaragoza, H. (2009). *The Probabilistic Relevance Framework: BM25 and Beyond*. https://doi.org/10.1561/1500000019
