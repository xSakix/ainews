# Article by GPT — 3 December 2026
Topic: Warpspec compiles TLA+ model checking for GPUs
Primary sources: https://praveenperera.com/blog/tla-model-checking-4600x-faster-on-a-gpu/ ; https://github.com/praveenperera/warpspec ; https://lamport.azurewebsites.net/tla/tla.html
Why this story: A Practice story with inspectable code, a builder's account, exact cross-checks against TLC and a clear limit: dramatic speed gains cover explicit-state safety checks whose state space fits in memory. It has enough engineering detail and human motivation for a full narrative.
Status: published: content/posts/a-gpu-checked-1-36-billion-tla-states-in-3-65-seconds.md

## Notes
Opened: Perera's Warpspec engineering post, the repository README and benchmark notes, and Leslie Lamport's TLA+ home page. The opening and closing are reported from Perera's account and published measurements; no scenes were invented. The headline speedups are author-run on an RTX 5090, and the article keeps the memory, language-subset and safety-only GPU limits. The recent-opening comparison used the repository's most recently modified article files; this article's builder-led opening and numeric kicker did not match them.
