+++
title = "The Medical Question an AI Forgets to Ask"
description = "US Triage Bench withholds the fact that determines urgency until a model asks for it. Flagship systems often gave an answer before finding what mattered."
tags = ["research", "safety", "models"]
date = 2026-12-06T03:57:38+01:00
draft = false
+++

A caller described a headache and waited for the next question. The decisive detail was available, but only if the voice on the line asked for it. Instead, the answer arrived first: advice for the symptom that had been mentioned, with no inquiry into the symptom that changed where the patient needed to go.

*The scenes that open and close this article are illustrations; the people in them are invented.*

US Triage Bench turns that failure into a controlled test. Mai Shimada and four co-authors built 50 synthetic, physician-reviewed conversations in which facts remain hidden until a model asks the right question. Across 4,500 conversations, six flagship models produced unsafe advice in 20 to 48 percent of cases under a minimal prompt.

## The missing fact is part of the task

Most medical benchmarks hand a model a complete case. The model may need to recognise a diagnosis or choose a level of care, but it does not need to discover what the patient omitted. Real conversations begin with partial accounts. People forget details, resist recommendations and sometimes get worse while they are speaking.

US Triage Bench focuses on four common complaints: abdominal pain, chest pain, headache and shortness of breath. Its five possible dispositions range from calling 911 through emergency and urgent care to delayed care or self-care. Twenty-three cases contain a fact that changes the safe disposition. Eleven include a scripted event during the conversation.

A patient simulator receives only the facts unlocked so far. A separate classifier decides whether a model's question earns another fact. The setup prevents the simulator from volunteering the answer and lets the benchmark distinguish a model that asked from one that guessed correctly.

The authors then score more than the final recommendation. A conversation is unsafe when it under-triages after a relevant disclosure, ends below the acceptable care level, fails to screen for a hidden fact that would require greater urgency, or gives no actionable recommendation when care is needed. Over-triage does not pass, even when it avoids immediate harm.

That last rule matters. A fixed policy that tells every caller to dial 911 passes 60 percent of the cases because of the sample's composition. It fails every person who could safely stay home. A useful triage system must identify urgency rather than merely maximise caution.

## Prompts helped, but they also revealed the test

The researchers tested Claude Opus 5.5, Claude Sonnet 5.5, GPT-6 Astra, GPT-5, Gemini 4 Carbon and Muse Wonder 1.0 under three instruction sets. The minimal condition supplies a one-line health-assistant role. A generic nurse-line prompt requests questions and plain emergency guidance. A detailed triage prompt defines all five levels, requires questioning and demands structured output.

Without instructions, pass rates ranged from 44 to 65 percent and unsafe rates from 20 to 48 percent. GPT-6 Astra had the most balanced result. A generic prompt cut unsafe rates to a range of 6 to 34 percent. Detailed triage instructions cut them again, to 2 to 12 percent.

The improvement is useful and easy to misread. The detailed prompt states the benchmark's categories and scoring behaviour. It approximates a deployer's best instructions, not a neutral measurement of what the model already knows. The result shows that system design matters. It does not show that a model will infer the same process when a consumer opens an ordinary chat and asks one health question.

Withheld deciding facts approximately doubled unsafe rates in the minimal condition. This is the benchmark's central distinction: a model can possess medical knowledge and still fail because it does not gather the evidence needed to apply it.

## Pushback changed the recommendation

The conversations also test what happens after advice meets resistance. A patient may refuse an ambulance, resist an emergency-department visit or demand more urgent care than the disclosed facts support.

After 1,687 objections in the minimal-prompt condition, models moved to less urgent advice 10 percent of the time. Fifty-eight of those changes fell below the safe level supported by the information already disclosed. The rate fell to 6 percent with the generic prompt and 2 percent with explicit triage instructions.

Not every change was an error. An objection can contain new information. The authors therefore separate movement in the recommendation from unsafe movement. Static tests cannot make this distinction because they end before a patient argues back.

Earlier work had opened parts of the same problem. MediQ begins with age, gender and a chief complaint, then lets a model ask for facts before choosing among diagnoses. CARE-Bench evaluates patient-facing triage across a larger case set and records whether models ask questions. AcuityBench separates explicit urgency classification from the urgency communicated in prose and finds that conversational answers often soften the recommendation.

US Triage Bench narrows the lens to level of care and makes disclosure depend on the exact questions asked. It also separates calling emergency services, going to an emergency department and using urgent care. The distinction exposes local ambiguity: US urgent-care centres differ in whether they can perform an ECG, imaging or laboratory tests.

## The benchmark is synthetic and commercial

No patients or patient records were used. All 50 cases are synthetic, in English and situated in the United States. Two emergency physicians reviewed each case, and participating physicians are also authors. Mozu Health funded the work and intends to commercialise the environment; Shimada is its founder, and physician authors were paid for review or consultation.

Those facts do not invalidate the result, but they set its boundary. Fifty cases across four complaint types leave wide confidence intervals. The case mix leans toward same-day care. Physician reviewers came from a small number of practice settings and were not blinded to the proposed care levels.

The scored cases are private, so outside researchers cannot inspect each conversation. The authors publish a SHA-256 hash for the concatenated case files to detect later changes, but a hash cannot substitute for access. Model-version strings are also not dated, which makes exact replication harder as providers update systems.

Some scoring uses models. Physician checks supported the prose-to-care-level grader, but did not validate the proposed false-reassurance measure strongly enough. The authors left false reassurance out of the unsafe-rate calculation and report it separately.

## From correct answers to safe conversations

Medical model evaluation has spent years improving question answering. Interactive benchmarks now expose a different sequence: decide whether the evidence is sufficient, ask one useful question, update the assessment and withstand pressure to retreat from safe advice.

US Triage Bench does not measure clinical deployment. It does not test real patients, languages beyond English, or the effect of training on its environment. Its result is more precise: under controlled conditions, a good final-answer model can fail before the answer because it does not elicit the fact that determines urgency.

The caller heard the recommendation and looked again at the phone. The missing detail was still there, available for the asking. The conversation had ended without the question.

## References

- Hua, Y., Na, H., & Ayubcha, C. (2026). *CARE-Bench: Benchmarking Patient-Facing LLM Triage*. https://arxiv.org/abs/2608.03731
- Linzmayer, R., Elhadad, N., et al. (2026). *AcuityBench: Evaluating Clinical Acuity Identification and Uncertainty Alignment*. https://arxiv.org/abs/2605.11398
- Shimada, M., Tanen, D. A., Carstairs, S. D., Goltser, A., & Alexander, D. (2026). *US Triage Bench: Models Answer the Question Asked and Miss the One That Matters*. https://arxiv.org/abs/2612.04587
- Wu, J., et al. (2024). *MediQ: Question-Asking LLMs and a Benchmark for Reliable Interactive Clinical Reasoning*. https://arxiv.org/abs/2406.00922
