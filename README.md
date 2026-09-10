<div align="center">

# Awesome Deeplinks

**A public-domain catalog of app deeplinks, custom URL schemes, and the tooling to discover them.**

<p>
  <a href="LICENSE"><img alt="License: CC0 1.0" src="https://img.shields.io/badge/license-CC0--1.0-lightgrey.svg"></a>
  <a href="contributions.md"><img alt="Contributions welcome" src="https://img.shields.io/badge/contributions-welcome-brightgreen.svg"></a>
  <img alt="Platform: macOS extractor" src="https://img.shields.io/badge/extractor-macOS-blue.svg">
  <img alt="Format: Markdown tables" src="https://img.shields.io/badge/catalog-Markdown%20tables-informational.svg">
</p>

<p>
  <code>codex://threads/new?prompt=&lt;text&gt;</code>
  &nbsp;|&nbsp;
  <code>claude://code/new?q=&lt;text&gt;</code>
  &nbsp;|&nbsp;
  <code>slack://channel?team=&lt;id&gt;&amp;id=&lt;id&gt;</code>
  &nbsp;|&nbsp;
  <code>spotify:track:&lt;id&gt;</code>
</p>

<p>
  Find the app. Extract the scheme. Inspect the handler. Verify the route. Share the table.
</p>

</div>

## Why This Exists

Apps expose useful entry points through custom URL schemes, but those links are often scattered across docs, app bundles, source snippets, and local experiments. Awesome Deeplinks is a shared index for that knowledge, with a small macOS extractor and a repo-local agent skill to make discovery repeatable.

The catalog favors evidence over folklore. Extracted rows are starting points: a declared URL scheme proves an app can receive that scheme, but route-level behavior should be manually verified before adding precise descriptions.

## Contents

- [Quick Start](#quick-start)
- [Catalog Format](#catalog-format)
- [Extractor](#extractor)
- [Agent Skill](#agent-skill)
- [App Categories](#app-categories)
- [Platform Index](#platform-index)
- [Apps](#apps)
- [Sources](#sources)
- [Contributing](#contributing)
- [Community](#community)
- [License](#license)

## Quick Start

Run the extractor against installed apps:

```sh
python3 scripts/extract_deeplinks.py Cursor "GitHub" Slack
```

Scan every app in `/Applications`, `~/Applications`, and `/System/Applications`:

```sh
python3 scripts/extract_deeplinks.py --all
```

Export JSON for review scripts or downstream tooling:

```sh
python3 scripts/extract_deeplinks.py Cursor --format json
```

## Catalog Format

Every app lives under its own third-level heading. Each app section includes category, platform, bundle, source-app, and evidence metadata before the deeplink table:

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `scheme://<route>` | [`scheme://example`](https://f.github.io/awesome-deeplinks/open.html?url=scheme%3A%2F%2Fexample) | Opens a concrete app route. |
| `scheme:<value>` | [`scheme:value`](https://f.github.io/awesome-deeplinks/open.html?url=scheme%3Avalue) | Opens a concrete app route that does not use `//`. |

Use placeholders for private values, such as `<workspace-id>`, `<repo-owner>`, `<channel-id>`, and `<absolute-path>`.

Example links use the repo's static opener because GitHub strips direct custom-scheme links from rendered Markdown. The visible text remains the actual deeplink.

## Extractor

The bundled extractor reads local macOS app bundles and reports:

- URL schemes declared in `CFBundleURLTypes`.
- Optional example URLs found in small bundle text files with `--scan-bundle`.
- Non-web custom schemes found in bundle text files with `--scan-bundle --scan-unregistered`.

Useful commands:

```sh
# Inspect specific apps by name or path
python3 scripts/extract_deeplinks.py Cursor "GitHub" Slack

# Inspect every app in the default app folders
python3 scripts/extract_deeplinks.py --all

# Search bundle text files for examples using registered schemes
python3 scripts/extract_deeplinks.py Cursor --scan-bundle

# Search bundle text files for any non-web custom scheme URLs
python3 scripts/extract_deeplinks.py Cursor --scan-bundle --scan-unregistered

# Emit structured JSON
python3 scripts/extract_deeplinks.py Cursor --format json
```

The extractor intentionally skips `http://` and `https://` schemes. The goal is to catalog app deeplinks and custom URL handlers, not ordinary web URLs.

## Agent Skill

The repo includes a local Codex skill at [skills/deeplink-discovery/SKILL.md](skills/deeplink-discovery/SKILL.md). Use it when an agent should go beyond `Info.plist` and inspect bundle internals, source code, route parsers, and web documentation.

The intended workflow is:

1. Run `scripts/extract_deeplinks.py` for deterministic `Info.plist` scheme discovery.
2. Use the skill to inspect likely source files, minified bundles, route handlers, and source strings.
3. Search official docs and public source examples for parameters, aliases, and platform notes.
4. Verify route examples before promoting them into the README tables.
5. Keep `http://` and `https://` rows out of the catalog unless they are only parameter values inside a custom-scheme deeplink.

## App Categories

| Category | Apps |
| --- | --- |
| AI & Assistants | [ChatGPT](#chatgpt), [Claude](#claude), [Codex](#codex) |
| Apple Media & Store | [App Store](#app-store), [Books](#books), [Games](#games), [Music](#music), [News](#news), [Photos](#photos), [Podcasts](#podcasts), [TV](#tv) |
| Apple Utilities & System | [Dictionary](#dictionary), [FindMy](#findmy), [Font Book](#font-book), [System Settings](#system-settings), [Tips](#tips), [Weather](#weather) |
| Browsers & Web | [Google Chrome](#google-chrome), [Safari](#safari) |
| Communication & Meetings | [FaceTime](#facetime), [Phone](#phone), [Slack](#slack), [zoom.us](#zoom-us), [ZoomLauncher](#zoomlauncher) |
| Communication & Messaging | [Beeper](#beeper), [Mail](#mail), [Messages](#messages) |
| Design & Documents | [Image Playground](#image-playground), [Keynote](#keynote), [Numbers](#numbers), [Pages](#pages), [Textream](#textream) |
| Developer Tools | [Claude Code](#claude-code), [Cursor](#cursor), [GitHub Copilot](#github-copilot), [Ollama](#ollama), [OrbStack](#orbstack), [Visual Studio Code - Insiders](#visual-studio-code-insiders), [Windsurf - Next](#windsurf-next), [Xcode](#xcode) |
| Finance | [Stocks](#stocks) |
| Media & Entertainment | [Spotify](#spotify) |
| Navigation & Travel | [Maps](#maps) |
| Passwords & Identity | [1Password](#1password), [Passwords](#passwords) |
| Productivity & Automation | [Calendar](#calendar), [Contacts](#contacts), [Freeform](#freeform), [Journal](#journal), [Notes](#notes), [Raycast](#raycast), [Reminders](#reminders), [Shortcuts](#shortcuts) |
| Utilities & Marketplace | [Setapp](#setapp) |

## Platform Index

| Platform | Apps |
| --- | --- |
| Android (Zoom app) | [zoom.us](#zoom-us) |
| Android (documented) | [Slack](#slack) |
| Desktop clients (documented URI support) | [Spotify](#spotify) |
| Linux (Zoom app) | [zoom.us](#zoom-us) |
| Linux (documented) | [Claude Code](#claude-code) |
| Windows (Zoom app) | [zoom.us](#zoom-us) |
| Windows (documented) | [Claude](#claude), [Claude Code](#claude-code), [Slack](#slack) |
| iOS (Zoom app) | [zoom.us](#zoom-us) |
| iOS (documented Phone scheme) | [Phone](#phone) |
| iOS (documented SMS scheme) | [Messages](#messages) |
| iOS (documented) | [Slack](#slack) |
| iOS/iPadOS (documented Chrome scheme) | [Google Chrome](#google-chrome) |
| iOS/iPadOS (documented) | [FaceTime](#facetime), [Shortcuts](#shortcuts) |
| macOS (installed) | [1Password](#1password), [App Store](#app-store), [Beeper](#beeper), [Books](#books), [Calendar](#calendar), [ChatGPT](#chatgpt), [Claude](#claude), [Claude Code](#claude-code), [Codex](#codex), [Contacts](#contacts), [Cursor](#cursor), [Dictionary](#dictionary), [FaceTime](#facetime), [FindMy](#findmy), [Font Book](#font-book), [Freeform](#freeform), [Games](#games), [GitHub Copilot](#github-copilot), [Google Chrome](#google-chrome), [Image Playground](#image-playground), [Journal](#journal), [Keynote](#keynote), [Mail](#mail), [Maps](#maps), [Messages](#messages), [Music](#music), [News](#news), [Notes](#notes), [Numbers](#numbers), [Ollama](#ollama), [OrbStack](#orbstack), [Pages](#pages), [Passwords](#passwords), [Phone](#phone), [Photos](#photos), [Podcasts](#podcasts), [Raycast](#raycast), [Reminders](#reminders), [Safari](#safari), [Setapp](#setapp), [Shortcuts](#shortcuts), [Slack](#slack), [Spotify](#spotify), [Stocks](#stocks), [System Settings](#system-settings), [Textream](#textream), [Tips](#tips), [TV](#tv), [Visual Studio Code - Insiders](#visual-studio-code-insiders), [Weather](#weather), [Windsurf - Next](#windsurf-next), [Xcode](#xcode), [zoom.us](#zoom-us), [ZoomLauncher](#zoomlauncher) |

## Apps

The app list below is seeded from local `/Applications`, `~/Applications`, and `/System/Applications` discovery, then enhanced with installed source inspection and official web documentation where available. Apps without found deeplink handlers are intentionally omitted.

- [1Password](#1password)
- [App Store](#app-store)
- [Beeper](#beeper)
- [Books](#books)
- [Calendar](#calendar)
- [ChatGPT](#chatgpt)
- [Claude](#claude)
- [Claude Code](#claude-code)
- [Codex](#codex)
- [Contacts](#contacts)
- [Cursor](#cursor)
- [Dictionary](#dictionary)
- [FaceTime](#facetime)
- [FindMy](#findmy)
- [Font Book](#font-book)
- [Freeform](#freeform)
- [Games](#games)
- [GitHub Copilot](#github-copilot)
- [Google Chrome](#google-chrome)
- [Image Playground](#image-playground)
- [Journal](#journal)
- [Keynote](#keynote)
- [Mail](#mail)
- [Maps](#maps)
- [Messages](#messages)
- [Music](#music)
- [News](#news)
- [Notes](#notes)
- [Numbers](#numbers)
- [Ollama](#ollama)
- [OrbStack](#orbstack)
- [Pages](#pages)
- [Passwords](#passwords)
- [Phone](#phone)
- [Photos](#photos)
- [Podcasts](#podcasts)
- [Raycast](#raycast)
- [Reminders](#reminders)
- [Safari](#safari)
- [Setapp](#setapp)
- [Shortcuts](#shortcuts)
- [Slack](#slack)
- [Spotify](#spotify)
- [Stocks](#stocks)
- [System Settings](#system-settings)
- [Textream](#textream)
- [Tips](#tips)
- [TV](#tv)
- [Visual Studio Code - Insiders](#visual-studio-code-insiders)
- [Weather](#weather)
- [Windsurf - Next](#windsurf-next)
- [Xcode](#xcode)
- [zoom.us](#zoom-us)
- [ZoomLauncher](#zoomlauncher)

<a id="1password"></a>

### 1Password

- Category: Passwords & Identity
- Platforms: macOS (installed)
- Bundle ID: `com.1password.1password`
- Source app: `/Applications/1Password.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `onepassword8://<route>` | [`onepassword8://`](https://f.github.io/awesome-deeplinks/open.html?url=onepassword8%3A%2F%2F) | Opens 1Password 8. |
| `onepassword://<route>` | [`onepassword://`](https://f.github.io/awesome-deeplinks/open.html?url=onepassword%3A%2F%2F) | Opens 1Password. |

<a id="app-store"></a>

### App Store

- Category: Apple Media & Store
- Platforms: macOS (installed)
- Bundle ID: `com.apple.AppStore`
- Source app: `/System/Applications/App Store.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `itms-apps://<app-store-route>` | [`itms-apps://`](https://f.github.io/awesome-deeplinks/open.html?url=itms-apps%3A%2F%2F) | Opens App Store routes. |
| `itms-appss://<app-store-route>` | [`itms-appss://`](https://f.github.io/awesome-deeplinks/open.html?url=itms-appss%3A%2F%2F) | Opens secure App Store routes. |
| `macappstore://<route>` | [`macappstore://`](https://f.github.io/awesome-deeplinks/open.html?url=macappstore%3A%2F%2F) | Opens Mac App Store routes. |
| `macappstores://<route>` | [`macappstores://`](https://f.github.io/awesome-deeplinks/open.html?url=macappstores%3A%2F%2F) | Opens secure Mac App Store routes. |

<a id="beeper"></a>

### Beeper

- Category: Communication & Messaging
- Platforms: macOS (installed)
- Bundle ID: `com.automattic.beeper.desktop`
- Source app: `/Applications/Beeper Desktop.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `beeper://<route>` | [`beeper://`](https://f.github.io/awesome-deeplinks/open.html?url=beeper%3A%2F%2F) | Opens Beeper. |

<a id="books"></a>

### Books

- Category: Apple Media & Store
- Platforms: macOS (installed)
- Bundle ID: `com.apple.iBooksX`
- Source app: `/System/Applications/Books.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `ibooks://<route>` | [`ibooks://`](https://f.github.io/awesome-deeplinks/open.html?url=ibooks%3A%2F%2F) | Opens Apple Books routes. |
| `ibooks://um/<action>` | [`ibooks://um/signin`](https://f.github.io/awesome-deeplinks/open.html?url=ibooks%3A%2F%2Fum%2Fsignin) | Opens a Books user-management action found in the bundle. |
| `itms-books://<book-store-route>` | [`itms-books://`](https://f.github.io/awesome-deeplinks/open.html?url=itms-books%3A%2F%2F) | Opens Books Store routes. |
| `itms-bookss://<book-store-route>` | [`itms-bookss://`](https://f.github.io/awesome-deeplinks/open.html?url=itms-bookss%3A%2F%2F) | Opens secure Books Store routes. |

<a id="calendar"></a>

### Calendar

- Category: Productivity & Automation
- Platforms: macOS (installed)
- Bundle ID: `com.apple.iCal`
- Source app: `/System/Applications/Calendar.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `ical://<route>` | [`ical://`](https://f.github.io/awesome-deeplinks/open.html?url=ical%3A%2F%2F) | Opens Calendar routes. |
| `webcal://<calendar-url>` | [`webcal://example.com/calendar.ics`](https://f.github.io/awesome-deeplinks/open.html?url=webcal%3A%2F%2Fexample.com%2Fcalendar.ics) | Subscribes to an internet calendar. |

<a id="chatgpt"></a>

### ChatGPT

- Category: AI & Assistants
- Platforms: macOS (installed)
- Bundle ID: `com.openai.chat`
- Source app: `/Applications/ChatGPT.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `chatgpt://<route>` | [`chatgpt://`](https://f.github.io/awesome-deeplinks/open.html?url=chatgpt%3A%2F%2F) | Opens ChatGPT. |
| `com.openai.chat://<callback>` | [`com.openai.chat://`](https://f.github.io/awesome-deeplinks/open.html?url=com.openai.chat%3A%2F%2F) | Handles ChatGPT callbacks. |
| `openai://<route>` | [`openai://`](https://f.github.io/awesome-deeplinks/open.html?url=openai%3A%2F%2F) | Opens OpenAI app routes. |

<a id="claude"></a>

### Claude

- Category: AI & Assistants
- Platforms: macOS (installed), Windows (documented)
- Bundle ID: `com.anthropic.claudefordesktop`
- Source app: `/Applications/Claude.app`
- Evidence: local `Info.plist`; installed bundle strings; [Claude Desktop docs](https://support.claude.com/en/articles/14729294-open-claude-desktop-with-a-link)

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `claude://claude.ai/new[?q=<text>]` | [`claude://claude.ai/new?q=Draft%20a%20plan`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DDraft%2520a%2520plan) | Starts a new Claude chat with optional prefilled prompt. |
| `claude://claude.ai/chat/<conversation-id>` | [`claude://claude.ai/chat/00000000-0000-0000-0000-000000000000`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fchat%2F00000000-0000-0000-0000-000000000000) | Opens an existing Claude chat. |
| `claude://claude.ai/project/<project-id>` | [`claude://claude.ai/project/00000000-0000-0000-0000-000000000000`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fproject%2F00000000-0000-0000-0000-000000000000) | Opens a Claude project. |
| `claude://code/new[?q=<text>&folder=<absolute-path>&file=<absolute-path>]` | [`claude://code/new?q=Fix%20the%20tests&folder=%2FUsers%2Fme%2Fproject`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fcode%2Fnew%3Fq%3DFix%2520the%2520tests%26folder%3D%252FUsers%252Fme%252Fproject) | Starts Claude Code with prompt and workspace context. |
| `claude://code/continue?session=last` | [`claude://code/continue?session=last`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fcode%2Fcontinue%3Fsession%3Dlast) | Focuses the most recently used Claude Code session in Claude Desktop. Undocumented; verified on macOS. |
| `claude://code/continue?session=local_<session-id>` | [`claude://code/continue?session=local_00000000-0000-0000-0000-000000000000`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fcode%2Fcontinue%3Fsession%3Dlocal_00000000-0000-0000-0000-000000000000) | Focuses a specific Claude Code session. The id is the record filename in `~/Library/Application Support/Claude/claude-code-sessions/`. Undocumented; verified on macOS. |
| `claude://code/needs-input` | [`claude://code/needs-input`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fcode%2Fneeds-input) | Focuses the Claude Code session that has waited longest for a permission answer. Undocumented; verified on macOS. |
| `claude://cowork/new[?q=<text>&folder=<absolute-path>&file=<absolute-path>]` | [`claude://cowork/new?q=Review%20this&folder=%2FUsers%2Fme%2Fproject&file=%2FUsers%2Fme%2Fproject%2Fapp.ts`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fcowork%2Fnew%3Fq%3DReview%2520this%26folder%3D%252FUsers%252Fme%252Fproject%26file%3D%252FUsers%252Fme%252Fproject%252Fapp.ts) | Starts Claude Cowork with optional folder and file context. |
| `claude://cowork/shared-artifact?uuid=<uuid>` | [`claude://cowork/shared-artifact?uuid=00000000-0000-0000-0000-000000000000`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fcowork%2Fshared-artifact%3Fuuid%3D00000000-0000-0000-0000-000000000000) | Opens a shared Cowork artifact. |
| `claude://resume?session=<uuid>` | [`claude://resume?session=00000000-0000-0000-0000-000000000000`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fresume%3Fsession%3D00000000-0000-0000-0000-000000000000) | Imports a Claude Code CLI session by its transcript UUID from `~/.claude/projects/`. Verified on macOS; sessions started in the desktop app get a duplicate entry (anthropics/claude-code#80773). |
| `claude://login/google-auth?code=<code>&anon_id=<id>` | [`claude://login/google-auth?code=AUTH_CODE&anon_id=anon_123`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Flogin%2Fgoogle-auth%3Fcode%3DAUTH_CODE%26anon_id%3Danon_123) | Completes Google sign-in. |
| `claude://claude.ai/magic-link#<token>:<secret>` | [`claude://claude.ai/magic-link#token:secret`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fmagic-link%23token%3Asecret) | Completes magic-link sign-in. |
| `claude://claude.ai/sso-callback?<query>` | [`claude://claude.ai/sso-callback?code=AUTH_CODE&state=STATE`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fsso-callback%3Fcode%3DAUTH_CODE%26state%3DSTATE) | Completes SSO sign-in. |
| `claude://claude.ai/mcp-auth-callback/sdk?<query>` | [`claude://claude.ai/mcp-auth-callback/sdk?code=AUTH_CODE&state=STATE`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fmcp-auth-callback%2Fsdk%3Fcode%3DAUTH_CODE%26state%3DSTATE) | Completes MCP SDK authorization. |
| `claude://claude.ai/settings/<route>` | [`claude://claude.ai/settings/profile`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fsettings%2Fprofile) | Opens Claude settings routes. |
| `claude://claude.ai/admin-settings/<route>` | [`claude://claude.ai/admin-settings/members`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fadmin-settings%2Fmembers) | Opens Claude admin settings routes. |
| `claude://claude.ai/customize/<route>` | [`claude://claude.ai/customize/styles`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fcustomize%2Fstyles) | Opens Claude customization routes. |
| `claude://claude.ai/customize/plugins/new?marketplace=<id>&plugin=<id>` | [`claude://claude.ai/customize/plugins/new?marketplace=market&plugin=plugin`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fcustomize%2Fplugins%2Fnew%3Fmarketplace%3Dmarket%26plugin%3Dplugin) | Opens plugin customization. |
| `claude://claude.ai/create/<route>` | [`claude://claude.ai/create/artifact`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fcreate%2Fartifact) | Opens Claude create routes. |
| `claude://claude.ai/tasks/<route>` | [`claude://claude.ai/tasks/list`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Ftasks%2Flist) | Opens Claude task list routes. |
| `claude://claude.ai/task/<task-id>` | [`claude://claude.ai/task/00000000-0000-0000-0000-000000000000`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Ftask%2F00000000-0000-0000-0000-000000000000) | Opens a Claude task. |
| `claude://claude.ai/space/<space-id>` | [`claude://claude.ai/space/00000000-0000-0000-0000-000000000000`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fspace%2F00000000-0000-0000-0000-000000000000) | Opens a Claude space. |
| `claude://claude.ai/local_sessions/<session-id>` | [`claude://claude.ai/local_sessions/00000000-0000-0000-0000-000000000000`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Flocal_sessions%2F00000000-0000-0000-0000-000000000000) | Opens a local Claude session route. |
| `claude://claude.ai/claude-code-desktop/<route>` | [`claude://claude.ai/claude-code-desktop/session`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fclaude-code-desktop%2Fsession) | Opens Claude Code Desktop routes. |

<a id="claude-code"></a>

### Claude Code

- Category: Developer Tools
- Platforms: macOS (installed), Linux (documented), Windows (documented)
- Bundle ID: `com.anthropic.claude-code-url-handler`
- Source app: `~/Applications/Claude Code URL Handler.app`
- Evidence: local `Info.plist`; [Claude Code deep link docs](https://code.claude.com/docs/en/deep-links)

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `claude-cli://open` | [`claude-cli://open`](https://f.github.io/awesome-deeplinks/open.html?url=claude-cli%3A%2F%2Fopen) | Opens a new Claude Code terminal session in the home directory. The handler is registered after the first prompt of an interactive `claude` session. |
| `claude-cli://open?cwd=<absolute-path>&q=<text>` | [`claude-cli://open?cwd=%2FUsers%2Fme%2Fproject&q=Fix%20the%20tests`](https://f.github.io/awesome-deeplinks/open.html?url=claude-cli%3A%2F%2Fopen%3Fcwd%3D%252FUsers%252Fme%252Fproject%26q%3DFix%2520the%2520tests) | Opens a new terminal session in a directory with a prefilled prompt. Documented. |
| `claude-cli://open?repo=<repo-owner>/<repo-name>&q=<text>` | [`claude-cli://open?repo=acme%2Fpayments&q=Review%20open%20PRs`](https://f.github.io/awesome-deeplinks/open.html?url=claude-cli%3A%2F%2Fopen%3Frepo%3Dacme%252Fpayments%26q%3DReview%2520open%2520PRs) | Opens a new terminal session in the local clone last used for that GitHub slug. `cwd` takes precedence when both are set. Documented. |

<a id="codex"></a>

### Codex

- Category: AI & Assistants
- Platforms: macOS (installed)
- Bundle ID: `com.openai.codex`
- Source app: `/Applications/Codex.app`
- Evidence: local `Info.plist`; installed app source inspection; [OpenAI Codex app docs](https://developers.openai.com/codex/app/commands)

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `codex://threads/new[?prompt=<text>&path=<absolute-path>&originUrl=<git-remote-url>]` | [`codex://threads/new?prompt=Fix%20CI&path=%2FUsers%2Fme%2Fproject`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fthreads%2Fnew%3Fprompt%3DFix%2520CI%26path%3D%252FUsers%252Fme%252Fproject) | Starts a new local thread with optional prefilled prompt, working directory, and origin repo. Documented; verified on macOS. |
| `codex://new?prompt=<text>&originUrl=<git-remote-url>&path=<absolute-path>` | [`codex://new?prompt=Review%20this&originUrl=git%40github.com%3Aopenai%2Fexample.git&path=%2FUsers%2Fme%2Fproject`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fnew%3Fprompt%3DReview%2520this%26originUrl%3Dgit%2540github.com%253Aopenai%252Fexample.git%26path%3D%252FUsers%252Fme%252Fproject) | Alias for creating a new local thread with context. Requires at least one query parameter. |
| `codex://threads/<thread-id>` | [`codex://threads/00000000-0000-0000-0000-000000000000`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fthreads%2F00000000-0000-0000-0000-000000000000) | Opens a local thread by session UUID. Copy one from a chat's context menu (Copy deeplink) or with Cmd+Opt+L. Documented; verified on macOS. |
| `codex://settings[/<section>]` | [`codex://settings/connections`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fsettings%2Fconnections) | Opens Codex settings or a settings subsection. |
| `codex://settings/browser-use` | [`codex://settings/browser-use`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fsettings%2Fbrowser-use) | Opens browser-use settings. |
| `codex://settings/computer-use/google-chrome` | [`codex://settings/computer-use/google-chrome`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fsettings%2Fcomputer-use%2Fgoogle-chrome) | Opens Chrome computer-use settings. |
| `codex://skills` | [`codex://skills`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fskills) | Opens Skills. |
| `codex://automations` | [`codex://automations`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fautomations) | Opens Automations with the create flow. |
| `codex://plugins/install/<plugin-name>?marketplace=<marketplace-name>` | [`codex://plugins/install/browser-use?marketplace=openai-bundled`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fplugins%2Finstall%2Fbrowser-use%3Fmarketplace%3Dopenai-bundled) | Starts plugin installation from a marketplace. |
| `codex://plugins/<plugin-id>` | [`codex://plugins/browser-use`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fplugins%2Fbrowser-use) | Opens a plugin detail page. |
| `codex://plugins/<plugin-name>?marketplacePath=<absolute-marketplace-path>[&mode=share]` | [`codex://plugins/browser-use?marketplacePath=%2FUsers%2Fme%2Fmarketplace.json&mode=share`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fplugins%2Fbrowser-use%3FmarketplacePath%3D%252FUsers%252Fme%252Fmarketplace.json%26mode%3Dshare) | Opens a local plugin detail or share flow. |
| `codex://plugins/<plugin-name>?hostId=<host-id>&source=manage` | [`codex://plugins/browser-use?hostId=local&source=manage`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fplugins%2Fbrowser-use%3FhostId%3Dlocal%26source%3Dmanage) | Opens plugin management. |
| `codex://connector/oauth_callback?<query>&returnTo=<optional>` | [`codex://connector/oauth_callback?code=AUTH_CODE&state=STATE&returnTo=settings`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fconnector%2Foauth_callback%3Fcode%3DAUTH_CODE%26state%3DSTATE%26returnTo%3Dsettings) | Completes connector OAuth. |
| `codex://codex-app/apply-config` | [`codex://codex-app/apply-config`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fcodex-app%2Fapply-config) | Applies Codex app config. |
| `codex://pets/install?name=<name>&imageUrl=<https-image-url>&description=<optional>` | [`codex://pets/install?name=Orbit&imageUrl=https%3A%2F%2Fexample.com%2Forbit.png&description=Desk%20pet`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fpets%2Finstall%3Fname%3DOrbit%26imageUrl%3Dhttps%253A%252F%252Fexample.com%252Forbit.png%26description%3DDesk%2520pet) | Starts the pet install flow. |

<a id="contacts"></a>

### Contacts

- Category: Productivity & Automation
- Platforms: macOS (installed)
- Bundle ID: `com.apple.AddressBook`
- Source app: `/System/Applications/Contacts.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `addressbook://<route>` | [`addressbook://`](https://f.github.io/awesome-deeplinks/open.html?url=addressbook%3A%2F%2F) | Opens Contacts routes. |
| `contacts-sensitive://<route>` | [`contacts-sensitive://`](https://f.github.io/awesome-deeplinks/open.html?url=contacts-sensitive%3A%2F%2F) | Opens Contacts routes that may require privacy confirmation. |

<a id="cursor"></a>

### Cursor

- Category: Developer Tools
- Platforms: macOS (installed)
- Bundle ID: `com.todesktop.230313mzl4w4u92`
- Source app: `/Applications/Cursor.app`
- Evidence: local `Info.plist`; installed route handler inspection; [Cursor docs](https://cursor.com/docs/reference/deeplinks)

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `cursor://file/<absolute-path>:<line>:<column>` | [`cursor://file/Users/example/project/app.ts:1:1`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Ffile%2FUsers%2Fexample%2Fproject%2Fapp.ts%3A1%3A1) | Opens a file at line and column. |
| `cursor://anysphere.cursor-deeplink/createchat` | [`cursor://anysphere.cursor-deeplink/createchat`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fcreatechat) | Creates or opens a chat. |
| `cursor://anysphere.cursor-deeplink/prompt?text=<prompt>&workspace=<workspace-name>&mode=<mode>` | [`cursor://anysphere.cursor-deeplink/prompt?text=Fix%20tests&workspace=awesome-deeplinks&mode=agent`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fprompt%3Ftext%3DFix%2520tests%26workspace%3Dawesome-deeplinks%26mode%3Dagent) | Prefills a prompt with optional workspace and mode. |
| `cursor://anysphere.cursor-deeplink/command?name=<command-name>&text=<command-content>` | [`cursor://anysphere.cursor-deeplink/command?name=test-command&text=Run%20the%20tests`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fcommand%3Fname%3Dtest-command%26text%3DRun%2520the%2520tests) | Creates a command. |
| `cursor://anysphere.cursor-deeplink/rule?name=<rule-name>&text=<rule-content>` | [`cursor://anysphere.cursor-deeplink/rule?name=repo-style&text=Use%20the%20repo%20style`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Frule%3Fname%3Drepo-style%26text%3DUse%2520the%2520repo%2520style) | Creates a rule. |
| `cursor://anysphere.cursor-deeplink/mcp/install?name=<server-name>&config=<base64-json>` | [`cursor://anysphere.cursor-deeplink/mcp/install?name=demo&config=eyJjb21tYW5kIjoibm9kZSJ9`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fmcp%2Finstall%3Fname%3Ddemo%26config%3DeyJjb21tYW5kIjoibm9kZSJ9) | Installs an MCP server from encoded config. |
| `cursor://anysphere.cursor-deeplink/background-agent?bcId=<background-agent-id>` | [`cursor://anysphere.cursor-deeplink/background-agent?bcId=agent_123`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fbackground-agent%3FbcId%3Dagent_123) | Opens a background agent. |
| `cursor://anysphere.cursor-deeplink/background-agent/setup` | [`cursor://anysphere.cursor-deeplink/background-agent/setup`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fbackground-agent%2Fsetup) | Starts background-agent setup. |
| `cursor://anysphere.cursor-deeplink/automations[/<route>]` | [`cursor://anysphere.cursor-deeplink/automations`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fautomations) | Opens Automations. |
| `cursor://anysphere.cursor-deeplink/settings[/background-composer\|/plugins]` | [`cursor://anysphere.cursor-deeplink/settings/plugins`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fsettings%2Fplugins) | Opens Cursor settings sections. |
| `cursor://anysphere.cursor-deeplink/pr-review?url=<pull-request-url>` | [`cursor://anysphere.cursor-deeplink/pr-review?url=https%3A%2F%2Fgithub.com%2Fowner%2Frepo%2Fpull%2F1`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fpr-review%3Furl%3Dhttps%253A%252F%252Fgithub.com%252Fowner%252Frepo%252Fpull%252F1) | Opens PR review for a pull request URL. |
| `cursor://anysphere.cursor-deeplink/plugin/add?id=<plugin-id>` | [`cursor://anysphere.cursor-deeplink/plugin/add?id=plugin_123`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fplugin%2Fadd%3Fid%3Dplugin_123) | Opens plugin install for an ID. |
| `cursor://anysphere.cursor-deeplink/github-connect-callback?<query>` | [`cursor://anysphere.cursor-deeplink/github-connect-callback?state=STATE&code=CODE`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fgithub-connect-callback%3Fstate%3DSTATE%26code%3DCODE) | Handles GitHub connection callback. |
| `cursor://anysphere.cursor-deeplink/glass` | [`cursor://anysphere.cursor-deeplink/glass`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fglass) | Opens or focuses the glass window. |

<a id="dictionary"></a>

### Dictionary

- Category: Apple Utilities & System
- Platforms: macOS (installed)
- Bundle ID: `com.apple.Dictionary`
- Source app: `/System/Applications/Dictionary.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `dict://<term>` | [`dict://hello`](https://f.github.io/awesome-deeplinks/open.html?url=dict%3A%2F%2Fhello) | Looks up a term in Dictionary. |
| `x-dictionary://<term>` | [`x-dictionary://hello`](https://f.github.io/awesome-deeplinks/open.html?url=x-dictionary%3A%2F%2Fhello) | Looks up a term in Dictionary. |

<a id="facetime"></a>

### FaceTime

- Category: Communication & Meetings
- Platforms: macOS (installed), iOS/iPadOS (documented)
- Bundle ID: `com.apple.FaceTime`
- Source app: `/System/Applications/FaceTime.app`
- Evidence: local `Info.plist`; [Apple FaceTime URL scheme docs](https://developer.apple.com/library/archive/featuredarticles/iPhoneURLScheme_Reference/FacetimeLinks/FacetimeLinks.html)

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `facetime:<phone-or-email>` | [`facetime:user@example.com`](https://f.github.io/awesome-deeplinks/open.html?url=facetime%3Auser%40example.com) | Starts a FaceTime video call. |
| `facetime://<phone-or-email>` | [`facetime://user@example.com`](https://f.github.io/awesome-deeplinks/open.html?url=facetime%3A%2F%2Fuser%40example.com) | Native-app form for a FaceTime video call. |
| `facetime-group://<route>` | [`facetime-group://`](https://f.github.io/awesome-deeplinks/open.html?url=facetime-group%3A%2F%2F) | Opens FaceTime group-call routes. |
| `facetime-open-link://<route>` | [`facetime-open-link://`](https://f.github.io/awesome-deeplinks/open.html?url=facetime-open-link%3A%2F%2F) | Opens FaceTime link routes. |
| `system-call-controls://<route>` | [`system-call-controls://`](https://f.github.io/awesome-deeplinks/open.html?url=system-call-controls%3A%2F%2F) | Opens system call-control routes. |

<a id="findmy"></a>

### FindMy

- Category: Apple Utilities & System
- Platforms: macOS (installed)
- Bundle ID: `com.apple.findmy`
- Source app: `/System/Applications/FindMy.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `findmy://<route>` | [`findmy://`](https://f.github.io/awesome-deeplinks/open.html?url=findmy%3A%2F%2F) | Opens Find My. |
| `findmyfriends://<route>` | [`findmyfriends://`](https://f.github.io/awesome-deeplinks/open.html?url=findmyfriends%3A%2F%2F) | Opens Find My Friends routes. |
| `fmf1://<route>` | [`fmf1://`](https://f.github.io/awesome-deeplinks/open.html?url=fmf1%3A%2F%2F) | Opens Find My Friends compatibility routes. |
| `fmip1://<route>` | [`fmip1://`](https://f.github.io/awesome-deeplinks/open.html?url=fmip1%3A%2F%2F) | Opens Find My iPhone compatibility routes. |
| `grenada://<route>` | [`grenada://`](https://f.github.io/awesome-deeplinks/open.html?url=grenada%3A%2F%2F) | Opens Find My internal routes. |

<a id="font-book"></a>

### Font Book

- Category: Apple Utilities & System
- Platforms: macOS (installed)
- Bundle ID: `com.apple.FontBook`
- Source app: `/System/Applications/Font Book.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `fontbook://<route>` | [`fontbook://`](https://f.github.io/awesome-deeplinks/open.html?url=fontbook%3A%2F%2F) | Opens Font Book. |

<a id="freeform"></a>

### Freeform

- Category: Productivity & Automation
- Platforms: macOS (installed)
- Bundle ID: `com.apple.freeform`
- Source app: `/System/Applications/Freeform.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `freeform://<route>` | [`freeform://`](https://f.github.io/awesome-deeplinks/open.html?url=freeform%3A%2F%2F) | Opens Freeform. |

<a id="games"></a>

### Games

- Category: Apple Media & Store
- Platforms: macOS (installed)
- Bundle ID: `com.apple.games`
- Source app: `/System/Applications/Games.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `game-overlay-ui://<route>` | [`game-overlay-ui://`](https://f.github.io/awesome-deeplinks/open.html?url=game-overlay-ui%3A%2F%2F) | Opens Game Center overlay UI. |
| `games://<route>` | [`games://`](https://f.github.io/awesome-deeplinks/open.html?url=games%3A%2F%2F) | Opens the Games app. |

<a id="github-copilot"></a>

### GitHub Copilot

- Category: Developer Tools
- Platforms: macOS (installed)
- Bundle ID: `com.github.githubapp`
- Source app: `/Applications/GitHub Copilot.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `gh://<route>` | [`gh://`](https://f.github.io/awesome-deeplinks/open.html?url=gh%3A%2F%2F) | Short alias for GitHub Copilot routes. |
| `ghapp://<route>` | [`ghapp://`](https://f.github.io/awesome-deeplinks/open.html?url=ghapp%3A%2F%2F) | Opens GitHub Copilot routes. |
| `github-app://<route>` | [`github-app://`](https://f.github.io/awesome-deeplinks/open.html?url=github-app%3A%2F%2F) | Opens GitHub Copilot routes. |

<a id="google-chrome"></a>

### Google Chrome

- Category: Browsers & Web
- Platforms: macOS (installed), iOS/iPadOS (documented Chrome scheme)
- Bundle ID: `com.google.Chrome`
- Source app: `/Applications/Google Chrome.app`
- Evidence: local `Info.plist`; [Chromium Chrome for iOS docs](https://chromium.googlesource.com/chromium/src/+/main/docs/ios/opening_links.md)

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `google-chrome://<host>/<path>` | [`google-chrome://example.com`](https://f.github.io/awesome-deeplinks/open.html?url=google-chrome%3A%2F%2Fexample.com) | Opens a URL in Chrome on macOS. |
| `googlechrome://<host>/<path>` | [`googlechrome://example.com`](https://f.github.io/awesome-deeplinks/open.html?url=googlechrome%3A%2F%2Fexample.com) | Opens an HTTP URL in Chrome for iOS. |
| `googlechromes://<host>/<path>` | [`googlechromes://example.com`](https://f.github.io/awesome-deeplinks/open.html?url=googlechromes%3A%2F%2Fexample.com) | Opens an HTTPS URL in Chrome for iOS. |

<a id="image-playground"></a>

### Image Playground

- Category: Design & Documents
- Platforms: macOS (installed)
- Bundle ID: `com.apple.GenerativePlaygroundApp`
- Source app: `/System/Applications/Image Playground.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `imageplayground.open://<route>` | [`imageplayground.open://`](https://f.github.io/awesome-deeplinks/open.html?url=imageplayground.open%3A%2F%2F) | Opens Image Playground. |

<a id="journal"></a>

### Journal

- Category: Productivity & Automation
- Platforms: macOS (installed)
- Bundle ID: `com.apple.journal`
- Source app: `/System/Applications/Journal.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `moments://<route>` | [`moments://`](https://f.github.io/awesome-deeplinks/open.html?url=moments%3A%2F%2F) | Opens Journal routes. |

<a id="keynote"></a>

### Keynote

- Category: Design & Documents
- Platforms: macOS (installed)
- Bundle ID: `com.apple.iWork.Keynote`
- Source app: `/Applications/Keynote.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `com.apple.iwork.keynote-share://<route>` | [`com.apple.iwork.keynote-share://`](https://f.github.io/awesome-deeplinks/open.html?url=com.apple.iwork.keynote-share%3A%2F%2F) | Handles Keynote share links. |

<a id="mail"></a>

### Mail

- Category: Communication & Messaging
- Platforms: macOS (installed)
- Bundle ID: `com.apple.mail`
- Source app: `/System/Applications/Mail.app`
- Evidence: local `Info.plist`; [Apple Mail URL scheme docs](https://developer.apple.com/library/archive/featuredarticles/iPhoneURLScheme_Reference/MailLinks/MailLinks.html)

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `mailto:<email>[?<headers>]` | [`mailto:foo@example.com?cc=bar@example.com&subject=Hello&body=Hi`](https://f.github.io/awesome-deeplinks/open.html?url=mailto%3Afoo%40example.com%3Fcc%3Dbar%40example.com%26subject%3DHello%26body%3DHi) | Opens an email compose window. |
| `message://<message-id>` | [`message://%3Cmessage-id%3E`](https://f.github.io/awesome-deeplinks/open.html?url=message%3A%2F%2F%253Cmessage-id%253E) | Opens a Mail message by Message-ID. |
| `mail-pref-pane://<route>` | [`mail-pref-pane://`](https://f.github.io/awesome-deeplinks/open.html?url=mail-pref-pane%3A%2F%2F) | Opens Mail settings panes. |

<a id="maps"></a>

### Maps

- Category: Navigation & Travel
- Platforms: macOS (installed)
- Bundle ID: `com.apple.Maps`
- Source app: `/System/Applications/Maps.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `maps://<query-or-route>` | [`maps://?q=Coffee`](https://f.github.io/awesome-deeplinks/open.html?url=maps%3A%2F%2F%3Fq%3DCoffee) | Opens Maps search routes. |
| `map://<query-or-route>` | [`map://?q=Coffee`](https://f.github.io/awesome-deeplinks/open.html?url=map%3A%2F%2F%3Fq%3DCoffee) | Opens Maps search routes. |
| `mapitem://<map-item>` | [`mapitem://`](https://f.github.io/awesome-deeplinks/open.html?url=mapitem%3A%2F%2F) | Opens a Maps item route. |
| `x-maps-ac-auth://<route>` | [`x-maps-ac-auth://`](https://f.github.io/awesome-deeplinks/open.html?url=x-maps-ac-auth%3A%2F%2F) | Handles Maps account-auth routes. |
| `x-maps-mapitemhandles://<route>` | [`x-maps-mapitemhandles://`](https://f.github.io/awesome-deeplinks/open.html?url=x-maps-mapitemhandles%3A%2F%2F) | Opens Maps item-handle routes. |
| `x-maps-bulletin://<route>` | [`x-maps-bulletin://`](https://f.github.io/awesome-deeplinks/open.html?url=x-maps-bulletin%3A%2F%2F) | Opens Maps bulletin routes. |
| `x-maps-punchinhint://<route>` | [`x-maps-punchinhint://`](https://f.github.io/awesome-deeplinks/open.html?url=x-maps-punchinhint%3A%2F%2F) | Opens Maps punch-in hint routes. |

<a id="messages"></a>

### Messages

- Category: Communication & Messaging
- Platforms: macOS (installed), iOS (documented SMS scheme)
- Bundle ID: `com.apple.MobileSMS`
- Source app: `/System/Applications/Messages.app`
- Evidence: local `Info.plist`; [Apple SMS URL scheme docs](https://developer.apple.com/library/archive/featuredarticles/iPhoneURLScheme_Reference/SMSLinks/SMSLinks.html)

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `sms:<phone-number>` | [`sms:1-408-555-1212`](https://f.github.io/awesome-deeplinks/open.html?url=sms%3A1-408-555-1212) | Starts a new SMS message. |
| `sms-private://<route>` | [`sms-private://`](https://f.github.io/awesome-deeplinks/open.html?url=sms-private%3A%2F%2F) | Opens private Messages routes. |
| `imessage://<handle>` | [`imessage://user@example.com`](https://f.github.io/awesome-deeplinks/open.html?url=imessage%3A%2F%2Fuser%40example.com) | Starts an iMessage conversation. |
| `Messages://<route>` | [`Messages://`](https://f.github.io/awesome-deeplinks/open.html?url=Messages%3A%2F%2F) | Opens Messages routes. |
| `iChat://<handle>` | [`iChat://user@example.com`](https://f.github.io/awesome-deeplinks/open.html?url=iChat%3A%2F%2Fuser%40example.com) | Opens legacy iChat/Messages routes. |
| `im://<handle>` | [`im://user@example.com`](https://f.github.io/awesome-deeplinks/open.html?url=im%3A%2F%2Fuser%40example.com) | Opens instant-message routes. |
| `itms-messages://<message-store-route>` | [`itms-messages://`](https://f.github.io/awesome-deeplinks/open.html?url=itms-messages%3A%2F%2F) | Opens Messages Store routes. |
| `itms-messagess://<message-store-route>` | [`itms-messagess://`](https://f.github.io/awesome-deeplinks/open.html?url=itms-messagess%3A%2F%2F) | Opens secure Messages Store routes. |

<a id="music"></a>

### Music

- Category: Apple Media & Store
- Platforms: macOS (installed)
- Bundle ID: `com.apple.Music`
- Source app: `/System/Applications/Music.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `daap://<server-or-library>` | [`daap://`](https://f.github.io/awesome-deeplinks/open.html?url=daap%3A%2F%2F) | Opens shared media library routes. |
| `itals://<stream-route>` | [`itals://`](https://f.github.io/awesome-deeplinks/open.html?url=itals%3A%2F%2F) | Opens Apple media live-stream routes. |
| `italss://<stream-route>` | [`italss://`](https://f.github.io/awesome-deeplinks/open.html?url=italss%3A%2F%2F) | Opens secure Apple media live-stream routes. |
| `itls://<stream-route>` | [`itls://`](https://f.github.io/awesome-deeplinks/open.html?url=itls%3A%2F%2F) | Opens live-stream routes. |
| `itlss://<stream-route>` | [`itlss://`](https://f.github.io/awesome-deeplinks/open.html?url=itlss%3A%2F%2F) | Opens secure live-stream routes. |
| `itms://<route>` | [`itms://`](https://f.github.io/awesome-deeplinks/open.html?url=itms%3A%2F%2F) | Opens Apple media store routes. |
| `itmss://<route>` | [`itmss://`](https://f.github.io/awesome-deeplinks/open.html?url=itmss%3A%2F%2F) | Opens secure Apple media store routes. |
| `itsradio://<route>` | [`itsradio://`](https://f.github.io/awesome-deeplinks/open.html?url=itsradio%3A%2F%2F) | Opens Apple radio routes. |
| `itunes://<route>` | [`itunes://`](https://f.github.io/awesome-deeplinks/open.html?url=itunes%3A%2F%2F) | Opens Music/iTunes routes. |
| `itunesradio://<route>` | [`itunesradio://`](https://f.github.io/awesome-deeplinks/open.html?url=itunesradio%3A%2F%2F) | Opens Apple Music radio routes. |
| `music://<route>` | [`music://`](https://f.github.io/awesome-deeplinks/open.html?url=music%3A%2F%2F) | Opens Apple Music routes. |
| `musics://<route>` | [`musics://`](https://f.github.io/awesome-deeplinks/open.html?url=musics%3A%2F%2F) | Opens secure Apple Music routes. |

<a id="news"></a>

### News

- Category: Apple Media & Store
- Platforms: macOS (installed)
- Bundle ID: `com.apple.news`
- Source app: `/System/Applications/News.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `applenews://<route>` | [`applenews://`](https://f.github.io/awesome-deeplinks/open.html?url=applenews%3A%2F%2F) | Opens Apple News routes. |
| `applenewss://<route>` | [`applenewss://`](https://f.github.io/awesome-deeplinks/open.html?url=applenewss%3A%2F%2F) | Opens Apple News secure routes. |

<a id="notes"></a>

### Notes

- Category: Productivity & Automation
- Platforms: macOS (installed)
- Bundle ID: `com.apple.Notes`
- Source app: `/System/Applications/Notes.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `applenotes://<route>` | [`applenotes://`](https://f.github.io/awesome-deeplinks/open.html?url=applenotes%3A%2F%2F) | Opens Apple Notes routes. |
| `notes://<route>` | [`notes://`](https://f.github.io/awesome-deeplinks/open.html?url=notes%3A%2F%2F) | Opens Notes routes. |

<a id="numbers"></a>

### Numbers

- Category: Design & Documents
- Platforms: macOS (installed)
- Bundle ID: `com.apple.iWork.Numbers`
- Source app: `/Applications/Numbers.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `com.apple.iwork.numbers-share://<route>` | [`com.apple.iwork.numbers-share://`](https://f.github.io/awesome-deeplinks/open.html?url=com.apple.iwork.numbers-share%3A%2F%2F) | Handles Numbers share links. |

<a id="ollama"></a>

### Ollama

- Category: Developer Tools
- Platforms: macOS (installed)
- Bundle ID: `com.electron.ollama`
- Source app: `/Applications/Ollama.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `ollama://<route>` | [`ollama://`](https://f.github.io/awesome-deeplinks/open.html?url=ollama%3A%2F%2F) | Opens Ollama. |

<a id="orbstack"></a>

### OrbStack

- Category: Developer Tools
- Platforms: macOS (installed)
- Bundle ID: `dev.kdrag0n.MacVirt`
- Source app: `/Applications/OrbStack.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `orbstack://<route>` | [`orbstack://`](https://f.github.io/awesome-deeplinks/open.html?url=orbstack%3A%2F%2F) | Opens OrbStack. |

<a id="pages"></a>

### Pages

- Category: Design & Documents
- Platforms: macOS (installed)
- Bundle ID: `com.apple.iWork.Pages`
- Source app: `/Applications/Pages.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `com.apple.iwork.pages-share://<route>` | [`com.apple.iwork.pages-share://`](https://f.github.io/awesome-deeplinks/open.html?url=com.apple.iwork.pages-share%3A%2F%2F) | Handles Pages share links. |

<a id="passwords"></a>

### Passwords

- Category: Passwords & Identity
- Platforms: macOS (installed)
- Bundle ID: `com.apple.Passwords`
- Source app: `/System/Applications/Passwords.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `apple-otpauth-migration://<migration-data>` | [`apple-otpauth-migration://offline?data=BASE64`](https://f.github.io/awesome-deeplinks/open.html?url=apple-otpauth-migration%3A%2F%2Foffline%3Fdata%3DBASE64) | Imports migrated one-time passwords into Apple Passwords. |
| `apple-otpauth://<otp-uri>` | [`apple-otpauth://totp/Example:user?secret=BASE32SECRET&issuer=Example`](https://f.github.io/awesome-deeplinks/open.html?url=apple-otpauth%3A%2F%2Ftotp%2FExample%3Auser%3Fsecret%3DBASE32SECRET%26issuer%3DExample) | Imports a one-time password into Apple Passwords. |
| `otpauth-migration://<migration-data>` | [`otpauth-migration://offline?data=BASE64`](https://f.github.io/awesome-deeplinks/open.html?url=otpauth-migration%3A%2F%2Foffline%3Fdata%3DBASE64) | Imports migrated one-time passwords. |
| `otpauth://<type>/<label>?secret=<secret>` | [`otpauth://totp/Example:user?secret=BASE32SECRET&issuer=Example`](https://f.github.io/awesome-deeplinks/open.html?url=otpauth%3A%2F%2Ftotp%2FExample%3Auser%3Fsecret%3DBASE32SECRET%26issuer%3DExample) | Imports a one-time password. |

<a id="phone"></a>

### Phone

- Category: Communication & Meetings
- Platforms: macOS (installed), iOS (documented Phone scheme)
- Bundle ID: `com.apple.mobilephone`
- Source app: `/System/Applications/Phone.app`
- Evidence: local `Info.plist`; [Apple Phone URL scheme docs](https://developer.apple.com/library/archive/featuredarticles/iPhoneURLScheme_Reference/PhoneLinks/PhoneLinks.html); [Apple FaceTime URL scheme docs](https://developer.apple.com/library/archive/featuredarticles/iPhoneURLScheme_Reference/FacetimeLinks/FacetimeLinks.html)

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `tel:<phone-number>` | [`tel:1-408-555-5555`](https://f.github.io/awesome-deeplinks/open.html?url=tel%3A1-408-555-5555) | Starts a phone call. |
| `facetime-audio:<phone-or-email>` | [`facetime-audio:user@example.com`](https://f.github.io/awesome-deeplinks/open.html?url=facetime-audio%3Auser%40example.com) | Starts a FaceTime Audio call. |
| `facetime-audio://<phone-or-email>` | [`facetime-audio://user@example.com`](https://f.github.io/awesome-deeplinks/open.html?url=facetime-audio%3A%2F%2Fuser%40example.com) | Native-app form for a FaceTime Audio call. |
| `telephony://<route>` | [`telephony://`](https://f.github.io/awesome-deeplinks/open.html?url=telephony%3A%2F%2F) | Opens telephony routes. |
| `tel-phoneapp://<phone-number>` | [`tel-phoneapp://14085551212`](https://f.github.io/awesome-deeplinks/open.html?url=tel-phoneapp%3A%2F%2F14085551212) | Starts a Phone app call route. |
| `phoneapp://<route>` | [`phoneapp://`](https://f.github.io/awesome-deeplinks/open.html?url=phoneapp%3A%2F%2F) | Opens Phone app routes. |
| `vmshow://<route>` | [`vmshow://`](https://f.github.io/awesome-deeplinks/open.html?url=vmshow%3A%2F%2F) | Opens voicemail routes. |

<a id="photos"></a>

### Photos

- Category: Apple Media & Store
- Platforms: macOS (installed)
- Bundle ID: `com.apple.Photos`
- Source app: `/System/Applications/Photos.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `cloudphoto://<route>` | [`cloudphoto://`](https://f.github.io/awesome-deeplinks/open.html?url=cloudphoto%3A%2F%2F) | Opens iCloud Photos routes. |
| `photos-navigation://<route>` | [`photos-navigation://`](https://f.github.io/awesome-deeplinks/open.html?url=photos-navigation%3A%2F%2F) | Opens Photos navigation routes. |
| `photos://<route>` | [`photos://`](https://f.github.io/awesome-deeplinks/open.html?url=photos%3A%2F%2F) | Opens Photos. |

<a id="podcasts"></a>

### Podcasts

- Category: Apple Media & Store
- Platforms: macOS (installed)
- Bundle ID: `com.apple.podcasts`
- Source app: `/System/Applications/Podcasts.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `itms-podcasts://<podcast-store-route>` | [`itms-podcasts://`](https://f.github.io/awesome-deeplinks/open.html?url=itms-podcasts%3A%2F%2F) | Opens Podcasts Store routes. |
| `pcast://<feed-url>` | [`pcast://example.com/feed.xml`](https://f.github.io/awesome-deeplinks/open.html?url=pcast%3A%2F%2Fexample.com%2Ffeed.xml) | Subscribes to a podcast feed. |
| `podcast://<feed-url>` | [`podcast://example.com/feed.xml`](https://f.github.io/awesome-deeplinks/open.html?url=podcast%3A%2F%2Fexample.com%2Ffeed.xml) | Subscribes to a podcast feed. |
| `podcasts://<route>` | [`podcasts://`](https://f.github.io/awesome-deeplinks/open.html?url=podcasts%3A%2F%2F) | Opens Podcasts routes. |

<a id="raycast"></a>

### Raycast

- Category: Productivity & Automation
- Platforms: macOS (installed)
- Bundle ID: `com.raycast.macos`
- Source app: `/Applications/Raycast.app`
- Evidence: local `Info.plist`; [Raycast API docs](https://developers.raycast.com/information/lifecycle/deeplinks)

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `raycast://extensions/<author-or-owner>/<extension-name>/<command-name>` | [`raycast://extensions/raycast/calendar/my-schedule`](https://f.github.io/awesome-deeplinks/open.html?url=raycast%3A%2F%2Fextensions%2Fraycast%2Fcalendar%2Fmy-schedule) | Launches an installed Raycast command. |
| `raycast://extensions/<author>/<extension>/<command>?launchType=<type>` | [`raycast://extensions/raycast/calendar/my-schedule?launchType=userInitiated`](https://f.github.io/awesome-deeplinks/open.html?url=raycast%3A%2F%2Fextensions%2Fraycast%2Fcalendar%2Fmy-schedule%3FlaunchType%3DuserInitiated) | Launches a command with an explicit launch type. |
| `raycast://extensions/<author>/<extension>/<command>?arguments=<url-encoded-json>` | [`raycast://extensions/raycast/clipboard-history/search-clipboard-history?arguments=%7B%22query%22%3A%22invoice%22%7D`](https://f.github.io/awesome-deeplinks/open.html?url=raycast%3A%2F%2Fextensions%2Fraycast%2Fclipboard-history%2Fsearch-clipboard-history%3Farguments%3D%257B%2522query%2522%253A%2522invoice%2522%257D) | Passes command arguments. |
| `raycast://extensions/<author>/<extension>/<command>?context=<url-encoded-json>` | [`raycast://extensions/raycast/calendar/my-schedule?context=%7B%22source%22%3A%22deeplink%22%7D`](https://f.github.io/awesome-deeplinks/open.html?url=raycast%3A%2F%2Fextensions%2Fraycast%2Fcalendar%2Fmy-schedule%3Fcontext%3D%257B%2522source%2522%253A%2522deeplink%2522%257D) | Passes command context. |
| `raycast://extensions/<author>/<extension>/<command>?fallbackText=<text>` | [`raycast://extensions/raycast/search/index?fallbackText=weather`](https://f.github.io/awesome-deeplinks/open.html?url=raycast%3A%2F%2Fextensions%2Fraycast%2Fsearch%2Findex%3FfallbackText%3Dweather) | Provides fallback text to the command. |
| `com.raycast://<route>` | [`com.raycast://`](https://f.github.io/awesome-deeplinks/open.html?url=com.raycast%3A%2F%2F) | Alternate Raycast app scheme. |

<a id="reminders"></a>

### Reminders

- Category: Productivity & Automation
- Platforms: macOS (installed)
- Bundle ID: `com.apple.reminders`
- Source app: `/System/Applications/Reminders.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `x-apple-reminderkit://<route>` | [`x-apple-reminderkit://`](https://f.github.io/awesome-deeplinks/open.html?url=x-apple-reminderkit%3A%2F%2F) | Opens Reminders routes. |

<a id="safari"></a>

### Safari

- Category: Browsers & Web
- Platforms: macOS (installed)
- Bundle ID: `com.apple.Safari`
- Source app: `/Applications/Safari.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `prefs://<route>` | [`prefs://`](https://f.github.io/awesome-deeplinks/open.html?url=prefs%3A%2F%2F) | Opens preference routes handled by Safari. |
| `x-safari-https://<route>` | [`x-safari-https://example.com`](https://f.github.io/awesome-deeplinks/open.html?url=x-safari-https%3A%2F%2Fexample.com) | Opens Safari HTTPS app-launch routes. |
| `x-webkit-app-launch://<route>` | [`x-webkit-app-launch://`](https://f.github.io/awesome-deeplinks/open.html?url=x-webkit-app-launch%3A%2F%2F) | Launches Safari web app routes. |

<a id="setapp"></a>

### Setapp

- Category: Utilities & Marketplace
- Platforms: macOS (installed)
- Bundle ID: `com.setapp.DesktopClient`
- Source app: `/Applications/Setapp.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `setappDiscovery://<route>` | [`setappDiscovery://`](https://f.github.io/awesome-deeplinks/open.html?url=setappDiscovery%3A%2F%2F) | Opens Setapp discovery routes. |

<a id="shortcuts"></a>

### Shortcuts

- Category: Productivity & Automation
- Platforms: macOS (installed), iOS/iPadOS (documented)
- Bundle ID: `com.apple.shortcuts`
- Source app: `/System/Applications/Shortcuts.app`
- Evidence: local `Info.plist`; [Apple Shortcuts open/create docs](https://support.apple.com/guide/shortcuts/open-create-and-run-a-shortcut-apda283236d7/ios); [Apple Shortcuts run docs](https://support.apple.com/guide/shortcuts/run-a-shortcut-from-a-url-apd624386f42/ios)

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `shortcuts://` | [`shortcuts://`](https://f.github.io/awesome-deeplinks/open.html?url=shortcuts%3A%2F%2F) | Opens Shortcuts. |
| `shortcuts://create-shortcut` | [`shortcuts://create-shortcut`](https://f.github.io/awesome-deeplinks/open.html?url=shortcuts%3A%2F%2Fcreate-shortcut) | Creates a new shortcut. |
| `shortcuts://open-shortcut?name=<name>` | [`shortcuts://open-shortcut?name=Example`](https://f.github.io/awesome-deeplinks/open.html?url=shortcuts%3A%2F%2Fopen-shortcut%3Fname%3DExample) | Opens a shortcut by name. |
| `shortcuts://run-shortcut?name=<name>&input=<text\|clipboard>&text=<text>` | [`shortcuts://run-shortcut?name=Example&input=text&text=Hello`](https://f.github.io/awesome-deeplinks/open.html?url=shortcuts%3A%2F%2Frun-shortcut%3Fname%3DExample%26input%3Dtext%26text%3DHello) | Runs a shortcut with optional input. |
| `workflow://<route>` | [`workflow://run-workflow?name=Example`](https://f.github.io/awesome-deeplinks/open.html?url=workflow%3A%2F%2Frun-workflow%3Fname%3DExample) | Opens legacy Workflow/Shortcuts routes. |
| `shortcuts-production://<route>` | [`shortcuts-production://`](https://f.github.io/awesome-deeplinks/open.html?url=shortcuts-production%3A%2F%2F) | Opens production Shortcuts routes. |

<a id="slack"></a>

### Slack

- Category: Communication & Meetings
- Platforms: macOS (installed), Windows (documented), iOS (documented), Android (documented)
- Bundle ID: `com.tinyspeck.slackmacgap`
- Source app: `/Applications/Slack.app`
- Evidence: local `Info.plist`; [Slack deep linking docs](https://docs.slack.dev/interactivity/deep-linking/)

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `slack://open` | [`slack://open`](https://f.github.io/awesome-deeplinks/open.html?url=slack%3A%2F%2Fopen) | Opens Slack in the default workspace. |
| `slack://open?team=<team-id>` | [`slack://open?team=T12345`](https://f.github.io/awesome-deeplinks/open.html?url=slack%3A%2F%2Fopen%3Fteam%3DT12345) | Opens Slack and switches to a workspace. |
| `slack://app?team=<team-id>&id=<app-id>` | [`slack://app?team=T12345&id=A123ABC456`](https://f.github.io/awesome-deeplinks/open.html?url=slack%3A%2F%2Fapp%3Fteam%3DT12345%26id%3DA123ABC456) | Opens an app home. |
| `slack://app?team=<team-id>&id=<app-id>&tab=<home\|about\|messages>` | [`slack://app?team=T12345&id=A123ABC456&tab=home`](https://f.github.io/awesome-deeplinks/open.html?url=slack%3A%2F%2Fapp%3Fteam%3DT12345%26id%3DA123ABC456%26tab%3Dhome) | Opens a specific app home tab. |
| `slack://channel?team=<team-id>&id=<channel-id>` | [`slack://channel?team=T12345&id=C123ABC456`](https://f.github.io/awesome-deeplinks/open.html?url=slack%3A%2F%2Fchannel%3Fteam%3DT12345%26id%3DC123ABC456) | Opens a channel. |
| `slack://user?team=<team-id>&id=<user-id>` | [`slack://user?team=T12345&id=U123ABC456`](https://f.github.io/awesome-deeplinks/open.html?url=slack%3A%2F%2Fuser%3Fteam%3DT12345%26id%3DU123ABC456) | Opens a direct message. |
| `slack://file?team=<team-id>&id=<file-id>` | [`slack://file?team=T12345&id=F123ABC456`](https://f.github.io/awesome-deeplinks/open.html?url=slack%3A%2F%2Ffile%3Fteam%3DT12345%26id%3DF123ABC456) | Opens a file. |
| `slack://share-file?team=<team-id>&id=<file-id>` | [`slack://share-file?team=T12345&id=F123ABC456`](https://f.github.io/awesome-deeplinks/open.html?url=slack%3A%2F%2Fshare-file%3Fteam%3DT12345%26id%3DF123ABC456) | Opens file sharing. |

<a id="spotify"></a>

### Spotify

- Category: Media & Entertainment
- Platforms: macOS (installed), Desktop clients (documented URI support)
- Bundle ID: `com.spotify.client`
- Source app: `/Applications/Spotify.app`
- Evidence: local `Info.plist`; [Spotify URI docs](https://developer.spotify.com/documentation/web-api/concepts/spotify-uris-ids)

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `spotify:<type>:<id>` | [`spotify:track:6rqhFgbbKwnb9MLmUQDhG6`](https://f.github.io/awesome-deeplinks/open.html?url=spotify%3Atrack%3A6rqhFgbbKwnb9MLmUQDhG6) | Opens Spotify content by URI. |
| `spotify:album:<album-id>` | [`spotify:album:4aawyAB9vmqN3uQ7FjRGTy`](https://f.github.io/awesome-deeplinks/open.html?url=spotify%3Aalbum%3A4aawyAB9vmqN3uQ7FjRGTy) | Opens an album. |
| `spotify:artist:<artist-id>` | [`spotify:artist:0TnOYISbd1XYRBk9myaseg`](https://f.github.io/awesome-deeplinks/open.html?url=spotify%3Aartist%3A0TnOYISbd1XYRBk9myaseg) | Opens an artist. |
| `spotify:playlist:<playlist-id>` | [`spotify:playlist:37i9dQZF1DXcBWIGoYBM5M`](https://f.github.io/awesome-deeplinks/open.html?url=spotify%3Aplaylist%3A37i9dQZF1DXcBWIGoYBM5M) | Opens a playlist. |

<a id="stocks"></a>

### Stocks

- Category: Finance
- Platforms: macOS (installed)
- Bundle ID: `com.apple.stocks`
- Source app: `/System/Applications/Stocks.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `stocks://<route>` | [`stocks://`](https://f.github.io/awesome-deeplinks/open.html?url=stocks%3A%2F%2F) | Opens Stocks. |

<a id="system-settings"></a>

### System Settings

- Category: Apple Utilities & System
- Platforms: macOS (installed)
- Bundle ID: `com.apple.systempreferences`
- Source app: `/System/Applications/System Settings.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `x-apple.systempreferences:<pane-id>[?<anchor>]` | [`x-apple.systempreferences:com.apple.Software-Update-Settings.extension`](https://f.github.io/awesome-deeplinks/open.html?url=x-apple.systempreferences%3Acom.apple.Software-Update-Settings.extension) | Opens a System Settings pane. |

<a id="textream"></a>

### Textream

- Category: Design & Documents
- Platforms: macOS (installed)
- Bundle ID: `dev.fka.textream`
- Source app: `/Applications/Textream.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `textream://<route>` | [`textream://`](https://f.github.io/awesome-deeplinks/open.html?url=textream%3A%2F%2F) | Opens Textream. |

<a id="tips"></a>

### Tips

- Category: Apple Utilities & System
- Platforms: macOS (installed)
- Bundle ID: `com.apple.helpviewer`
- Source app: `/System/Applications/Tips.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `help://<book-or-topic>` | [`help://`](https://f.github.io/awesome-deeplinks/open.html?url=help%3A%2F%2F) | Opens Apple Help Viewer routes. |
| `x-apple-tips://<route>` | [`x-apple-tips://`](https://f.github.io/awesome-deeplinks/open.html?url=x-apple-tips%3A%2F%2F) | Opens Tips routes. |

<a id="tv"></a>

### TV

- Category: Apple Media & Store
- Platforms: macOS (installed)
- Bundle ID: `com.apple.TV`
- Source app: `/System/Applications/TV.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `com.apple.tv://<route>` | [`com.apple.tv://`](https://f.github.io/awesome-deeplinks/open.html?url=com.apple.tv%3A%2F%2F) | Opens Apple TV routes. |
| `com.apple.watchlist://<route>` | [`com.apple.watchlist://`](https://f.github.io/awesome-deeplinks/open.html?url=com.apple.watchlist%3A%2F%2F) | Opens Apple TV watchlist routes. |
| `daap://<server-or-library>` | [`daap://`](https://f.github.io/awesome-deeplinks/open.html?url=daap%3A%2F%2F) | Opens shared media library routes. |
| `itls://<stream-route>` | [`itls://`](https://f.github.io/awesome-deeplinks/open.html?url=itls%3A%2F%2F) | Opens live-stream routes. |
| `itlss://<stream-route>` | [`itlss://`](https://f.github.io/awesome-deeplinks/open.html?url=itlss%3A%2F%2F) | Opens secure live-stream routes. |
| `itvls://<stream-route>` | [`itvls://`](https://f.github.io/awesome-deeplinks/open.html?url=itvls%3A%2F%2F) | Opens Apple TV live-stream routes. |
| `itvlss://<stream-route>` | [`itvlss://`](https://f.github.io/awesome-deeplinks/open.html?url=itvlss%3A%2F%2F) | Opens secure Apple TV live-stream routes. |
| `videos://<route>` | [`videos://`](https://f.github.io/awesome-deeplinks/open.html?url=videos%3A%2F%2F) | Opens TV/Videos routes. |

<a id="visual-studio-code-insiders"></a>

### Visual Studio Code - Insiders

- Category: Developer Tools
- Platforms: macOS (installed)
- Bundle ID: `com.microsoft.VSCodeInsiders`
- Source app: `/Applications/Visual Studio Code - Insiders.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `vscode-insiders://file/<absolute-path>:<line>:<column>` | [`vscode-insiders://file/Users/example/project/app.ts:1:1`](https://f.github.io/awesome-deeplinks/open.html?url=vscode-insiders%3A%2F%2Ffile%2FUsers%2Fexample%2Fproject%2Fapp.ts%3A1%3A1) | Opens a file at line and column in VS Code Insiders. |

<a id="weather"></a>

### Weather

- Category: Apple Utilities & System
- Platforms: macOS (installed)
- Bundle ID: `com.apple.weather`
- Source app: `/System/Applications/Weather.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `weather://<route>` | [`weather://`](https://f.github.io/awesome-deeplinks/open.html?url=weather%3A%2F%2F) | Opens Weather. |

<a id="windsurf-next"></a>

### Windsurf - Next

- Category: Developer Tools
- Platforms: macOS (installed)
- Bundle ID: `com.exafunction.windsurfNext`
- Source app: `/Applications/Windsurf - Next.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `windsurf-next://<route>` | [`windsurf-next://`](https://f.github.io/awesome-deeplinks/open.html?url=windsurf-next%3A%2F%2F) | Opens Windsurf Next app routes. |

<a id="xcode"></a>

### Xcode

- Category: Developer Tools
- Platforms: macOS (installed)
- Bundle ID: `com.apple.dt.Xcode`
- Source app: `/Applications/Xcode.app`
- Evidence: local `Info.plist`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `apple-reference-documentation://<path>` | [`apple-reference-documentation://documentation/swift/string`](https://f.github.io/awesome-deeplinks/open.html?url=apple-reference-documentation%3A%2F%2Fdocumentation%2Fswift%2Fstring) | Opens Apple reference documentation in Xcode. |
| `doc://<path>` | [`doc://`](https://f.github.io/awesome-deeplinks/open.html?url=doc%3A%2F%2F) | Opens documentation links in Xcode. |
| `interface-builder://<route>` | [`interface-builder://`](https://f.github.io/awesome-deeplinks/open.html?url=interface-builder%3A%2F%2F) | Opens Interface Builder routes. |
| `x-xcode-documentation://<path>` | [`x-xcode-documentation://documentation/swift/string`](https://f.github.io/awesome-deeplinks/open.html?url=x-xcode-documentation%3A%2F%2Fdocumentation%2Fswift%2Fstring) | Opens Xcode documentation. |
| `xcdevice://<route>` | [`xcdevice://`](https://f.github.io/awesome-deeplinks/open.html?url=xcdevice%3A%2F%2F) | Opens Xcode device management routes. |
| `xcdoc://<path>` | [`xcdoc://documentation/swift/string`](https://f.github.io/awesome-deeplinks/open.html?url=xcdoc%3A%2F%2Fdocumentation%2Fswift%2Fstring) | Opens Xcode documentation routes. |
| `xcode://<route>` | [`xcode://`](https://f.github.io/awesome-deeplinks/open.html?url=xcode%3A%2F%2F) | Opens Xcode routes. |

<a id="zoom-us"></a>

### zoom.us

- Category: Communication & Meetings
- Platforms: macOS (installed), Windows (Zoom app), Linux (Zoom app), iOS (Zoom app), Android (Zoom app)
- Bundle ID: `us.zoom.xos`
- Source app: `/Applications/zoom.us.app`
- Evidence: local `Info.plist`; [Zoom joining support](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0060732); [Zoom developer forum example](https://devforum.zoom.us/t/ability-to-launch-zoom-meeting-from-command-line/28528)

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `zoommtg://zoom.us/join?action=join&confno=<meeting-id>&pwd=<hashed-passcode>` | [`zoommtg://zoom.us/join?action=join&confno=123456789&pwd=HASHED_PASS`](https://f.github.io/awesome-deeplinks/open.html?url=zoommtg%3A%2F%2Fzoom.us%2Fjoin%3Faction%3Djoin%26confno%3D123456789%26pwd%3DHASHED_PASS) | Joins a Zoom meeting. |
| `zoommtg://zoom.us/start?confno=<meeting-id>&pwd=<hashed-passcode>&uname=<name>&stype=<type>` | [`zoommtg://zoom.us/start?confno=123456789&pwd=HASHED_PASS&uname=Example&stype=99`](https://f.github.io/awesome-deeplinks/open.html?url=zoommtg%3A%2F%2Fzoom.us%2Fstart%3Fconfno%3D123456789%26pwd%3DHASHED_PASS%26uname%3DExample%26stype%3D99) | Starts a Zoom meeting with optional attendee metadata. |
| `zoomus://zoom.us/join?confno=<meeting-id>&pwd=<passcode>` | [`zoomus://zoom.us/join?confno=123456789&pwd=HASHED_PASS`](https://f.github.io/awesome-deeplinks/open.html?url=zoomus%3A%2F%2Fzoom.us%2Fjoin%3Fconfno%3D123456789%26pwd%3DHASHED_PASS) | Opens Zoom meeting join flow. |
| `callto://<phone-number>` | [`callto://14085551212`](https://f.github.io/awesome-deeplinks/open.html?url=callto%3A%2F%2F14085551212) | Starts a call in Zoom. |
| `sip://<address>` | [`sip://user@example.com`](https://f.github.io/awesome-deeplinks/open.html?url=sip%3A%2F%2Fuser%40example.com) | Starts a SIP call in Zoom. |

<a id="zoomlauncher"></a>

### ZoomLauncher

- Category: Communication & Meetings
- Platforms: macOS (installed)
- Bundle ID: `us.zoom.Launcher`
- Source app: `/Applications/ZoomLauncher.app`
- Evidence: local `Info.plist`; [Zoom developer forum example](https://devforum.zoom.us/t/ability-to-launch-zoom-meeting-from-command-line/28528)

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `zoommtg://zoom.us/join?action=join&confno=<meeting-id>&pwd=<hashed-passcode>` | [`zoommtg://zoom.us/join?action=join&confno=123456789&pwd=HASHED_PASS`](https://f.github.io/awesome-deeplinks/open.html?url=zoommtg%3A%2F%2Fzoom.us%2Fjoin%3Faction%3Djoin%26confno%3D123456789%26pwd%3DHASHED_PASS) | Launches Zoom into a meeting. |
| `zoomphonecall://<route>` | [`zoomphonecall://call?number=14085551212`](https://f.github.io/awesome-deeplinks/open.html?url=zoomphonecall%3A%2F%2Fcall%3Fnumber%3D14085551212) | Starts a Zoom Phone call. |

## Sources

Enhanced rows were checked against local bundles and these public references where applicable:

- [Claude Desktop links](https://support.claude.com/en/articles/14729294-open-claude-desktop-with-a-link)
- [Codex app deep links](https://developers.openai.com/codex/app/commands)
- [Cursor deeplinks](https://cursor.com/docs/reference/deeplinks)
- [Slack deep linking](https://docs.slack.dev/interactivity/deep-linking/)
- [Raycast deeplinks](https://developers.raycast.com/information/lifecycle/deeplinks)
- [Apple Shortcuts open/create URL schemes](https://support.apple.com/guide/shortcuts/open-create-and-run-a-shortcut-apda283236d7/ios)
- [Apple Shortcuts run URL schemes](https://support.apple.com/guide/shortcuts/run-a-shortcut-from-a-url-apd624386f42/ios)
- [Apple FaceTime URL schemes](https://developer.apple.com/library/archive/featuredarticles/iPhoneURLScheme_Reference/FacetimeLinks/FacetimeLinks.html)
- [Apple SMS URL schemes](https://developer.apple.com/library/archive/featuredarticles/iPhoneURLScheme_Reference/SMSLinks/SMSLinks.html)
- [Apple Phone URL schemes](https://developer.apple.com/library/archive/featuredarticles/iPhoneURLScheme_Reference/PhoneLinks/PhoneLinks.html)
- [Apple Mail URL schemes](https://developer.apple.com/library/archive/featuredarticles/iPhoneURLScheme_Reference/MailLinks/MailLinks.html)
- [Spotify URIs and IDs](https://developer.spotify.com/documentation/web-api/concepts/spotify-uris-ids)
- [Chromium Chrome for iOS URL schemes](https://chromium.googlesource.com/chromium/src/+/main/docs/ios/opening_links.md)
- [Zoom joining support](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0060732)
- [Zoom developer forum URL-scheme example](https://devforum.zoom.us/t/ability-to-launch-zoom-meeting-from-command-line/28528)

## Contributing

Deeplink contributions are very welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md), then use the detailed [deeplink contribution guide](contributions.md) when adding or verifying app rows.

Good contributions include the app version, operating system, evidence source, and whether a route was manually tested.

## Community

- Use GitHub issues to request apps, report incorrect routes, or share newly discovered schemes.
- Use pull requests for verified table changes, extractor improvements, and documentation updates.
- Please follow the [Code of Conduct](CODE_OF_CONDUCT.md).
- Security or privacy-sensitive concerns should follow [SECURITY.md](SECURITY.md).

## License

This repository is released under [CC0 1.0 Universal](LICENSE). Contributions are dedicated to the public domain under the same terms.
