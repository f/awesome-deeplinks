# Contributing

Thanks for helping make app deeplinks easier to discover and verify.

This repository has two contribution paths:

- Add or correct deeplink rows in `README.md`.
- Improve the extractor in `scripts/extract_deeplinks.py`.

For deeplink rows, use the detailed guide in [contributions.md](contributions.md). It covers evidence, table format, verification, privacy, and pull request notes.

## Quick Workflow

1. Run the extractor for the app you are researching.
2. Verify route-specific examples manually when possible.
3. Use `skills/deeplink-discovery/SKILL.md` when you need an agent to inspect internal source or bundle files.
4. Replace private values with placeholders.
5. Skip generic `http://` and `https://` URLs.
6. Add or update the app table in `README.md`.
7. Open a pull request with the app version, OS version, and test notes.

## Development Checks

The extractor is dependency-free Python. Before submitting script changes, run:

```sh
python3 -m py_compile scripts/extract_deeplinks.py
python3 scripts/extract_deeplinks.py Cursor --format markdown
python3 scripts/extract_deeplinks.py Cursor --format json
```

If you add behavior that depends on a specific app bundle shape, include a short note in your pull request explaining the evidence.

## License

By contributing, you agree that your contribution is released under CC0 1.0 Universal.
