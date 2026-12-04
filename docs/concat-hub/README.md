# Concat Hub developer docs (offline mirror tool)

CodeReel was wired against Concat's developer docs at https://concatapp.com/docs (fetched 4 Dec 2026, 166 pages,
listed in `pages.txt`). The page text itself is © the Concat project and is **not** redistributed here; run

```bash
bash docs/concat-hub/mirror.sh      # writes html/ + txt/ next to this file (git-ignored)
```

to get the same offline copy. For the API CodeReel uses see [../CONCAT.md](../CONCAT.md) and
[../tools/concat.md](../tools/concat.md); the live schema is `concat-cli api` → `{"method":"version"}` / `concat --schema`.
