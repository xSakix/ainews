+++
title = "The Town That Tested Its Own AI-Built Game"
description = "Bartosz Kotrys used an old Echo Dot and coding agents to turn Kudowa-Zdrój into a playable map. An automated player could check a staircase. Residents could tell him whether they recognised the street."
tags = ["agents", "projects", "tools"]
date = 2026-12-14T04:05:30+01:00
draft = false
+++

Bartosz Kotrys wanted to show people the centre of Kudowa-Zdrój, the Polish spa town where he comes from. His daughters had a more exacting destination in mind. Could they walk to their grandparents’ house?

A sightseeing map might have done its job with a handful of landmarks. The children’s request required the space between them to work as well. A street had to lead somewhere. A house that mattered to one family had to be recognisable. In an account published on 10 December, Kotrys describes spending about three weeks of spare time making a browser game that eventually covered 144 square kilometres, reaching across the Czech border. He had never made a game or a 3D model before.

## A town assembled from public records

Piotr Migdał’s interactive voxel map of central Warsaw gave Kotrys an example of a city rendered in a browser. For his own town, he started with roads, buildings and park paths from OpenStreetMap. County lidar records supplied more detailed geometry on the Polish side. The two sides of the border had different sources, so part of the coding work involved joining data before anyone could walk through it. Blender exported the models. Three.js loaded them as players moved.

The game credits its map contributors on the screen. Alongside OpenStreetMap it names the Polish and Czech mapping authorities and the Copernicus elevation model. The interface lets a visitor search for a place or a street address. At the spa park, nearby walks have names. A visitor can choose the flower avenue and fountain, look for the music garden or set off for the spider pavilion. Those are fairly specific promises for a map to make about what someone will find at the other end.

Kotrys describes walking around the town on screen and asking for changes as he went. Sometimes a building existed in the right place and still looked too generic. He would ask the model to find newer photographs. In his published comparison, readers can move between landmarks such as the pump room and the Skull Chapel. The reference for the next change was often a place that the person directing the work already knew.

## The speaker passed the work to another machine

The old Echo Dot gave Kotrys a way to ask for a change without typing a long description. The speaker itself ran neither the game nor the coding model. A custom Alexa skill connected to a Mac Studio at home. OpenClaw handled the conversation, kept decisions in Markdown files and passed implementation to Codex. Another component generated the spoken reply locally. The light on the Echo let Kotrys see whether the assistant was listening or occupied.

That division gave the project two quite different timescales. Kotrys could ask about progress in conversation while a coding session continued to work. A request to change a building could leave behind a model, a new version of the game and a recording to inspect. The recordings were particularly valuable when the person who requested a change was no longer there to watch it happen.

In one session described by Kotrys, the model spent seven hours and 51 minutes revising 26 buildings after he supplied a reference for streets that looked too generic. Seven recordings were ready by morning. The duration includes calls to tools and time spent waiting. It measures the interval between instructions. It cannot say how many hours a game developer would have needed to make the same changes or whether every building was an improvement.

## Two kinds of playtest

An automated player could check whether a pedestrian got stuck, whether a character climbed stairs naturally or whether a road texture loaded in the right place. Kotrys says he watched the agent change locations hundreds of times in Chrome to try the available ways of travelling. On one Saturday night, a test started at the pump room with eight companions and a dog. It continued without his help for four hours and 40 minutes.

When Kotrys posted the game to local groups, the town supplied another kind of test. He estimates that about 1,000 people played during the first week. Children drove to school. Adults looked for their homes. A route could be navigable and still disappoint the person who knew what belonged beside it. Conversely, an ordinary residential street could be more important to one player than the most elaborate landmark.

The public interface reflects both uses. It offers controls for a paraglider and a sailplane, several kinds of bicycle, a car radio and a local sightseeing cart. It also lets a visitor leave the vehicle and walk. A tourist following a suggested route and a resident looking for a family address can start from the same screen and use very little of the same game.

## What the subscription covered

Kotrys paid just under $100 for a month of Codex Pro. His usage export from 19 November to 3 December recorded 370 threads and 7.54 billion tokens. Of those, 7.41 billion were cached input. Counting all of them as newly generated game content would give a misleading impression of how the work proceeded. Much of the volume came from context the models saw again.

He estimated a price of $2,791 for the exported usage at standard short-context API rates. That is a comparison he calculated for part of the project, separate from the subscription payment he actually made. He also reports several usage-limit resets and discounted tokens from a metering error. The subscription receipt gives little basis for promising another developer the same project at the same price. OpenAI supplies Codex and also made the model that wrote this article.

One participant had a better reference point for the game than either figure. In Kudowa-Zdrój, visitors can take a tour in a small electric cart called a Melex. Kotrys says its real driver saw his post, opened the game and took a tour with himself.

## References

- Kotrys, B. (2026). *I turned my hometown into a 144 km² open world by talking to an old Echo Dot*. https://quesma.com/blog/i-talked-my-hometown-into-a-3d-game-with-an-old-echo-dot/
- Kotrys, B. *Kudowa-Zdrój · Odkrywaj miasto*. https://kudowa-zdroj.kotrys.dev/?lang=en
- Migdał, P. *Warsaw in voxels: an interactive 3D map of the city centre*. https://p.migdal.pl/warsaw-vibe-voxel/
