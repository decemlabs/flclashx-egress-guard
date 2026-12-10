# Merge updates from upstream

[`upstream`](https://github.com/madgiraffe1/flclash-egress-guard) is the original Egress Guard repository. The fork's `main` branch tracks `upstream/main`. The default branch `flclashx` contains the FlClashX process and TUN checks, startup protection, automatic reconnect and English menu-bar interface.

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
