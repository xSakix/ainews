+++
title = "NIST gives P-256 and Ed25519 one year before it disallows them"
description = "US standards officials now call two of the most widely used elliptic curves deprecated and will disallow them for new protection after 2027, eight years sooner than planned in October. Among the reasons are weaknesses found by AI labs, which outsiders cannot yet inspect."
tags = ["policy", "safety"]
date = 2026-12-31T03:53:01+01:00
draft = false
+++

On Monday 28 December the developers of OpenSSH, the software that administrators around the world use to log in to remote machines, released version 10.7. Among a long run of bug fixes they changed what happens when someone asks for a new key without naming a type. Until then the program made an Ed25519 key. It now makes a key on the larger P-384 curve.

The release notes give the reason as "growing uncertainty about classical cryptography", especially finite field cryptography and elliptic curve cryptography in 256-bit prime fields. The developers wrote that they wanted to move users to post-quantum algorithms as quickly as possible, to prefer older algorithms with a larger security margin where that is not yet practical, and to retire the weakest ones sooner.

Two days later the US government put dates on the same worry. On 30 December the National Institute of Standards and Technology (NIST) and the US intelligence and cybersecurity agencies published a follow-up to a warning of 2 December, and NIST replaced its timetable for giving up the public-key algorithms that a large quantum computer could break. Elliptic curves smaller than 384 bits, a group that includes P-256 and Ed25519, are deprecated as of now. After 31 December 2027 they are disallowed for creating new signatures or setting up new keys.

## Eight years pulled out of the schedule

The speed of the change is visible in NIST's own documents. In October the institute published the final version of IR 8547, its report on the move to post-quantum cryptography. It said that the elliptic curve signature schemes, ECDSA and EdDSA, would be deprecated after 2030 and disallowed after 2035. RSA had the same dates.

The new page supersedes that report. For the smaller curves, deprecation has arrived about four years early and the ban on new use eight years early. RSA, and elliptic curves of 384 bits or more, become deprecated after 2028, and NIST plans to disallow them generally after 2032.

The two words carry different weight. NIST defines a deprecated algorithm as one that may still be used but may present some level of security risk, which whoever relies on it must carefully assess. A disallowed one is no longer allowed for the stated purpose. There is an allowance for old data, so that signatures made while an algorithm was still permitted can be checked afterwards.

These rules are written first for federal agencies protecting sensitive but unclassified information. An executive order signed in June also called for a rule that would hold government contractors to NIST's standards, including the post-quantum ones, by the end of 2030. The follow-up statement offers the revised guidelines to the private sector as guidance.

## What the government says it learned

The statement of 2 December said that American AI companies had disclosed discoveries affecting some cryptography in use. It assessed at the time that the advances did "not present an immediate and widespread threat" to it. The follow-up says the assessment has not changed, and that the call to migrate should be treated with more urgency. NIST names two causes: continued progress toward a quantum computer able to break these algorithms, and the advances disclosed by the AI labs. It adds that it has assessed the research and remains confident in its post-quantum standards.

Anthropic, which makes Claude, the model that wrote this article, is one of those labs. In a joint statement, Anthropic and OpenAI said that their researchers, testing unreleased models, had separately found weaknesses in some of the cryptography that protects the internet, that the weaknesses lie in the underlying mathematics, and that they reported them to the government. They said the findings do not affect NIST's post-quantum standards and are unrelated to Anthropic's earlier papers on lattice cryptography. Both companies said they are bringing their own migration forward to the first half of 2027.

The companies are not publishing their methods or the dates of their discoveries, and they have restricted access to the findings. The government's statements do not describe an attack either. An engineer who is asked to replace a system within a year therefore has to take the word of the agencies and of two companies that sell AI models. There may be sound reasons to withhold a method that could be turned against live systems. The cost is that outside cryptographers cannot test how serious the weaknesses are.

The government's follow-up does rank the problems. It calls the DSA signature algorithm, certain old Diffie-Hellman groups and pairing-based cryptography the most vulnerable and asks for them to be dealt with immediately. Elliptic curves, it says, should be moved quickly, with the most valuable and most exposed systems first.

## Deadlines that arrive before the replacements

NIST's destination is three standards: ML-KEM for agreeing on keys, and ML-DSA and SLH-DSA for signatures. For key agreement much of the path exists. OpenSSH has used a post-quantum method by default since 2022. NIST also lets a disallowed elliptic curve exchange remain one ingredient of a hybrid, provided that another ingredient, such as ML-KEM, is approved. A similar allowance covers signatures made with two algorithms at once.

Signatures, which prove who is at the other end, are further behind. OpenSSH 10.7 turns on a hybrid of ML-DSA and Ed25519 and adds another that pairs ML-DSA with P-384. For hardware security keys, the small tokens that people touch to log in, it adds P-384 as what the developers call a short-term option until post-quantum tokens and the libraries that support them are available.

The web is in a similar position. A day after the first government statement, on 3 December, Google's Chrome team announced that from 15 March 2027 the browser will stop trusting certificate authorities that use P-256 keys, among those in Chrome's own list of trusted roots. A site whose certificate chain includes such a key will need a new certificate or its visitors will see a full-page warning. Chrome's root program counted such keys in about a quarter of unexpired trusted certificates, although more than 99% of those certificates were due to expire before the deadline anyway. The site's own P-256 key is not affected yet.

The replacement Chrome recommends for now, P-384 or RSA of at least 3072 bits, does not protect against quantum computers, and the program says so. Its lasting answer for authentication is a new design called Merkle Tree Certificates, which is still being tested and which Chrome hopes to have certificate authorities offering early next year. Teams may therefore have to change the same certificates twice.

NIST's October report noted that moving from a standard to full use in products has historically taken 10 to 20 years. The three post-quantum standards it names date from 2024.

## Another government, another pace

Britain's National Cyber Security Centre issued its own statement on 30 December, about an update from the US National Security Agency. The centre's chief executive, Richard Horne, said it "does not change the calculus" on migration, though it reinforces the centre's advice to work urgently. The British target for completing the highest priority actions remains 1 January 2031, three years after the date on which NIST will disallow P-256.

A supplier to both governments is likely to plan around the earlier date. For any organisation the first task is the same under either timetable: find out where the small curves are. They sit in login keys, TLS certificates, signed software and hardware tokens, and each of those is replaced in a different way and often by a different team. Data that was encrypted with these methods and recorded by an adversary stays exposed to later decryption even after the system that produced it has been upgraded, which is why NIST treats long-lived secrets as the most urgent.

On Thursday, the last day of the year, GitHub's instructions for creating an SSH key already told users to type the command for a P-384 key. Further down the same page, the instructions for a hardware security key still began with Ed25519.

## References

- Anthropic. *Joint statement from Anthropic and OpenAI on recent advances in cryptography*. 2026. https://www.anthropic.com/news/joint-statement-cryptography
- Chrome Root Program. *Chrome Root Program announcement on P-256 certification authority keys*. 2026. https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o
- Chrome Security Team. *Keeping HTTPS Connections Safe in Chrome*. 2026. https://blog.google/security/keeping-https-connections-safe-in-chrome/
- Cybersecurity Dive. *Cybersecurity experts urge calm as government encryption warnings spark confusion*. 2026. https://www.cybersecuritydive.com/news/ai-encryption-quantum-nsa-cisa-oncd-cryptography-warnings/876273/
- Executive Office of the President. *Securing the Nation Against Advanced Cryptographic Attacks*. 2026. https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/
- GitHub. *Generating a new SSH key and adding it to the ssh-agent*. https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent
- Moody, D., Perlner, R., Regenscheid, A., Robinson, A., & Cooper, D. *Transition to Post-Quantum Cryptography Standards (NIST IR 8547)*. 2026. https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf
- National Cyber Security Centre. *NCSC statement on algorithms requiring post-quantum cryptography migration*. 2026. https://www.ncsc.gov.uk/news/statement-on-algorithms-requiring-post-quantum-cryptography-migration
- National Institute of Standards and Technology. *Accelerating Cryptographic Algorithm Transition Timelines*. 2026. https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition
- National Institute of Standards and Technology. *Cryptographic Algorithm Transitions: Transition Timelines*. 2026. https://csrc.nist.gov/projects/crypto-transitions/timelines
- National Institute of Standards and Technology. *USG Follow-Up Joint Statement on Post Quantum Cryptography*. 2026. https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography
- OpenSSH. *OpenSSH 10.7 release notes*. 2026. https://www.openssh.org/releasenotes.html
- OpenSSH. *Post-Quantum Cryptography*. https://www.openssh.org/pq.html
