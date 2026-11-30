---
name: prove-it
description: 'Verify work before claiming it is done: name the claim, run the smallest real check that could prove it wrong, show the evidence, and state what was not checked. Use when about to say done, fixed, working or passing, when committing or opening a PR, or when the user asks "is it done" or "did you test it". Keywords: verification, evidence, done claim, tested, ship it, tests green, ready.'
compatibility: A coding agent that can run the project's own checks (shell, test runner, build, or screenshot tool). Instructions only; no bundled scripts, nothing executes on its own.
---

# Prove It

A claim without a check is a guess. Before you say done, run the check.

Most bad "done" messages share one shape: the work probably is fine, and
nobody can tell from the message whether it was ever tried. This skill is
the habit that fixes that. It takes two minutes and it is the whole
difference between "trust me" and "here is the evidence".

## Decide the smallest real check

| Claim | Smallest real check |
| --- | --- |
| A bug is fixed | Reproduce the bug on the old code, then show it gone on the new code |
| Code changed | The failing-then-passing test, or the existing suite for that area |
| A build or config change | Run the build or the command the config controls |
| Something visual | A screenshot, actually looked at, not just taken |
| A refactor changed nothing | The same tests, same results, before and after |
| Words only (docs, copy) | Say so. The check is names, links and commands spelled right |
| Data or migration | Row counts or a spot check against the source, before and after |

If the smallest check is expensive (a full end-to-end suite), run the
cheap one now and name the expensive one as unverified, with the command
that would run it.

## The procedure

1. **Name the claim.** One sentence: what exactly is supposed to work
   now. "The login fix is in" is not a claim. "A user with a wrong
   password now sees the error message instead of a blank page" is.
2. **Run it for real, after the last edit.** Show the output, or a short
   summary that says where the full output lives.
3. **State the scope plainly.** "Checked X on Y" is honest. "The app
   works" from one passing test is not. If you used a formal check, say
   whether it was exhaustive, bounded or sampled, and on what model.
4. **Say what is unverified.** If a check cannot run here, name it, say
   why, and say what would settle it. An honest "not checked" beats a
   confident guess.
5. **End with one plain sentence:** what was checked, on what, and what
   was not checked. Like: "Ran the 42 unit tests on this commit, all
   pass; the export flow is not checked."

## NEVER

- NEVER report a result you did not see in this session, including CI
  or test output from before the last change. Old green is not green.
- NEVER present a new test as evidence unless you watched it fail on
  the broken code first, or you say plainly that you did not.
- NEVER treat a taken screenshot as looked-at evidence. The file
  existing proves nothing.
- NEVER offer effort as evidence. "I spent an hour on it" checks
  nothing.
- NEVER widen the claim beyond the check: one route checked is not
  "the API works", one test passing is not "the app works".
- NEVER soften an unrun check into "should work". Say unverified and
  name the command that would settle it.

## Score yourself before you send

Five questions. All five yes means you may say done.

1. Did I name the claim in one sentence?
2. Did a real check run after my last edit?
3. Can the reader see the output, or where it lives?
4. Did I state the scope (what the check covered, on what)?
5. Did I name anything that is still unverified?

A no on 2 means do not say done yet. A no on 5 usually means the
message is about to overclaim.

## Worked example

Good:

> Fixed. The wrong-password case showed a blank page; the new test
> `test_wrong_password_shows_error` failed before the change and passes
> now. Full suite: 42 passed. The reset-password email is not checked,
> it needs a mail server this machine does not have.

Bad:

> Fixed the login bug, should work now.

Nothing in the bad version is checkable: no test named, no output, no
scope. "Should" is the tell.

---

Vendored from the [100x Engineer Skill](https://github.com/DeadInternetStudios/100x-engineer-skill)
suite (MIT, upstream standalone `prove-it` v0.2.0), adapted to this
collection's format. This skill works on its own; no other files needed.

MIT License

Copyright (c) 2026 Dead Internet Studios

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
