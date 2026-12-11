+++
title = "The Test DiffCI Skipped and the Failure It Missed"
description = "DiffCI missed a failure because a test read a file without importing it. Three public studies show how the choice of what to count changes the case for running fewer tests."
tags = ["agents", "tools", "projects"]
date = 2026-12-11T04:09:48+01:00
draft = false
+++

On November 26, a change to DentalPresence altered the way a dental practice’s page read its profile. A test existed for exactly that kind of change. It opened the page’s source file, read it as text and checked for a pattern. When DiffCI drew up the list of tests to run, it left that one out.

The full suite caught the failure. Two commits later, the fix was in. In between, another build went red for the same reason. Anyone counting failed builds would see two red marks. Anyone trying to understand what the test selector had missed would find one new mistake and a fairly precise account of how it happened.

Aditya Kale, the primary maintainer of DiffCI, published that account alongside a running record of the tool’s performance. It gives a developer considering a faster test run something unusually useful to look for in a codebase. Somewhere in the tests there may be a file that depends on another file without ever importing it.

## A relationship the graph could not see

An import leaves a visible trail. A page calls a function in a module, another module imports that page, and a test imports the second module. A program can follow those connections backwards from an edited function and assemble a list of tests that might exercise the change. The same idea works across packages when the build configuration describes how they fit together.

A test that treats the source as a document has a different relationship to the program. It can check for a particular expression without executing a single line of the file. The dependency is obvious to a reader who sees the path in the test. For a tool following imports, the trail ends before it reaches that reader’s evidence.

Kale proposed tracing the literal paths that tests read. That would give the selector a concrete connection to follow in cases like the practice page. It also explains why the tool often recommends running everything when a change touches configuration. A small edit to a package manifest can affect a large part of a project, and the graph may give no reliable way to draw a boundary around it.

## Which changes actually broke something?

The most tempting figure in the project’s record is one miss in 142 checked decisions to leave tests out. Only three of those 142 changes produced a failing run. The many successful builds establish that the selector often had room to save time. They offer little evidence about how well it recognises the particular test that will turn red.

Even the full run had limits. One set of route tests for DentalPresence used a separate environment and was absent from the comparison. A missed failure there could never have entered the count. The record distinguishes that gap from a successful check, an important detail for teams whose integration tests run in a different job from their unit tests.

In another study, Kale began with failed builds from two repositories developed with coding agents. He replayed each change in a separate container. When a stage failed, he ran it again on the version that preceded the change. If the earlier version passed, the new change had introduced a failure. If it failed too, a developer going back through the history would have to look further.

Roughly seven in ten failing commits inherited a problem. Among the 38 that introduced breakage, the local checks would have caught 32 before the push. Those six remaining cases describe a different risk from the single missed test in the earlier record. This replay asked how often the whole process would warn a developer in time, across several kinds of checks.

The team also deliberately introduced 393 small mistakes, including changes to comparisons and boundary conditions. The full suite detected 186. The selected tests caught 185 of those. A reader looking only at the last two numbers could easily miss the larger gap. More than half the artificial faults survived even when every test ran. Adding another test to the selection cannot catch a fault that none of the tests can recognise.

## Where the minutes go

For a timing comparison, Kale used six historical merges from the public Cal.com repository. The researchers ran the tests in their own environment. Cal.com had no part in the trial. A rule fixed in advance picked five of the six merges, limiting the opportunity to choose especially flattering examples after seeing the timings.

The selector chose between one and five files from about 250. After accounting for analysis, the testing stage shrank by 86% to 91.6%. A developer waiting for the entire job would have experienced a smaller change. Both routes still had to install dependencies and prepare the environment. Once those steps entered the calculation, the saving fell to 44.2%.

That distinction matters when a coding agent repeats a check several times on one machine. It may already have the dependencies installed. A fresh worker in a continuous integration service may have to fetch them for every run. The same selection can save a large share of one wait and a modest share of another, even if the tests themselves take exactly the same time.

On November 28, the two repositories in Kale’s own record began letting DiffCI choose which tests their regular builds would run. Every night they still run the complete suite and record failures that the shorter runs missed. On November 26, it took that second view of the code to reveal the link between a practice page and a test that opened it as a piece of text.

## References

- DiffCI (2026). *DiffCI Core*. https://github.com/DiffCI/core
- Kale, A. (2026). *Change-aware test selection on cal.com*. https://diffci.com/case-studies/calcom
- Kale, A. (2026). *Two months of DiffCI on its own repositories*. https://diffci.com/case-studies/dogfood-record
- Kale, A. (2026). *Would DiffCI have caught agent-introduced CI breakage before the push?* https://diffci.com/case-studies/agent-breakage-replay
