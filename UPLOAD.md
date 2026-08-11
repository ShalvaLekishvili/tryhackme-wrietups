# Upload this repository to GitHub

The recommended repository name is **`tryhackme-writeups`**.

## Option A — GitHub CLI

From inside the extracted repository:

```bash
git init
git add .
git commit -m "Initial TryHackMe writeups archive"
gh repo create tryhackme-writeups --private --source=. --remote=origin --push
```

Change `--private` to `--public` only if you intentionally want the room answers and flags to be publicly visible.

## Option B — standard Git

Create an empty repository named `tryhackme-writeups` on GitHub, then run:

```bash
git init
git branch -M main
git add .
git commit -m "Initial TryHackMe writeups archive"
git remote add origin https://github.com/YOUR-USERNAME/tryhackme-writeups.git
git push -u origin main
```

## Optional GitHub Pages

After pushing:

1. Open **Settings → Pages**.
2. Choose **Deploy from a branch**.
3. Select `main` and `/docs`.
4. Save.

The Pages site provides client-side search across the recovered Q&A archive.
