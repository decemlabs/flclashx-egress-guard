# Merge updates from upstream

[`upstream`](https://github.com/madgiraffe1/flclash-egress-guard) is the original Egress Guard repository. The fork's `main` branch tracks `upstream/main`. The default branch `flclashx` contains the FlClashX process and TUN checks, startup protection, automatic reconnect and English menu-bar interface.

## Automatic updates

GitHub Actions checks upstream daily at 03:17 UTC. You can also select **Run workflow** in [Sync upstream Guard](https://github.com/decemlabs/flclashx-egress-guard/actions/workflows/sync-upstream.yml) on `flclashx`. A manual run also checks the current build when there are no new commits.

When upstream advances, the workflow prepares a merge on top of `flclashx`. It runs the project checks, builds the Apple Silicon app and verifies its signature. After all checks pass, it updates `main` to upstream and `flclashx` to the tested merge in a single Git push. The ZIP is available in the workflow run's artifacts.

If the merge conflicts, a check fails or either fork branch moves during verification, the workflow leaves both branches alone. Open the failed job's log for details. For a conflict, use the manual steps below. On public repositories GitHub can disable a schedule after 60 days without repository activity. Re-enable the workflow from the Actions page if needed.

## Manual updates and conflicts

For a fresh clone of the fork, add the upstream remote once:

```sh
git remote add upstream https://github.com/madgiraffe1/flclash-egress-guard.git
```

Start with a clean working tree and prepare the merge in a local branch based on `flclashx`:

```sh
git fetch upstream
git fetch origin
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

Publish both branches in one push. If either update would overwrite changes on GitHub, Git rejects both:

```sh
git push --atomic origin refs/remotes/upstream/main:refs/heads/main HEAD:refs/heads/flclashx
git switch flclashx
git merge --ff-only origin/flclashx
git branch -d merge-upstream
```
