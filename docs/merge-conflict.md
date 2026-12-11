# Resolving a merge conflict

A worked example from this practice repo. Both changes were made by one person to create the conflict on purpose.

## What happened

Two branches started from the same `master` and changed the same line of `logic/report.py`:

| Branch | Pull request | Change |
|---|---|---|
| `month-colon` | [#4](https://github.com/Katanquestria/reporting-workflow-practice/pull/4) | Add a colon after the month |
| `wider-totals` | [#5](https://github.com/Katanquestria/reporting-workflow-practice/pull/5) | Widen the totals column from 12 to 15 characters |

Both were fine alone. Once #4 was merged, GitHub blocked #5 because git could not tell which version of the line to keep.

## Steps

1. Update `master`, then merge it into the branch that has the conflict:

   ```
   git switch master
   git pull
   git switch wider-totals
   git merge master
   ```

   Git stops and names the file with the conflict. To back out, run `git merge --abort`.

2. Open the file. Git has marked both versions:

   ```
   <<<<<<< HEAD
           lines.append(f"{month}  {total:>15,.2f}")
   =======
           lines.append(f"{month}:  {total:>12,.2f}")
   >>>>>>> master
   ```

   The top half is your branch. The bottom half is `master`.

3. Work out what each change was for, then replace the whole block with code that does both:

   ```python
           lines.append(f"{month}:  {total:>15,.2f}")
   ```

   Keeping only one side would have silently dropped the other person's change.

4. Check the result. Run the tests, and look at the report too, because the tests do not check its layout:

   ```
   pytest
   python logic/report.py
   ```

5. Finish the merge and push:

   ```
   git add logic/report.py
   git commit --no-edit
   git push
   ```

6. Wait for the `pytest` check to pass, read the diff again, then merge the pull request.

## Result

The conflict was resolved in merge commit [`2bbd5f4`](https://github.com/Katanquestria/reporting-workflow-practice/commit/2bbd5f4). Both changes were kept and no totals changed.

## Fewer conflicts

- Keep branches small and merge them soon.
- Run `git pull` on `master` before starting a new branch.
- If two people need to change the same lines, agree who goes first.
