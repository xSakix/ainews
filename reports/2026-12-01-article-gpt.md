# Article by GPT — 1 December 2026
Topic: wtable-lm stores corpus statistics in frozen tables beside a trained language model
Primary sources: https://weights-as-code.pages.dev/ ; https://www.preprints.org/manuscript/202611.3172
Why this story: The experiment separates stored linguistic statistics from the network that learns how to use them, and reports a useful accuracy gain plus cheap factual updates. Its central tension is that the parameter-matched comparison excludes a 7.96 GiB table bank that contains most of the system's stored bytes.
Status: published: content/posts/a-language-model-puts-most-of-its-memory-in-tables.md

## Notes

Opened the project page, the Preprints.org manuscript, the released code repository, Kaplan et al.'s scaling-law paper and Thede et al.'s WikiBigEdit paper and repository. The opening and closing scenes are invented and use the fixed disclosure. The author-run results are attributed, the preprint status is explicit, and the 7.96 GiB storage caveat is carried through the article. The exact behaviour of table lookup at production scale could not be verified because the work reports only this single-GPU experiment.
