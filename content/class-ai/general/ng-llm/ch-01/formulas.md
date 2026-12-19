# Lecture 1 · Set Up and Write Your First Tested Line — key equations

## The tokenizer

:::formula Character vocabulary
`chars = sorted(set(text))`
:::

:::formula The two tables
`stoi = {c: i for i, c in enumerate(chars)}`

`itos = {i: c for c, i in stoi.items()}`
:::

:::formula The round-trip test
`assert decode(encode(text)) == text`
:::

## Everyday commands

:::formula Switch the environment on
`.venv\Scripts\Activate.ps1` (PowerShell, Windows)

Scripts blocked? Once: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`
:::

:::formula Save a version
`git add <files>` then `git commit -m "what changed"`
:::
