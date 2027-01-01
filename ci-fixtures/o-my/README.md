# o-my CI fixture

Pinned **omy-c2-core-1** message shims used when `mowgli42/o-my` cannot be checked out
(private repo without a PAT, or repository removed from GitHub). Local dev should still
clone the real [o-my](https://github.com/mowgli42/o-my) sibling when available.

`scripts/ci-fetch-siblings.sh` copies this tree into `o-my/` on CI when a PAT clone fails.