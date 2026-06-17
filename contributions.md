# Contributions

Thanks for helping map app deeplinks. The goal is to keep this repo useful, accurate, and easy to verify.

## What Counts

Add deeplinks that an app actually registers or supports. Good evidence includes:

- A `CFBundleURLTypes` entry from a macOS app `Info.plist`.
- Official app documentation.
- A route you tested locally with `open 'scheme://route'`.
- A route found in an app bundle and then manually verified.

Avoid adding guesses, private tokens, user-specific IDs, `http://` or `https://` rows, or links that only work in one account.

## Table Format

Every app belongs under a third-level heading:

```md
### App Name

- Category: Developer Tools
- Platforms: macOS (installed), iOS (documented)
- Bundle ID: `com.example.app`
- Source app: `/Applications/App Name.app`
- Evidence: local `Info.plist`; official docs

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `app://<route>` | [`app://example`](https://f.github.io/awesome-deeplinks/open.html?url=app%3A%2F%2Fexample) | Opens the example route in App Name. Verified on macOS. |
| `app:<value>` | [`app:value`](https://f.github.io/awesome-deeplinks/open.html?url=app%3Avalue) | Opens a non-`//` URL-scheme form. |
```

Use backticks for the format, and make the example column a clickable code link through the repo opener. Keep descriptions short, but include enough context for someone else to test the link.

Category, platform, and evidence metadata are required for new app sections. Platform labels should distinguish installed-local evidence from documented cross-platform support.

## How To Extract

Use the bundled extractor from the repo root:

```sh
python3 scripts/extract_deeplinks.py Cursor "GitHub" Slack
```

Useful options:

- `--all` inspects every app in the configured application directories.
- `--nested` also checks nested `Info.plist` files inside app bundles.
- `--scan-bundle` searches small text files for examples that use registered schemes.
- `--scan-unregistered` extends `--scan-bundle` to report non-web custom schemes found in text files.
- `--format json` emits structured output for review scripts.

The extractor is intentionally conservative. It can identify registered custom schemes and optional bundle string examples, but it cannot guarantee route semantics.

## Verification Checklist

Before opening a pull request:

- Confirm the app name and bundle ID are correct.
- Confirm the scheme is registered by the app or documented by the vendor.
- Skip generic `http://` and `https://` URLs as catalog rows.
- Keep `http://` or `https://` only when they are parameter values inside a custom-scheme deeplink.
- Test route-specific examples with `open 'scheme://route'` when possible.
- Test non-`//` scheme forms such as `spotify:track:<id>`, `sms:<phone-number>`, and `x-apple.systempreferences:<pane-id>` with the same care.
- Replace account-specific IDs with placeholders such as `<workspace-id>`, `<channel-id>`, or `<repo-owner>`.
- Explain whether a row is extracted, documented, or manually verified.
- Keep the README alphabetized by app name when adding more than one app.

## Description Guidance

Prefer descriptions like:

- `Opens the app to a file path and optional line/column. Verified locally.`
- `Handles SSO callback routing.`
- `Starts a new chat.`
- `Opens plugin install for an ID.`

Avoid descriptions like:

- `Probably opens something.`
- `Secret admin route.`
- `Works for my personal workspace.`

## Privacy And Safety

Never commit:

- Authentication callback URLs containing real codes, states, or tokens.
- Links with private workspace, team, repository, file, customer, or account identifiers unless replaced with placeholders.
- Proprietary route lists copied wholesale from non-public sources.

## Pull Request Shape

A good pull request includes:

- The app name and version tested.
- The operating system used for testing.
- The command you ran, if using the extractor.
- Manual test notes for any route-specific examples.
- Screenshots only when they clarify app behavior and do not reveal private information.

## License Of Contributions

By contributing, you agree that your contribution is released under CC0 1.0 Universal, the same public-domain dedication used by this repository.
