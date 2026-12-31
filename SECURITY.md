# Security

- Personal project. Only made-up code and sample text. No employer or client material, ever.
- No secrets in git: no API keys, tokens, passwords or `.env` files. `.gitignore` and a pre-commit hook (`sh scripts/install-hooks.sh`) block them.
- Keep a personal deny list of words (employer and client names) in `~/.config/ai-for-it/denylist.txt`, outside the repository. The hook blocks commits that contain them.
- If you find a problem, open a private security advisory (Security tab, "Report a vulnerability").
