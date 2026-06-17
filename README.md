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
  <code>cursor://file/&lt;path&gt;:1:1</code>
  &nbsp;|&nbsp;
  <code>slack://open</code>
  &nbsp;|&nbsp;
  <code>raycast://extensions</code>
  &nbsp;|&nbsp;
  <code>zoommtg://zoom.us/join?confno=&lt;id&gt;</code>
</p>

<p>
  Find the app. Extract the scheme. Verify the route. Share the table.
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
- [Apps](#apps)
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

Every app lives under its own third-level heading and uses this exact table shape:

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `scheme://<route>` | `scheme://example` | What the link appears to do and where the evidence came from. |

Use placeholders for private values, such as `<workspace-id>`, `<repo-owner>`, `<channel-id>`, and `<absolute-path>`.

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

# Search bundle text files for example URLs using registered schemes
python3 scripts/extract_deeplinks.py Cursor --scan-bundle

# Search bundle text files for any non-web custom scheme URLs
python3 scripts/extract_deeplinks.py Cursor --scan-bundle --scan-unregistered

# Emit structured JSON
python3 scripts/extract_deeplinks.py Cursor --format json
```

The extractor intentionally skips `http://` and `https://` schemes. The goal is to catalog app deeplinks and custom URL handlers, not ordinary web URLs.

## Agent Skill

The repo includes a local Codex skill at [skills/deeplink-discovery/SKILL.md](skills/deeplink-discovery/SKILL.md). Use it when an agent should go beyond `Info.plist` and inspect bundle internals or source code for route handlers, examples, and app-specific deeplink behavior.

The intended workflow is:

1. Run `scripts/extract_deeplinks.py` for deterministic `Info.plist` scheme discovery.
2. Use the skill to inspect likely source files, minified bundles, route handlers, and source strings.
3. Verify route examples before promoting them into the README tables.
4. Keep `http://` and `https://` rows out of the catalog unless they are only mentioned as external documentation, not deeplinks.

## Apps

The app list below is seeded from local `/Applications` discovery and only includes apps with found custom deeplinks. Each app section includes a deeplink table.

- [1Password](#1password)
- [Beeper](#beeper)
- [ChatGPT](#chatgpt)
- [Claude](#claude)
- [Codex](#codex)
- [Cursor](#cursor)
- [GitHub Copilot](#github-copilot)
- [Google Chrome](#google-chrome)
- [Keynote](#keynote)
- [Numbers](#numbers)
- [Ollama](#ollama)
- [OrbStack](#orbstack)
- [Pages](#pages)
- [Raycast](#raycast)
- [Safari](#safari)
- [Setapp](#setapp)
- [Slack](#slack)
- [Spotify](#spotify)
- [Textream](#textream)
- [Visual Studio Code - Insiders](#visual-studio-code---insiders)
- [Windsurf - Next](#windsurf---next)
- [Xcode](#xcode)
- [zoom.us](#zoomus)
- [ZoomLauncher](#zoomlauncher)

### 1Password

- Bundle ID: `com.1password.1password`
- Source app: `/Applications/1Password.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `onepassword8://<route>` | `onepassword8://` | Opens 1Password 8 app routes. |
| `onepassword://<route>` | `onepassword://` | Opens 1Password app routes. |

### Beeper

- Bundle ID: `com.automattic.beeper.desktop`
- Source app: `/Applications/Beeper Desktop.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `beeper://<route>` | `beeper://` | Opens Beeper app routes. |

### ChatGPT

- Bundle ID: `com.openai.chat`
- Source app: `/Applications/ChatGPT.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `chatgpt://<route>` | `chatgpt://` | Opens ChatGPT app routes. |
| `com.openai.chat://<route>` | `com.openai.chat://` | Handles ChatGPT auth callback routes. |
| `openai://<route>` | `openai://` | Opens OpenAI app routes. |

### Claude

- Bundle ID: `com.anthropic.claudefordesktop`
- Source app: `/Applications/Claude.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `claude://` | `claude://` | Opens Claude. |
| `claude://cowork/new?q=<text>&folder=<path>&file=<path>` | `claude://cowork/new?q=Review%20this&folder=/Users/me/project&file=/Users/me/project/app.ts` | Starts Cowork with prompt, folder, and file context. |
| `claude://cowork/shared-artifact?uuid=<uuid>` | `claude://cowork/shared-artifact?uuid=00000000-0000-0000-0000-000000000000` | Opens a shared Cowork artifact. |
| `claude://code/new?q=<text>` | `claude://code/new?q=Fix%20the%20tests` | Starts Claude Code with a prompt. |
| `claude://code/new?prompt=<text>&folder=<path>` | `claude://code/new?prompt=Refactor%20auth&folder=/Users/me/project` | Starts Claude Code in a folder. |
| `claude://resume?session=<uuid>` | `claude://resume?session=00000000-0000-0000-0000-000000000000` | Candidate session resume route. |
| `claude://login/google-auth?code=<code>&anon_id=<id>` | `claude://login/google-auth?code=AUTH_CODE&anon_id=anon_123` | Completes Google login. |
| `claude://claude.ai/magic-link#<token>:<secret>` | `claude://claude.ai/magic-link#token:secret` | Completes magic-link login. |
| `claude://claude.ai/sso-callback?...` | `claude://claude.ai/sso-callback?code=AUTH_CODE&state=STATE` | Completes SSO login. |
| `claude://claude.ai/mcp-auth-callback/sdk?...` | `claude://claude.ai/mcp-auth-callback/sdk?code=AUTH_CODE&state=STATE` | Completes MCP SDK auth. |
| `claude://claude.ai/new?q=<text>` | `claude://claude.ai/new?q=Draft%20a%20plan` | Starts a new Claude chat. |
| `claude://claude.ai/chat/<conversation-uuid>` | `claude://claude.ai/chat/00000000-0000-0000-0000-000000000000` | Opens a Claude chat. |
| `claude://claude.ai/project/<project-uuid>` | `claude://claude.ai/project/00000000-0000-0000-0000-000000000000` | Opens a Claude project. |
| `claude://claude.ai/settings/...` | `claude://claude.ai/settings/profile` | Opens Claude settings. |
| `claude://claude.ai/admin-settings/...` | `claude://claude.ai/admin-settings/members` | Opens admin settings. |
| `claude://claude.ai/customize/...` | `claude://claude.ai/customize/styles` | Opens customization routes. |
| `claude://claude.ai/customize/plugins/new?marketplace=<id>&plugin=<id>` | `claude://claude.ai/customize/plugins/new?marketplace=market&plugin=plugin` | Opens plugin customization. |
| `claude://claude.ai/create/...` | `claude://claude.ai/create/artifact` | Opens create routes. |
| `claude://claude.ai/tasks/...` | `claude://claude.ai/tasks/list` | Opens task lists. |
| `claude://claude.ai/task/...` | `claude://claude.ai/task/00000000-0000-0000-0000-000000000000` | Opens a task. |
| `claude://claude.ai/space/...` | `claude://claude.ai/space/00000000-0000-0000-0000-000000000000` | Opens a space. |
| `claude://claude.ai/local_sessions/...` | `claude://claude.ai/local_sessions/00000000-0000-0000-0000-000000000000` | Opens local sessions. |
| `claude://claude.ai/claude-code-desktop/...` | `claude://claude.ai/claude-code-desktop/session` | Opens Claude Code Desktop routes. |

### Codex

- Bundle ID: `com.openai.codex`
- Source app: `/Applications/Codex.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `codex://threads/new?prompt=<text>&originUrl=<url>&path=<directory>` | `codex://threads/new?prompt=Fix%20CI&originUrl=git@github.com:openai/example.git&path=/Users/me/project` | Starts a new Codex thread. |
| `codex://new?prompt=<text>&originUrl=<url>&path=<directory>` | `codex://new?prompt=Review%20this&originUrl=git@github.com:openai/example.git&path=/Users/me/project` | Starts a new Codex thread. |
| `codex://threads/<conversation-uuid>` | `codex://threads/00000000-0000-0000-0000-000000000000` | Opens a Codex thread. |
| `codex://settings` | `codex://settings` | Opens settings. |
| `codex://settings/browser-use` | `codex://settings/browser-use` | Opens browser-use settings. |
| `codex://settings/computer-use/google-chrome` | `codex://settings/computer-use/google-chrome` | Opens Chrome computer-use settings. |
| `codex://settings/connections` | `codex://settings/connections` | Opens connections settings. |
| `codex://skills` | `codex://skills` | Opens skills. |
| `codex://automations` | `codex://automations` | Opens automation creation. |
| `codex://codex-app/apply-config` | `codex://codex-app/apply-config` | Applies Codex app config. |
| `codex://connector/oauth_callback?...&returnTo=<optional>` | `codex://connector/oauth_callback?code=AUTH_CODE&state=STATE&returnTo=settings` | Completes connector OAuth. |
| `codex://plugins/install/<pluginName>?marketplace=<marketplaceName>` | `codex://plugins/install/browser-use?marketplace=openai-bundled` | Installs a marketplace plugin. |
| `codex://plugins/<pluginName>?marketplacePath=<path>[&mode=share]` | `codex://plugins/browser-use?marketplacePath=/Users/me/marketplace.json&mode=share` | Opens plugin details or share flow. |
| `codex://plugins/<pluginName>?hostId=<hostId>&source=manage` | `codex://plugins/browser-use?hostId=local&source=manage` | Opens plugin management. |
| `codex://pets/install?name=<name>&imageUrl=<image-url>&description=<optional>` | `codex://pets/install?name=Orbit&imageUrl=https%3A%2F%2Fexample.com%2Forbit.png&description=Desk%20pet` | Installs a Codex pet. |

### Cursor

- Bundle ID: `com.todesktop.230313mzl4w4u92`
- Source app: `/Applications/Cursor.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `cursor://<route>` | `cursor://anysphere.cursor-deeplink/` | Base Cursor deeplink handler. |
| `cursor://<route>` | `cursor://anysphere.cursor-deeplink/command/create?name=test&content=` | Creates a command with name and content. |
| `cursor://anysphere.cursor-deeplink/<route>` | `cursor://anysphere.cursor-deeplink/createchat` | Creates or opens a chat. |
| `cursor://anysphere.cursor-deeplink/<route>` | `cursor://anysphere.cursor-deeplink/mcp/install?name=<server-name>&config=<base64-json>` | Installs an MCP server from encoded config. |
| `cursor://anysphere.cursor-deeplink/<route>` | `cursor://anysphere.cursor-deeplink/background-agent?bcId=<background-agent-id>` | Opens a background agent by ID. |
| `cursor://anysphere.cursor-deeplink/<route>` | `cursor://anysphere.cursor-deeplink/background-agent/setup` | Starts background agent setup. |
| `cursor://anysphere.cursor-deeplink/<route>` | `cursor://anysphere.cursor-deeplink/automations` | Opens Automations. |
| `cursor://anysphere.cursor-deeplink/<route>` | `cursor://anysphere.cursor-deeplink/automations/<route>` | Opens an Automations subroute. |
| `cursor://anysphere.cursor-deeplink/<route>` | `cursor://anysphere.cursor-deeplink/settings` | Opens settings. |
| `cursor://anysphere.cursor-deeplink/<route>` | `cursor://anysphere.cursor-deeplink/settings/background-composer` | Opens background composer settings. |
| `cursor://anysphere.cursor-deeplink/<route>` | `cursor://anysphere.cursor-deeplink/settings/plugins` | Opens plugin settings. |
| `cursor://anysphere.cursor-deeplink/<route>` | `cursor://anysphere.cursor-deeplink/prompt?text=<prompt>&workspace=<workspace-name>&mode=<mode>` | Prefills a prompt, workspace, and mode. |
| `cursor://anysphere.cursor-deeplink/<route>` | `cursor://anysphere.cursor-deeplink/command?name=<command-name>&text=<command-content>` | Creates a command. |
| `cursor://anysphere.cursor-deeplink/<route>` | `cursor://anysphere.cursor-deeplink/rule?name=<rule-name>&text=<rule-content>` | Creates a rule. |
| `cursor://anysphere.cursor-deeplink/<route>` | `cursor://anysphere.cursor-deeplink/pr-review?url=<pull-request-url>` | Opens PR review for a URL. |
| `cursor://anysphere.cursor-deeplink/<route>` | `cursor://anysphere.cursor-deeplink/plugin/add?id=<plugin-id>` | Opens plugin install for an ID. |
| `cursor://anysphere.cursor-deeplink/<route>` | `cursor://anysphere.cursor-deeplink/github-connect-callback?state=<state>&code=<code>` | Handles GitHub connection callback. |
| `cursor://anysphere.cursor-deeplink/<route>` | `cursor://anysphere.cursor-deeplink/glass` | Opens or focuses the glass window. |
| `cursor://file/<absolute-path>:<line>:<column>` | `cursor://file/Users/example/project/app.ts:1:1` | Opens a file at line and column. |

### GitHub Copilot

- Bundle ID: `com.github.githubapp`
- Source app: `/Applications/GitHub Copilot.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `gh://<route>` | `gh://` | Short alias for GitHub Copilot app routes. |
| `ghapp://<route>` | `ghapp://` | Opens GitHub app routes. |
| `github-app://<route>` | `github-app://` | Opens GitHub app routes. |

### Google Chrome

- Bundle ID: `com.google.Chrome`
- Source app: `/Applications/Google Chrome.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `google-chrome://<route>` | `google-chrome://` | Opens links in Google Chrome. |

### Keynote

- Bundle ID: `com.apple.iWork.Keynote`
- Source app: `/Applications/Keynote.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `com.apple.iwork.keynote-share://<route>` | `com.apple.iwork.keynote-share://` | Handles Keynote share links. |

### Numbers

- Bundle ID: `com.apple.iWork.Numbers`
- Source app: `/Applications/Numbers.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `com.apple.iwork.numbers-share://<route>` | `com.apple.iwork.numbers-share://` | Handles Numbers share links. |

### Ollama

- Bundle ID: `com.electron.ollama`
- Source app: `/Applications/Ollama.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `ollama://<route>` | `ollama://` | Opens Ollama app routes. |

### OrbStack

- Bundle ID: `dev.kdrag0n.MacVirt`
- Source app: `/Applications/OrbStack.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `orbstack://<route>` | `orbstack://` | Opens OrbStack app routes. |

### Pages

- Bundle ID: `com.apple.iWork.Pages`
- Source app: `/Applications/Pages.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `com.apple.iwork.pages-share://<route>` | `com.apple.iwork.pages-share://` | Handles Pages share links. |

### Raycast

- Bundle ID: `com.raycast.macos`
- Source app: `/Applications/Raycast.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `com.raycast://<route>` | `com.raycast://` | Alternate Raycast app scheme. |
| `raycast://<route>` | `raycast://extensions` | Opens Raycast routes such as extensions. |

### Safari

- Bundle ID: `com.apple.Safari`
- Source app: `/Applications/Safari.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `prefs://<route>` | `prefs://` | Opens Safari preference routes. |
| `x-safari-https://<route>` | `x-safari-https://` | Opens Safari HTTPS start-page routes. |
| `x-webkit-app-launch://<route>` | `x-webkit-app-launch://` | Launches Safari web app routes. |

### Setapp

- Bundle ID: `com.setapp.DesktopClient`
- Source app: `/Applications/Setapp.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `setappDiscovery://<route>` | `setappDiscovery://` | Opens Setapp discovery routes. |

### Slack

- Bundle ID: `com.tinyspeck.slackmacgap`
- Source app: `/Applications/Slack.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `slack://<route>` | `slack://open` | Opens Slack app routes. |

### Spotify

- Bundle ID: `com.spotify.client`
- Source app: `/Applications/Spotify.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `spotify://<route>` | `spotify://open.spotify.com` | Opens Spotify content routes. |

### Textream

- Bundle ID: `dev.fka.textream`
- Source app: `/Applications/Textream.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `textream://<route>` | `textream://` | Opens Textream app routes. |

### Visual Studio Code - Insiders

- Bundle ID: `com.microsoft.VSCodeInsiders`
- Source app: `/Applications/Visual Studio Code - Insiders.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `vscode-insiders://file/<absolute-path>:<line>:<column>` | `vscode-insiders://file/Users/example/project/app.ts:1:1` | Opens a file at line and column in VS Code Insiders. |

### Windsurf - Next

- Bundle ID: `com.exafunction.windsurfNext`
- Source app: `/Applications/Windsurf - Next.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `windsurf-next://<route>` | `windsurf-next://` | Opens Windsurf Next app routes. |

### Xcode

- Bundle ID: `com.apple.dt.Xcode`
- Source app: `/Applications/Xcode.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `apple-reference-documentation://<route>` | `apple-reference-documentation://` | Opens Apple reference documentation. |
| `doc://<route>` | `doc://` | Opens documentation links in Xcode. |
| `interface-builder://<route>` | `interface-builder://` | Opens Interface Builder routes. |
| `x-xcode-documentation://<route>` | `x-xcode-documentation://` | Opens Xcode documentation. |
| `xcdevice://<route>` | `xcdevice://` | Opens Xcode device-management routes. |
| `xcdoc://<route>` | `xcdoc://` | Opens XCDoc documentation routes. |
| `xcode://<route>` | `xcode://` | Opens Xcode app routes. |

### zoom.us

- Bundle ID: `us.zoom.xos`
- Source app: `/Applications/zoom.us.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `callto://<route>` | `callto://` | Starts a Zoom call from a phone-style link. |
| `sip://<route>` | `sip://` | Starts a SIP call in Zoom. |
| `zoommtg://<route>?<parameters>` | `zoommtg://zoom.us/join?confno=123456789` | Joins a Zoom meeting by meeting number. |
| `zoomus://<route>?<parameters>` | `zoomus://zoom.us/join?confno=123456789` | Opens Zoom meeting routes. |

### ZoomLauncher

- Bundle ID: `us.zoom.Launcher`
- Source app: `/Applications/ZoomLauncher.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `zoommtg://<route>?<parameters>` | `zoommtg://zoom.us/join?confno=123456789` | Launches a Zoom meeting through ZoomLauncher. |
| `zoomphonecall://<route>` | `zoomphonecall://` | Starts a Zoom Phone call. |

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
