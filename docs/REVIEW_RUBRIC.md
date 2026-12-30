# How pull requests are reviewed here

Thanks for sending a pull request. This page writes down how I review, merge and close PRs on this repo, so you know what to expect before you start and while you wait. It sits alongside [CONTRIBUTING.md](../CONTRIBUTING.md), which covers setup and the ground rules. If anything here is unclear, ask on the issue or the PR.

## Before you start

- **Pick an open issue and say you'd like to work on it.** A short comment like "I'd like to take this" is enough. If nobody else is on it, I'll assign it to you. Claiming matters: if two people open PRs for the same issue, the claim and the order the PRs arrived both count when I decide which one to keep.
- **For anything bigger than a small fix, open an issue first** so we can agree on the approach before you write code.
- Small fixes, typos and obvious doc corrections don't need an issue.

## What I look for

1. **It fits the issue.** The PR does what the linked issue asks, including its acceptance criteria, and doesn't mix in unrelated changes. Link the issue in the description (`Closes #<issue number>`).
2. **Tests and CI are green.** CI runs `pytest` on Python 3.9 to 3.13 and `mypy predict_then_compile`, so both need to pass. Please run them locally before pushing.
3. **No behavior change without a test.** Every bug fix or new feature comes with a test that fails before the change and passes after. Tests must run without the AgentRisk dataset or API keys.
4. **The ground rules still hold.** The compiler stays deterministic, and invalid or ambiguous input fails closed instead of quietly falling back to something permissive.
5. **Docs are updated.** If users will notice the change, update the README or the relevant docs page, and add a line under `## [Unreleased]` in `CHANGELOG.md`.
6. **Policy packs follow the template.** A community pack uses [policies/community/TEMPLATE.md](../policies/community/TEMPLATE.md), names you as the author, and is listed in the table in [policies/community/README.md](../policies/community/README.md).

If something is missing, I'll say so on the PR and wait for you to push a fix. Small things like a changelog conflict or a broken Markdown table are normal, and fixing them is part of the review.

## When two PRs solve the same issue

This happens a lot, and it isn't anyone's fault. Here's how I handle it:

- The first **complete** PR wins. Complete means it does what the issue asks, has tests, and passes CI.
- A PR that arrived first but is missing tests or fails CI doesn't automatically win over a later one that is complete.
- If someone claimed the issue and was assigned it, their PR gets priority as long as it's complete. Please don't open a PR on an issue that's assigned to someone else unless they've gone quiet for a while.
- If I close your PR as a duplicate, I'll say which PR landed instead. It doesn't reflect on your work, and you're always welcome to pick up another issue.

## AI-assisted pull requests

Using AI tools is fine. You're responsible for what you submit, though, so please read the diff, run the tests yourself, and be ready to explain the change. If a tool wrote a substantial part, mention it in the PR description, as the PR template asks. A PR that clearly wasn't read by its author, for example one that changes files the issue never mentions or adds tests that don't test anything, will get a request to rework it.

## How long review takes

I aim to respond within a week, as CONTRIBUTING.md says. In practice most PRs get a first reply sooner than that, usually within a day. Small, focused PRs are the quickest to review. If a week goes by without a reply, a polite ping on the PR is welcome.

Sometimes a PR is ready but conflicts with something that merged in the meantime, usually `CHANGELOG.md`. I'll ask you to rebase onto `main` (or merge `main` into your branch) and keep both sets of changes. Once that's green, it gets merged.

## Why a PR might be declined

- It duplicates a PR that already landed for the same issue.
- It changes behavior outside what the issue asked for, or mixes several unrelated changes.
- It changes behavior without tests, or breaks existing tests or `mypy`.
- It makes the compiler non-deterministic, or makes invalid input fall back to a permissive result.
- It includes dataset files, API keys, cached model responses, or text copied from a source whose license doesn't allow redistribution.
- It doesn't fit the project, for example a large new dependency or feature nobody asked for. In that case I'll usually suggest opening an issue to discuss it first.

A closed PR isn't a judgment on you. If you think I got it wrong, say so on the PR and I'll take another look.

## After the merge

Thanks for contributing. If you'd like to keep going, the issues labeled [`good first issue`](https://github.com/sudheervallandas/predict-then-compile/labels/good%20first%20issue) and [`help wanted`](https://github.com/sudheervallandas/predict-then-compile/labels/help%20wanted) are a good place to look next.
