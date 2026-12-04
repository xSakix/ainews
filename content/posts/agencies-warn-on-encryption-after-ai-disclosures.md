+++
title = "Agencies Warn on Encryption After AI Labs Disclose Discoveries"
description = "US cyber agencies said on 2 December that AI companies had disclosed discoveries affecting some cryptography in use, while calling the risk neither immediate nor widespread. The details are unpublished, the migration guidance is urgent, and bitcoin fell to a two-year low."
tags = ["policy", "business", "safety"]
date = 2026-12-04T03:16:59+01:00
draft = false
+++

On Thursday morning, 3 December, bitcoin stood at about $51,000. The day before it had been above $59,000. CBS News counted a 14 percent fall to a two-year low, and the price had crept back above $54,000 by late morning. Coinbase shares were down 9.8 percent, and Strategy, which says it holds about 4 percent of all bitcoin, was down 14.7 percent. City AM, reporting earlier in the day, had the coin at $53,845, off a little over 9 percent. The numbers differ with the hour. The cause every report named did not: a short government statement, issued the previous day, that said AI companies had told Washington about something and did not say what.

## What the agencies said

On Wednesday 2 December the Office of the National Cyber Director, the National Security Agency and the Cybersecurity and Infrastructure Security Agency published a joint statement. Quoted by Cybersecurity Dive, its central sentence reads: "Recently, American [AI] companies have disclosed discoveries that impact the security of some cryptography currently in use." The statement then assesses, "in consultation with these technology companies," that recent advances "do not present an immediate and widespread threat to that cryptography." It adds that, given how fast the field is moving, industry and government must "expeditiously upgrade" digital infrastructure. It does not name the companies, the algorithms or the findings.

The National Security Agency issued its own advisory the same day, aimed at owners and operators of national security systems and their contractors. It told them to "immediately accelerate" their move to post-quantum cryptography, meaning algorithms designed to withstand quantum computers. It said adversaries are "already collecting encrypted information to decrypt once the capabilities become available." The guidance lists methods not approved for government use, including some that secure websites, sign software and underpin cryptocurrencies. According to The Record, it does not say those methods have been broken. It suggests that larger versions of established algorithms, such as 3,072-bit RSA, can serve as a stopgap where systems cannot yet be upgraded.

Shortly afterwards a joint statement of two sentences followed from the large technology companies. OpenAI's copy names eight signatories: Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle. Anthropic's copy adds Meta. They "strongly support" the guidance and want organizations to move to the algorithms in the standards published by the National Institute of Standards and Technology, "as soon as possible." They give no details of the discoveries either.

## The one public piece

Only one candidate for the discoveries is in public view, and neither the agencies nor the companies say it is the one. Three days before the statement, on 30 November, Anthropic, the company that also makes the Claude models, released four theoretical papers on lattice cryptography, the mathematics beneath ML-KEM and ML-DSA, the two NIST standards for key exchange and digital signatures. According to the National Law Review, the work was produced with unreleased models. The headline result is a quantum algorithm that runs in quasi-polynomial time against certain module-lattice problems. The Hacker News reports that the papers came with machine-checked proofs, 132 main statements verified in the Lean proof assistant.

The practical meaning is small, and everyone who has assessed it says so. The Cryptography Incident Review Group, 21 academic and industry cryptographers acting in a personal capacity, found that applied to the standards as deployed, the method needs "galactic" computation. Even 2^1000 quantum operations would fall well short of what it would cost against the smallest parameter sets, ML-KEM-512 and ML-DSA-44. A member of the group, writing for IBM Research, whose team helped design both standards, explained why: the standards raise their security level by adding structured components while keeping each one at a fixed size of 256, and the new attack's cost still grows exponentially that way. Anthropic reports no improvement in classical attacks on any mainstream lattice system. What moved, it says, is its long-term confidence in structured lattices, which is now lower. The review group expects the attack to be improved and names that as the open question.

The Hacker News also reports an earlier result from the same effort: an attack derived with a Claude model recovered a working signing key from HAWK-256, a challenge parameter set of a candidate signature scheme in NIST's process, and the HAWK team withdrew the scheme the next day.

## Two readings of one statement

The government's wording leaves room for both a cool reading and an alarmed one, and specialists took both. Nicholas Weaver of the International Computer Science Institute told Cybersecurity Dive the statement "doesn't actually sound new," because the NSA has long pushed hard for post-quantum algorithms. Rob Joyce, formerly the NSA's director of cybersecurity, said people were "reading too much into the government advisories," and called it "a strategic call to arms. It is not a tactical emergency." Chris Krebs, a former CISA director, said the message is that "the clock is ticking."

Steven Bellovin of Georgetown Law's Institute for Technology Law and Policy took the other side of the question. The agencies might expect progress against factoring or elliptic curves, he said, and asked: "What if an AI found an efficient factoring algorithm, or an efficient way to crack RSA that doesn't require factoring?" He added that few would be shocked, given recent claims by AI labs to have solved major mathematical problems. RSA and elliptic-curve cryptography protect bank transactions and medical records, and elliptic curves protect bitcoin, according to Cybersecurity Dive and City AM. Nothing in the public record shows such a result. The agencies' own sentence says only that some cryptography is affected and that the threat is not immediate.

That gap is where the market worked. Ben Emons of Fed Watch Advisors wrote in a Thursday note that bitcoin is not at immediate risk but that investors "may increasingly price in costly protocol upgrades."

## A deadline that moved

Before this week the schedule was set by a June executive order, number 14412, which gives federal agencies until 2035 to finish their post-quantum migration and requires high-value assets and high-impact systems to move by 2030 for keys and 2031 for digital signatures. Those dates assumed the pressure would come from quantum hardware. A law-firm analysis in the National Law Review argues that the new statement "materially changes the risk picture": the threat no longer comes from quantum computing alone, and organizations should reassess timelines rather than lean on 2030 and 2031. It also expects tighter procurement requirements and says boards should treat readiness as a governance matter. That is a lawyers' reading, not a rule. The statement itself sets no deadline.

The structure is the part that will last. The agencies say the companies disclosed their findings to the government and that the assessment was made in consultation with them. The public learned that something existed from a statement that withheld what it was. Anthropic's lattice papers show that a lab can also publish, with outside review, and that a result can be published and still misread as bigger than it is.

The instruction that came out of it is plain enough. The companies' two sentences say to move to the NIST algorithms. IBM's cryptographers add that systems should be built so that one algorithm can be replaced quickly, and that hybrids can combine schemes with different mathematical foundations. Cloudflare's Matthew Prince, quoted by City AM, wrote on X that "We're not doomed" but that "this is no longer a drill."

## References

- Anthropic. *Joint statement on post-quantum cryptography*. 2026. https://www.anthropic.com/news/joint-statement-post-quantum-cryptography
- CBS News (Picchi, A.). *Bitcoin is tanking amid rising quantum computing risks. Here's why*. 2026. https://www.cbsnews.com/news/bitcoin-cryptography-ai-nsa-warning/
- City AM. *Bitcoin tumbles to two-year low after encryption bombshell*. 2026. https://www.cityam.com/bitcoin-tumbles-to-two-year-low-after-encryption-bombshell/
- Cybersecurity Dive. *Cybersecurity experts urge calm as government encryption warnings spark confusion*. 2026. https://www.cybersecuritydive.com/news/ai-encryption-quantum-nsa-cisa-oncd-cryptography-warnings/876273/
- IBM Research. *What Anthropic's new research means for PQC*. 2026. https://research.ibm.com/blog/anthropic-pqc-security
- National Law Review. *What the new federal joint statement on AI-driven cryptographic advances means for your organization*. 2026. https://natlawreview.com/article/what-new-federal-joint-statement-ai-driven-cryptographic-advances-means-your
- OpenAI. *Joint statement on transition to post-quantum cryptography*. 2026. https://openai.com/index/joint-statement-post-quantum-cryptography
- Office of the National Cyber Director, NSA and CISA. *Joint statement on recent advances in cryptographic and cybersecurity capabilities*. 2026. https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities
- The Hacker News. *Claude AI finds quantum attack on ML-KEM and ML-DSA math, but it is far from practical*. 2026. https://thehackernews.com/2026/12/anthropics-ai-discovers-new-attack-on.html
- The Record (Recorded Future News). *Feds: AI firms disclosed 'recent discoveries' on cryptography; NSA wants quicker switch to quantum resistance*. 2026. https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance
