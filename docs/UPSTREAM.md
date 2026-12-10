# Merge updates from upstream

[`upstream`](https://github.com/madgiraffe1/flclash-egress-guard) is the original Egress Guard repository. The fork's `main` branch tracks `upstream/main`. The default branch `flclashx` contains the FlClashX process and TUN checks, startup protection, automatic reconnect and English menu-bar interface.

## Automatic updates

GitHub Actions checks upstream daily at 03:17 UTC. You can also select **Run workflow** in [Sync upstream Guard](https://github.com/decemlabs/flclashx-egress-guard/actions/workflows/sync-upstream.yml) on `flclashx`. A manual run also checks the current build when there are no new commits.

When upstream advances, the workflow fast-forwards the fork's `main` and prepares a merge on top of `flclashx`. It runs the project checks, builds the Apple Silicon app and verifies its signature. After the checks pass, a pull request points to the exact tested commit and links to the ZIP in the workflow run's artifacts.

Review the pull request and use **Create a merge commit** so Git records the original upstream history. If `flclashx` has moved since the pull request was opened, run the workflow again to test against its current head. If the merge conflicts or any check fails, open the failed job's log. For a conflict, use the manual steps below. On public repositories GitHub can disable a schedule after 60 days without repository activity. Re-enable the workflow from the Actions page if needed.

## Manual updates and conflicts

For a fresh clone of the fork, add the upstream remote once:

```sh
git remote add upstream https://github.com/madgiraffe1/flclash-egress-guard.git
```

Start with a clean working tree. Update the fork's `main` branch and prepare the merge in a local branch based on `flclashx`:

```sh
git fetch upstream
git fetch origin
git push origin refs/remotes/upstream/main:refs/heads/main
git switch -c merge-upstream origin/flclashx
git merge --no-edit upstream/main
```

If the merge stops on conflicts, review both changes. Preserve the FlClashX bundle and privileged core checks, the firewall lock when the core or TUN goes down, the login and process watcher, and the English menu-bar interface. Run `git add` for the resolved files, then `git merge --continue`. To abandon an in-progress merge, use `git merge --abort`.

On macOS, review the merged change and run the checks before publishing:

```sh
git diff origin/flclashx HEAD
sh tests/check.sh
```

Before installing a merged build that changes the firewall or reconnect logic, check that quitting FlClashX locks the public internet and starting it again restores access without opening Guard. If boot protection changed, also verify the lock at startup and reconnect after login.

Publish the reviewed merge with a normal push. The push fails if `flclashx` advanced since you fetched it:

```sh
git push origin HEAD:refs/heads/flclashx
git switch flclashx
git merge --ff-only origin/flclashx
git branch -d merge-upstream
```
