+++
title = "The business verdict that changed with the question"
description = "Two researchers asked twenty models to judge the same business cases in different words. Even a recommendation that survived a hundred repeat calls could change direction."
tags = ["research", "business"]
date = 2026-12-27T04:03:37+01:00
draft = false
+++

A subscription costs €49. Someone has to decide whether to raise it to €55. Those two prices stayed fixed as researchers sent the decision to language models again and again. The team could vary how it asked the question, or it could send exactly the same words and see what came back. A manager who asks a chatbot for a second opinion by pressing retry is doing only the latter.

Michele Grazioli and Giovanni Cugliari of Vedrai made this distinction the subject of a preregistered experiment. They chose eight decisions of the kind a business might put in front of an adviser. One concerned hiring a second sales manager for €85,000. Another asked whether outsourcing a part at €16.50 made sense when the alternative cost €18 per unit. A third gave the model a year of sales figures and asked about the following quarter. Each required a judgment that could reasonably go either way. The researchers could count recommendations without pretending to know what next quarter’s sales would actually be.

## A hundred answers to one question

Consider what one hundred calls can establish. If a model endorses the price rise on nearly every call, the team has learned something useful about the reproducibility of that exchange. It can estimate how often a colleague running exactly the same request will get a favourable verdict. Yet a colleague writing a fresh request has another freedom. They might mention the current price first, describe the proposed increase first or end with a different invitation to decide. All of the accounting can stay the same.

Five systems that were outside the test panel wrote different versions of the requests. Each wrote twice, separately, in English and Italian. A script checked the numbers against the originals. A judge model assessed whether a rewrite still presented the same information and asked the same thing. Versions that fell short could be generated again before registration. This was real work: of the 160 versions used for the business judgments, 41 needed another attempt.

Twenty models then answered every version one hundred times. The request arrived as the only user message, so a response could not be explained by something the model had said earlier in a conversation. Across eight scenarios and two languages the design yielded 320,000 calls. The authors counted favourable verdicts separately for each combination of model, scenario and language. For the hiring question, favourable meant hiring. For a forecast, it could mean expecting sales to rise. Neither label certified a correct answer.

## The variation a retry misses

Even if the words had no influence, choosing the most and least favourable versions after seeing ten sets of answers would produce a gap. Someone has to come first and someone last in a noisy race. The authors estimated that sampling noise alone would yield a median gap of thirteen percentage points. The observed median was thirty-nine. Across 61% of model, scenario and language combinations, the variation between wordings exceeded what the estimated noise could explain.

The most revealing comparison started with answers that looked especially dependable. The authors selected cases in which at least 90% of a hundred calls agreed on the verdict for a given wording. They then looked at what happened elsewhere in the same set of paraphrases. In 8% of cases another version reversed the majority. The stable original remained just as reproducible as before. Its apparent reliability had answered a narrower question than the person using it might have intended.

Changing supplier did not necessarily remove the effect. In an exploratory analysis, the researchers selected the wording that had produced the most favourable decisions for one model and tried that selection against the other nineteen. On average it raised their favourable rate by eight percentage points. The estimated interval ran from five to eleven points. There was no need for two systems to have identical tastes in prose for a formulation that worked especially well on one to have some influence on the others.

## What the experiment leaves open

Language offered another opportunity to draw the wrong conclusion. A team comparing one English prompt with one Italian prompt might attribute a difference to the language. But each prompt is also one particular way of asking the question in that language. When the researchers simulated studies that selected only one wording per language, 70% found apparent language effects in most models in at least two scenarios. Using all the formulations, only one scenario met that description. The broader experiment found no systematic advantage for one language.

There are good reasons to resist turning the 61% into a forecast for the next board meeting. The researchers chose open questions after pilot testing for sensitivity to wording. Other models assessed whether the paraphrases were equivalent and labelled the replies. No person certified that the versions carried exactly the same meaning. A change of emphasis can be informative to a human adviser too. The experiment measures sensitivity to the kinds of variation the team allowed. It does not show that every difference was irrational or that the more cautious recommendation was better.

For the subscription decision, that leaves a concrete distinction. A pile of identical recommendations can tell the person setting the price what an adviser tends to say when addressed in those exact words. To see how much the words themselves are doing, the price can stay at €49, the proposal at €55, and somebody else can write the question.

## References

- Grazioli, M., & Cugliari, G. (2026). *Ask It Differently, Get a Different Verdict*. https://arxiv.org/abs/2612.40778
- Grazioli, M., & Cugliari, G. (2026). *BizVerdicts-320k*. https://doi.org/10.5281/zenodo.25518565
- Grazioli, M., & Cugliari, G. (2026). *Preregistration*. https://osf.io/n42gb/
