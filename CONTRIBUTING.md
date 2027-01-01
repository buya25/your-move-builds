# Contributing to YOUR MOVE

Welcome — this repo is built by its audience, one Move at a time. Here's how to play.

## The rules

1. **One gap at a time.** Only the current Move (named in the root README and the build's README) is open for code. Ideas for later Moves are welcome — as Issues, not PRs.
2. **Code must run.** Paste-ready, working code. If it doesn't run, it doesn't merge. Tell us how you tested it.
3. **The maintainer merges.** Nobody pushes directly to `main`. Everything arrives as a Pull Request (or as comment code the maintainer ports in, with credit).
4. **Every merged contributor is credited** — by name in the build's README, in the version table, and tagged in the BUILD UPDATE comment on the launch post.

## Pull Request flow

1. **Fork** this repo.
2. Create a branch: `move-<n>-<short-name>` (e.g. `move-1-chunked-stream`).
3. Implement the current Move inside the current build's folder (`builds/<build>/`). Keep the change focused on the Move — unrelated refactors won't be merged.
4. Run it. Note in the PR description: what you changed, how you tested it, and anything still broken.
5. Open the PR against `main` and link it in a comment under the launch post if you want the thread to see it.
6. The best PR for the Move is merged and tagged as the next version. Others stay visible — good ideas often get folded into later Moves, with credit.

## Proposing a Next Move (Issues)

Use the **Next Move proposal** issue template: what to build or fix, why it matters, and a sketch of the approach. The maintainer picks future gaps from these (and from the best questions in the post comments).

## Comment contributions

Not on GitHub? No problem. Drop your code in the comments of the launch post. If your version wins, the maintainer will commit it here under your name and tag you in the BUILD UPDATE.

## Code of conduct (the short version)

It's a workshop. Critique code hard, credit people loudly, be kind. Corrections with a fix are gold; corrections without one are just noise.
