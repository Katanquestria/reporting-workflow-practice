# Contributing

`master` is what the monthly reports are built from, so nobody pushes to it directly. Every change goes through a pull request.

1. Update `master`: `git switch master`, then `git pull`.
2. Create a branch named after the change: `git switch -c fix-month-order`.
3. Make one change per branch and run `pytest` before you push.
4. Open a pull request. Say what changed, why, and whether any report totals change.
5. Read the whole diff before merging. If totals change, check them against a separate calculation.
6. Merge, then delete the branch.
