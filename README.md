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
| `scheme://<route>` | [`scheme://example`](https://f.github.io/awesome-deeplinks/open.html?url=scheme%3A%2F%2Fexample) | What the link appears to do and where the evidence came from. |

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
| `onepassword8://<route>` | [`onepassword8://`](https://f.github.io/awesome-deeplinks/open.html?url=onepassword8%3A%2F%2F) | Opens 1Password 8 app routes. |
| `onepassword://<route>` | [`onepassword://`](https://f.github.io/awesome-deeplinks/open.html?url=onepassword%3A%2F%2F) | Opens 1Password app routes. |

### Beeper

- Bundle ID: `com.automattic.beeper.desktop`
- Source app: `/Applications/Beeper Desktop.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `beeper://<route>` | [`beeper://`](https://f.github.io/awesome-deeplinks/open.html?url=beeper%3A%2F%2F) | Opens Beeper app routes. |

### ChatGPT

- Bundle ID: `com.openai.chat`
- Source app: `/Applications/ChatGPT.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `chatgpt://<route>` | [`chatgpt://`](https://f.github.io/awesome-deeplinks/open.html?url=chatgpt%3A%2F%2F) | Opens ChatGPT app routes. |
| `com.openai.chat://<route>` | [`com.openai.chat://`](https://f.github.io/awesome-deeplinks/open.html?url=com.openai.chat%3A%2F%2F) | Handles ChatGPT auth callback routes. |
| `openai://<route>` | [`openai://`](https://f.github.io/awesome-deeplinks/open.html?url=openai%3A%2F%2F) | Opens OpenAI app routes. |

### Claude

- Bundle ID: `com.anthropic.claudefordesktop`
- Source app: `/Applications/Claude.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `claude://` | [`claude://`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2F) | Opens Claude. |
| `claude://cowork/new?q=<text>&folder=<path>&file=<path>` | [`claude://cowork/new?q=Review%20this&folder=/Users/me/project&file=/Users/me/project/app.ts`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fcowork%2Fnew%3Fq%3DReview%2520this%26folder%3D%2FUsers%2Fme%2Fproject%26file%3D%2FUsers%2Fme%2Fproject%2Fapp.ts) | Starts Cowork with prompt, folder, and file context. |
| `claude://cowork/shared-artifact?uuid=<uuid>` | [`claude://cowork/shared-artifact?uuid=00000000-0000-0000-0000-000000000000`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fcowork%2Fshared-artifact%3Fuuid%3D00000000-0000-0000-0000-000000000000) | Opens a shared Cowork artifact. |
| `claude://code/new?q=<text>` | [`claude://code/new?q=Fix%20the%20tests`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fcode%2Fnew%3Fq%3DFix%2520the%2520tests) | Starts Claude Code with a prompt. |
| `claude://code/new?prompt=<text>&folder=<path>` | [`claude://code/new?prompt=Refactor%20auth&folder=/Users/me/project`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fcode%2Fnew%3Fprompt%3DRefactor%2520auth%26folder%3D%2FUsers%2Fme%2Fproject) | Starts Claude Code in a folder. |
| `claude://resume?session=<uuid>` | [`claude://resume?session=00000000-0000-0000-0000-000000000000`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fresume%3Fsession%3D00000000-0000-0000-0000-000000000000) | Candidate session resume route. |
| `claude://login/google-auth?code=<code>&anon_id=<id>` | [`claude://login/google-auth?code=AUTH_CODE&anon_id=anon_123`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Flogin%2Fgoogle-auth%3Fcode%3DAUTH_CODE%26anon_id%3Danon_123) | Completes Google login. |
| `claude://claude.ai/magic-link#<token>:<secret>` | [`claude://claude.ai/magic-link#token:secret`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fmagic-link%23token%3Asecret) | Completes magic-link login. |
| `claude://claude.ai/sso-callback?...` | [`claude://claude.ai/sso-callback?code=AUTH_CODE&state=STATE`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fsso-callback%3Fcode%3DAUTH_CODE%26state%3DSTATE) | Completes SSO login. |
| `claude://claude.ai/mcp-auth-callback/sdk?...` | [`claude://claude.ai/mcp-auth-callback/sdk?code=AUTH_CODE&state=STATE`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fmcp-auth-callback%2Fsdk%3Fcode%3DAUTH_CODE%26state%3DSTATE) | Completes MCP SDK auth. |
| `claude://claude.ai/new?q=<text>` | [`claude://claude.ai/new?q=Draft%20a%20plan`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fnew%3Fq%3DDraft%2520a%2520plan) | Starts a new Claude chat. |
| `claude://claude.ai/chat/<conversation-uuid>` | [`claude://claude.ai/chat/00000000-0000-0000-0000-000000000000`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fchat%2F00000000-0000-0000-0000-000000000000) | Opens a Claude chat. |
| `claude://claude.ai/project/<project-uuid>` | [`claude://claude.ai/project/00000000-0000-0000-0000-000000000000`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fproject%2F00000000-0000-0000-0000-000000000000) | Opens a Claude project. |
| `claude://claude.ai/settings/...` | [`claude://claude.ai/settings/profile`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fsettings%2Fprofile) | Opens Claude settings. |
| `claude://claude.ai/admin-settings/...` | [`claude://claude.ai/admin-settings/members`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fadmin-settings%2Fmembers) | Opens admin settings. |
| `claude://claude.ai/customize/...` | [`claude://claude.ai/customize/styles`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fcustomize%2Fstyles) | Opens customization routes. |
| `claude://claude.ai/customize/plugins/new?marketplace=<id>&plugin=<id>` | [`claude://claude.ai/customize/plugins/new?marketplace=market&plugin=plugin`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fcustomize%2Fplugins%2Fnew%3Fmarketplace%3Dmarket%26plugin%3Dplugin) | Opens plugin customization. |
| `claude://claude.ai/create/...` | [`claude://claude.ai/create/artifact`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fcreate%2Fartifact) | Opens create routes. |
| `claude://claude.ai/tasks/...` | [`claude://claude.ai/tasks/list`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Ftasks%2Flist) | Opens task lists. |
| `claude://claude.ai/task/...` | [`claude://claude.ai/task/00000000-0000-0000-0000-000000000000`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Ftask%2F00000000-0000-0000-0000-000000000000) | Opens a task. |
| `claude://claude.ai/space/...` | [`claude://claude.ai/space/00000000-0000-0000-0000-000000000000`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fspace%2F00000000-0000-0000-0000-000000000000) | Opens a space. |
| `claude://claude.ai/local_sessions/...` | [`claude://claude.ai/local_sessions/00000000-0000-0000-0000-000000000000`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Flocal_sessions%2F00000000-0000-0000-0000-000000000000) | Opens local sessions. |
| `claude://claude.ai/claude-code-desktop/...` | [`claude://claude.ai/claude-code-desktop/session`](https://f.github.io/awesome-deeplinks/open.html?url=claude%3A%2F%2Fclaude.ai%2Fclaude-code-desktop%2Fsession) | Opens Claude Code Desktop routes. |

### Codex

- Bundle ID: `com.openai.codex`
- Source app: `/Applications/Codex.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `codex://threads/new?prompt=<text>&originUrl=<url>&path=<directory>` | [`codex://threads/new?prompt=Fix%20CI&originUrl=git@github.com:openai/example.git&path=/Users/me/project`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fthreads%2Fnew%3Fprompt%3DFix%2520CI%26originUrl%3Dgit%40github.com%3Aopenai%2Fexample.git%26path%3D%2FUsers%2Fme%2Fproject) | Starts a new Codex thread. |
| `codex://new?prompt=<text>&originUrl=<url>&path=<directory>` | [`codex://new?prompt=Review%20this&originUrl=git@github.com:openai/example.git&path=/Users/me/project`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fnew%3Fprompt%3DReview%2520this%26originUrl%3Dgit%40github.com%3Aopenai%2Fexample.git%26path%3D%2FUsers%2Fme%2Fproject) | Starts a new Codex thread. |
| `codex://threads/<conversation-uuid>` | [`codex://threads/00000000-0000-0000-0000-000000000000`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fthreads%2F00000000-0000-0000-0000-000000000000) | Opens a Codex thread. |
| `codex://settings` | [`codex://settings`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fsettings) | Opens settings. |
| `codex://settings/browser-use` | [`codex://settings/browser-use`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fsettings%2Fbrowser-use) | Opens browser-use settings. |
| `codex://settings/computer-use/google-chrome` | [`codex://settings/computer-use/google-chrome`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fsettings%2Fcomputer-use%2Fgoogle-chrome) | Opens Chrome computer-use settings. |
| `codex://settings/connections` | [`codex://settings/connections`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fsettings%2Fconnections) | Opens connections settings. |
| `codex://skills` | [`codex://skills`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fskills) | Opens skills. |
| `codex://automations` | [`codex://automations`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fautomations) | Opens automation creation. |
| `codex://codex-app/apply-config` | [`codex://codex-app/apply-config`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fcodex-app%2Fapply-config) | Applies Codex app config. |
| `codex://connector/oauth_callback?...&returnTo=<optional>` | [`codex://connector/oauth_callback?code=AUTH_CODE&state=STATE&returnTo=settings`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fconnector%2Foauth_callback%3Fcode%3DAUTH_CODE%26state%3DSTATE%26returnTo%3Dsettings) | Completes connector OAuth. |
| `codex://plugins/install/<pluginName>?marketplace=<marketplaceName>` | [`codex://plugins/install/browser-use?marketplace=openai-bundled`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fplugins%2Finstall%2Fbrowser-use%3Fmarketplace%3Dopenai-bundled) | Installs a marketplace plugin. |
| `codex://plugins/<pluginName>?marketplacePath=<path>[&mode=share]` | [`codex://plugins/browser-use?marketplacePath=/Users/me/marketplace.json&mode=share`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fplugins%2Fbrowser-use%3FmarketplacePath%3D%2FUsers%2Fme%2Fmarketplace.json%26mode%3Dshare) | Opens plugin details or share flow. |
| `codex://plugins/<pluginName>?hostId=<hostId>&source=manage` | [`codex://plugins/browser-use?hostId=local&source=manage`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fplugins%2Fbrowser-use%3FhostId%3Dlocal%26source%3Dmanage) | Opens plugin management. |
| `codex://pets/install?name=<name>&imageUrl=<image-url>&description=<optional>` | [`codex://pets/install?name=Orbit&imageUrl=https%3A%2F%2Fexample.com%2Forbit.png&description=Desk%20pet`](https://f.github.io/awesome-deeplinks/open.html?url=codex%3A%2F%2Fpets%2Finstall%3Fname%3DOrbit%26imageUrl%3Dhttps%253A%252F%252Fexample.com%252Forbit.png%26description%3DDesk%2520pet) | Installs a Codex pet. |

### Cursor

- Bundle ID: `com.todesktop.230313mzl4w4u92`
- Source app: `/Applications/Cursor.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `cursor://<route>` | [`cursor://anysphere.cursor-deeplink/`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2F) | Base Cursor deeplink handler. |
| `cursor://<route>` | [`cursor://anysphere.cursor-deeplink/command/create?name=test&content=`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fcommand%2Fcreate%3Fname%3Dtest%26content%3D) | Creates a command with name and content. |
| `cursor://anysphere.cursor-deeplink/<route>` | [`cursor://anysphere.cursor-deeplink/createchat`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fcreatechat) | Creates or opens a chat. |
| `cursor://anysphere.cursor-deeplink/<route>` | [`cursor://anysphere.cursor-deeplink/mcp/install?name=<server-name>&config=<base64-json>`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fmcp%2Finstall%3Fname%3D%3Cserver-name%3E%26config%3D%3Cbase64-json%3E) | Installs an MCP server from encoded config. |
| `cursor://anysphere.cursor-deeplink/<route>` | [`cursor://anysphere.cursor-deeplink/background-agent?bcId=<background-agent-id>`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fbackground-agent%3FbcId%3D%3Cbackground-agent-id%3E) | Opens a background agent by ID. |
| `cursor://anysphere.cursor-deeplink/<route>` | [`cursor://anysphere.cursor-deeplink/background-agent/setup`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fbackground-agent%2Fsetup) | Starts background agent setup. |
| `cursor://anysphere.cursor-deeplink/<route>` | [`cursor://anysphere.cursor-deeplink/automations`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fautomations) | Opens Automations. |
| `cursor://anysphere.cursor-deeplink/<route>` | [`cursor://anysphere.cursor-deeplink/automations/<route>`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fautomations%2F%3Croute%3E) | Opens an Automations subroute. |
| `cursor://anysphere.cursor-deeplink/<route>` | [`cursor://anysphere.cursor-deeplink/settings`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fsettings) | Opens settings. |
| `cursor://anysphere.cursor-deeplink/<route>` | [`cursor://anysphere.cursor-deeplink/settings/background-composer`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fsettings%2Fbackground-composer) | Opens background composer settings. |
| `cursor://anysphere.cursor-deeplink/<route>` | [`cursor://anysphere.cursor-deeplink/settings/plugins`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fsettings%2Fplugins) | Opens plugin settings. |
| `cursor://anysphere.cursor-deeplink/<route>` | [`cursor://anysphere.cursor-deeplink/prompt?text=<prompt>&workspace=<workspace-name>&mode=<mode>`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fprompt%3Ftext%3D%3Cprompt%3E%26workspace%3D%3Cworkspace-name%3E%26mode%3D%3Cmode%3E) | Prefills a prompt, workspace, and mode. |
| `cursor://anysphere.cursor-deeplink/<route>` | [`cursor://anysphere.cursor-deeplink/command?name=<command-name>&text=<command-content>`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fcommand%3Fname%3D%3Ccommand-name%3E%26text%3D%3Ccommand-content%3E) | Creates a command. |
| `cursor://anysphere.cursor-deeplink/<route>` | [`cursor://anysphere.cursor-deeplink/rule?name=<rule-name>&text=<rule-content>`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Frule%3Fname%3D%3Crule-name%3E%26text%3D%3Crule-content%3E) | Creates a rule. |
| `cursor://anysphere.cursor-deeplink/<route>` | [`cursor://anysphere.cursor-deeplink/pr-review?url=<pull-request-url>`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fpr-review%3Furl%3D%3Cpull-request-url%3E) | Opens PR review for a URL. |
| `cursor://anysphere.cursor-deeplink/<route>` | [`cursor://anysphere.cursor-deeplink/plugin/add?id=<plugin-id>`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fplugin%2Fadd%3Fid%3D%3Cplugin-id%3E) | Opens plugin install for an ID. |
| `cursor://anysphere.cursor-deeplink/<route>` | [`cursor://anysphere.cursor-deeplink/github-connect-callback?state=<state>&code=<code>`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fgithub-connect-callback%3Fstate%3D%3Cstate%3E%26code%3D%3Ccode%3E) | Handles GitHub connection callback. |
| `cursor://anysphere.cursor-deeplink/<route>` | [`cursor://anysphere.cursor-deeplink/glass`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Fanysphere.cursor-deeplink%2Fglass) | Opens or focuses the glass window. |
| `cursor://file/<absolute-path>:<line>:<column>` | [`cursor://file/Users/example/project/app.ts:1:1`](https://f.github.io/awesome-deeplinks/open.html?url=cursor%3A%2F%2Ffile%2FUsers%2Fexample%2Fproject%2Fapp.ts%3A1%3A1) | Opens a file at line and column. |

### GitHub Copilot

- Bundle ID: `com.github.githubapp`
- Source app: `/Applications/GitHub Copilot.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `gh://<route>` | [`gh://`](https://f.github.io/awesome-deeplinks/open.html?url=gh%3A%2F%2F) | Short alias for GitHub Copilot app routes. |
| `ghapp://<route>` | [`ghapp://`](https://f.github.io/awesome-deeplinks/open.html?url=ghapp%3A%2F%2F) | Opens GitHub app routes. |
| `github-app://<route>` | [`github-app://`](https://f.github.io/awesome-deeplinks/open.html?url=github-app%3A%2F%2F) | Opens GitHub app routes. |

### Google Chrome

- Bundle ID: `com.google.Chrome`
- Source app: `/Applications/Google Chrome.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `google-chrome://<route>` | [`google-chrome://`](https://f.github.io/awesome-deeplinks/open.html?url=google-chrome%3A%2F%2F) | Opens links in Google Chrome. |

### Keynote

- Bundle ID: `com.apple.iWork.Keynote`
- Source app: `/Applications/Keynote.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `com.apple.iwork.keynote-share://<route>` | [`com.apple.iwork.keynote-share://`](https://f.github.io/awesome-deeplinks/open.html?url=com.apple.iwork.keynote-share%3A%2F%2F) | Handles Keynote share links. |

### Numbers

- Bundle ID: `com.apple.iWork.Numbers`
- Source app: `/Applications/Numbers.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `com.apple.iwork.numbers-share://<route>` | [`com.apple.iwork.numbers-share://`](https://f.github.io/awesome-deeplinks/open.html?url=com.apple.iwork.numbers-share%3A%2F%2F) | Handles Numbers share links. |

### Ollama

- Bundle ID: `com.electron.ollama`
- Source app: `/Applications/Ollama.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `ollama://<route>` | [`ollama://`](https://f.github.io/awesome-deeplinks/open.html?url=ollama%3A%2F%2F) | Opens Ollama app routes. |

### OrbStack

- Bundle ID: `dev.kdrag0n.MacVirt`
- Source app: `/Applications/OrbStack.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `orbstack://<route>` | [`orbstack://`](https://f.github.io/awesome-deeplinks/open.html?url=orbstack%3A%2F%2F) | Opens OrbStack app routes. |

### Pages

- Bundle ID: `com.apple.iWork.Pages`
- Source app: `/Applications/Pages.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `com.apple.iwork.pages-share://<route>` | [`com.apple.iwork.pages-share://`](https://f.github.io/awesome-deeplinks/open.html?url=com.apple.iwork.pages-share%3A%2F%2F) | Handles Pages share links. |

### Raycast

- Bundle ID: `com.raycast.macos`
- Source app: `/Applications/Raycast.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `com.raycast://<route>` | [`com.raycast://`](https://f.github.io/awesome-deeplinks/open.html?url=com.raycast%3A%2F%2F) | Alternate Raycast app scheme. |
| `raycast://<route>` | [`raycast://extensions`](https://f.github.io/awesome-deeplinks/open.html?url=raycast%3A%2F%2Fextensions) | Opens Raycast routes such as extensions. |

### Safari

- Bundle ID: `com.apple.Safari`
- Source app: `/Applications/Safari.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `prefs://<route>` | [`prefs://`](https://f.github.io/awesome-deeplinks/open.html?url=prefs%3A%2F%2F) | Opens Safari preference routes. |
| `x-safari-https://<route>` | [`x-safari-https://`](https://f.github.io/awesome-deeplinks/open.html?url=x-safari-https%3A%2F%2F) | Opens Safari HTTPS start-page routes. |
| `x-webkit-app-launch://<route>` | [`x-webkit-app-launch://`](https://f.github.io/awesome-deeplinks/open.html?url=x-webkit-app-launch%3A%2F%2F) | Launches Safari web app routes. |

### Setapp

- Bundle ID: `com.setapp.DesktopClient`
- Source app: `/Applications/Setapp.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `setappDiscovery://<route>` | [`setappDiscovery://`](https://f.github.io/awesome-deeplinks/open.html?url=setappDiscovery%3A%2F%2F) | Opens Setapp discovery routes. |

### Slack

- Bundle ID: `com.tinyspeck.slackmacgap`
- Source app: `/Applications/Slack.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `slack://<route>` | [`slack://open`](https://f.github.io/awesome-deeplinks/open.html?url=slack%3A%2F%2Fopen) | Opens Slack app routes. |

### Spotify

- Bundle ID: `com.spotify.client`
- Source app: `/Applications/Spotify.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `spotify://<route>` | [`spotify://open.spotify.com`](https://f.github.io/awesome-deeplinks/open.html?url=spotify%3A%2F%2Fopen.spotify.com) | Opens Spotify content routes. |

### Textream

- Bundle ID: `dev.fka.textream`
- Source app: `/Applications/Textream.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `textream://<route>` | [`textream://`](https://f.github.io/awesome-deeplinks/open.html?url=textream%3A%2F%2F) | Opens Textream app routes. |

### Visual Studio Code - Insiders

- Bundle ID: `com.microsoft.VSCodeInsiders`
- Source app: `/Applications/Visual Studio Code - Insiders.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `vscode-insiders://file/<absolute-path>:<line>:<column>` | [`vscode-insiders://file/Users/example/project/app.ts:1:1`](https://f.github.io/awesome-deeplinks/open.html?url=vscode-insiders%3A%2F%2Ffile%2FUsers%2Fexample%2Fproject%2Fapp.ts%3A1%3A1) | Opens a file at line and column in VS Code Insiders. |

### Windsurf - Next

- Bundle ID: `com.exafunction.windsurfNext`
- Source app: `/Applications/Windsurf - Next.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `windsurf-next://<route>` | [`windsurf-next://`](https://f.github.io/awesome-deeplinks/open.html?url=windsurf-next%3A%2F%2F) | Opens Windsurf Next app routes. |

### Xcode

- Bundle ID: `com.apple.dt.Xcode`
- Source app: `/Applications/Xcode.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `apple-reference-documentation://<route>` | [`apple-reference-documentation://`](https://f.github.io/awesome-deeplinks/open.html?url=apple-reference-documentation%3A%2F%2F) | Opens Apple reference documentation. |
| `doc://<route>` | [`doc://`](https://f.github.io/awesome-deeplinks/open.html?url=doc%3A%2F%2F) | Opens documentation links in Xcode. |
| `interface-builder://<route>` | [`interface-builder://`](https://f.github.io/awesome-deeplinks/open.html?url=interface-builder%3A%2F%2F) | Opens Interface Builder routes. |
| `x-xcode-documentation://<route>` | [`x-xcode-documentation://`](https://f.github.io/awesome-deeplinks/open.html?url=x-xcode-documentation%3A%2F%2F) | Opens Xcode documentation. |
| `xcdevice://<route>` | [`xcdevice://`](https://f.github.io/awesome-deeplinks/open.html?url=xcdevice%3A%2F%2F) | Opens Xcode device-management routes. |
| `xcdoc://<route>` | [`xcdoc://`](https://f.github.io/awesome-deeplinks/open.html?url=xcdoc%3A%2F%2F) | Opens XCDoc documentation routes. |
| `xcode://<route>` | [`xcode://`](https://f.github.io/awesome-deeplinks/open.html?url=xcode%3A%2F%2F) | Opens Xcode app routes. |

### zoom.us

- Bundle ID: `us.zoom.xos`
- Source app: `/Applications/zoom.us.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `callto://<route>` | [`callto://`](https://f.github.io/awesome-deeplinks/open.html?url=callto%3A%2F%2F) | Starts a Zoom call from a phone-style link. |
| `sip://<route>` | [`sip://`](https://f.github.io/awesome-deeplinks/open.html?url=sip%3A%2F%2F) | Starts a SIP call in Zoom. |
| `zoommtg://<route>?<parameters>` | [`zoommtg://zoom.us/join?confno=123456789`](https://f.github.io/awesome-deeplinks/open.html?url=zoommtg%3A%2F%2Fzoom.us%2Fjoin%3Fconfno%3D123456789) | Joins a Zoom meeting by meeting number. |
| `zoomus://<route>?<parameters>` | [`zoomus://zoom.us/join?confno=123456789`](https://f.github.io/awesome-deeplinks/open.html?url=zoomus%3A%2F%2Fzoom.us%2Fjoin%3Fconfno%3D123456789) | Opens Zoom meeting routes. |

### ZoomLauncher

- Bundle ID: `us.zoom.Launcher`
- Source app: `/Applications/ZoomLauncher.app`

| Deeplink format | Example link | Description |
| --- | --- | --- |
| `zoommtg://<route>?<parameters>` | [`zoommtg://zoom.us/join?confno=123456789`](https://f.github.io/awesome-deeplinks/open.html?url=zoommtg%3A%2F%2Fzoom.us%2Fjoin%3Fconfno%3D123456789) | Launches a Zoom meeting through ZoomLauncher. |
| `zoomphonecall://<route>` | [`zoomphonecall://`](https://f.github.io/awesome-deeplinks/open.html?url=zoomphonecall%3A%2F%2F) | Starts a Zoom Phone call. |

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
