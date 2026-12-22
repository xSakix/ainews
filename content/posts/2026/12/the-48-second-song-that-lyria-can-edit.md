+++
title = "The 48-Second Song That Lyria Can Edit"
description = "Google’s Lyria 4 gives a musician a way to change one part of a recording after hearing it. The model’s plan for a short song shows how it identifies what to keep."
tags = ["models", "tools"]
date = 2026-12-16T04:28:09+01:00
draft = false
+++

The plan for *Cool Right Down* calls for 92 beats per minute. In the 48 seconds that Google allotted the track, there is room for a verse, a pre-chorus and a chorus. Each has a place on the clock, words to sing and a set of musical cues. Google published the plan alongside its December 15 release of Lyria 4. A musician can read the arrangement before hearing a note.

That sequence matters most on the second take. A listener might like the melody and want a different instrument behind it. Describing the whole song again would leave the model to guess which parts of its first performance were worth keeping. Giving the instruction a place in an existing arrangement makes a narrower request possible.

## Two ways to point to a change

Google describes two kinds of edit. One selects time. A musician can choose the passage that contains an unsatisfactory lyric and ask for new words there. The other selects an instrumental layer, commonly called a stem. It can extend across several sections. The musician can ask for a different accompaniment while keeping the vocal line, then export the result from Flow Music into a digital audio workstation.

For an existing recording, Google says Lyria first identifies sections, instruments, transitions, lyrics and tempo. For a new composition, it lays those details out before generating the sound. The model card describes the underlying audio system as a diffusion model operating on compressed representations of sound over time. The plan gives the musician a way to refer to the verse or the drums without having to describe those representations.

## What the listener heard

In March, Lyria 3 Pro could already generate a track up to three minutes long. Lyria 4 accepts requests for roughly 45 seconds to five minutes, with a default of up to three minutes. The longer ceiling matters for a full arrangement. For the 48-second example, the more consequential change is being able to return to a few seconds inside it.

Google compared the new model with Lyria 3.5 in listening tests. Its evaluators preferred the new output overall and rated it higher for clarity and for how well the parts held together. They also heard fewer pronunciation errors. Those judgments concern the resulting music. They do not tell a producer how often a requested edit will preserve a particular performance exactly.

## Where the recording goes

At launch, the choice of interface determines what the musician can supply. Flow Music offers section and stem edits. Developers can send instrumental recordings through the Gemini API, while vocal uploads there are due later. Eligible Ultra subscribers can generate music in the Gemini app, but its initial preview leaves out editing. The model card also describes regional restrictions on uploading human voices.

Google says it embeds a SynthID watermark in both generated and edited audio. A singer who keeps the melody and asks only for a different backing arrangement can therefore leave with a marked track. The mark identifies the involvement of Google's system. Listening to the final chorus of *Cool Right Down* is a different exercise. To see which musical decisions preceded the recording, the listener can go back to that small diagram, find the chorus on the clock and read the cues written for it.

## References

- Google (2026). *Lyria 3 Pro: Create longer tracks in more Google products*. https://blog.google/innovation-and-ai/technology/ai/lyria-3-pro/
- Google DeepMind (2026). *Lyria 4 model card*. https://deepmind.google/models/model-cards/lyria-4/
- The Lyria Team (2026). *Lyria 4: Evolving music generation into co-production*. https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/
