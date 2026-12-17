+++
title = "The Zero That Disproves a Coding Agent’s Claim"
description = "A tool called formal asks a coding agent to state exactly what its program should do. Two small examples show how a reviewer can tell a false claim from a failed attempt to prove a true one."
tags = ["agents", "tools", "projects"]
date = 2026-12-17T04:13:35+01:00
draft = false
+++

The answer in the project’s example is zero. A coding agent has been given a function that doubles a natural number and a claim that the result is always odd. The tool returns the input that breaks the claim. Double zero and the answer is zero. Divide that by two and the remainder is still zero, where the proposed property requires one.

A developer can settle this disagreement without reading a line of the agent’s reasoning. The input, the calculation and the expected result fit on a screen. A second example in the same project looks much the same at first. The tool once again reports trouble with a proof. This time changing the claim would be a mistake.

## When the claim survives the failed proof

The open-source project is called formal. It lets a coding agent describe a function and its desired behaviour in Lean, a language in which a computer can check mathematical proofs. The second example concerns a ring, where an index that passes the end wraps around to the beginning. For a ring of positive size, the wrapped index should always fall between zero and the size of the ring, excluding the upper bound. An implementation that returned the size itself could point one place past the last entry.

The first proof asks Lean’s arithmetic automation to establish the whole range at once. The project’s recorded response shows a failure on the fourth line. There is a crucial difference from the doubling example. The arithmetic procedure describes constraints under which a negative remainder might be possible. It has not produced an actual index and a positive ring size that give such a remainder.

The next proof keeps the claim exactly as written. It uses two results from Lean’s library about this particular remainder operation. One establishes that the result is at least zero when the divisor is positive. The other establishes that it is smaller than the divisor. Taken together, these are precisely the two bounds the program needs. The recorded result now lists the range property as verified.

## Who supplies the evidence

Formal itself requires no language model or API key. The agent working on the software chooses a property and writes down a mathematical version of the function. Formal can then look for values that contradict the property, try proof procedures or search a library for results that could help. A concrete failing input can spare the agent a long and fruitless attempt to prove a false statement.

The search for a counterexample uses Plausible, a property-testing framework for Lean. Its own documentation gives a simple example. Two arrays of the same length are claimed to be equal. Plausible returns two arrays with one entry each. One contains zero and the other contains one. Their lengths agree, their contents differ and the failure survives inspection without reference to how the examples were generated. If a search turns up no such pair, more work is needed to establish a universal claim.

When an agent supplies a successful proof, formal puts a different kind of evidence in front of the reviewer. Lean checks the proof. A second Lean process reads the specification separately and checks the declarations, without running the proof author’s code. Formal then sends the exported result through con-ron, an independently written checking kernel in Rust. Repeating the check in another Lean process alone would still leave both checks dependent on the same kernel implementation.

## What the proof leaves to a reviewer

The checker can do all of that work faithfully even when the specification leaves out something important. Consider the positive-size condition in the ring example. It makes both library results applicable. It also excludes an empty ring from the claim. If a caller can pass a size of zero, the reviewer still needs to know what the actual program does then.

Translation into mathematics can change an edge case. Lean assigns values to division and remainder by zero, and subtraction of natural numbers stops at zero. A source language may raise an exception or produce a negative result instead. Formal warns about some of these differences, including an unguarded zero divisor. It can also change a mathematical function on purpose and look again for a failing input. If the property still holds for a version with different behaviour, the author may have specified too little.

The two original examples leave different evidence on the screen. For the ring, the reviewer can read the assumption that the size is positive and the two results that establish the bounds. For doubling, the reviewer can put a finger on the single value that settles the question. No amount of work on a new proof will make twice zero odd.

## References

- Lean community. *Plausible: a property testing framework for Lean 4*. https://github.com/leanprover-community/plausible
- Lean Language Reference. *Elaboration and Compilation*. https://lean-lang.org/doc/reference/latest/Elaboration-and-Compilation/
- Yamafaktory. *formal: Lean 4 specs for any code*. https://github.com/yamafaktory/formal
