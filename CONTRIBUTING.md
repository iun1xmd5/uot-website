# Contributing

## The one-minute version

```bash
git checkout main && git pull
git checkout -b ws1-my-change
# edit files
make test
git commit -am "content: ..."
git push -u origin ws1-my-change
gh pr create --fill
