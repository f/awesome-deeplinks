#!/usr/bin/env python3
"""Extract app deeplink declarations from macOS .app bundles.

The extractor focuses on signals an app declares locally:

- CFBundleURLTypes in Info.plist files
- optional custom-scheme URL examples found in bundle text files

It cannot prove every route an app accepts. Treat the output as a starting point
and verify route-specific examples before contributing them.
"""

from __future__ import annotations

import argparse
import json
import plistlib
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable
from urllib.parse import quote


DEFAULT_APP_DIRS = (
    Path("/Applications"),
    Path.home() / "Applications",
    Path("/System/Applications"),
)

TEXT_SUFFIXES = {
    ".html",
    ".js",
    ".json",
    ".md",
    ".plist",
    ".strings",
    ".txt",
    ".xml",
}

IGNORED_SCHEMES = {
    "about",
    "blob",
    "data",
    "file",
    "ftp",
    "http",
    "https",
    "urn",
    "ws",
    "wss",
}

DEEPLINK_OPENER_BASE = "https://f.github.io/awesome-deeplinks/open.html?url="

KNOWN_EXAMPLES = {
    "cursor": "cursor://file/Users/example/project/app.ts:1:1",
    "vscode": "vscode://file/Users/example/project/app.ts:1:1",
    "vscode-insiders": "vscode-insiders://file/Users/example/project/app.ts:1:1",
    "slack": "slack://open",
    "raycast": "raycast://extensions",
    "google-chrome": "google-chrome://example.com",
    "googlechrome": "googlechrome://example.com",
    "googlechromes": "googlechromes://example.com",
    "firefox": "firefox://open-url?url=https://example.com",
    "onepassword": "onepassword://",
    "onepassword8": "onepassword8://",
    "spotify": "spotify:track:6rqhFgbbKwnb9MLmUQDhG6",
    "tel": "tel:1-408-555-5555",
    "tel-phoneapp": "tel-phoneapp://14085551212",
    "zoommtg": "zoommtg://zoom.us/join?confno=123456789",
    "zoomus": "zoomus://zoom.us/join?confno=123456789",
    "xcode": "xcode://",
    "sms": "sms:1-408-555-1212",
    "facetime": "facetime://user@example.com",
    "facetime-group": "facetime-group://",
    "facetime-open-link": "facetime-open-link://",
    "facetime-audio": "facetime-audio://user@example.com",
    "ichat": "iChat://user@example.com",
    "im": "im://user@example.com",
    "imessage": "imessage://user@example.com",
    "mailto": "mailto:foo@example.com?subject=Hello",
    "message": "message://%3Cmessage-id%3E",
    "maps": "maps://?q=Coffee",
    "map": "map://?q=Coffee",
    "mapitem": "mapitem://",
    "shortcuts": "shortcuts://run-shortcut?name=Example&input=text&text=Hello",
    "shortcuts-production": "shortcuts-production://",
    "workflow": "workflow://run-workflow?name=Example",
    "x-apple.systempreferences": "x-apple.systempreferences:com.apple.Software-Update-Settings.extension",
    "callto": "callto://14085551212",
    "sip": "sip://user@example.com",
    "zoomphonecall": "zoomphonecall://call?number=14085551212",
}

KNOWN_DESCRIPTIONS = {
    "apple-reference-documentation": "Opens Apple reference documentation.",
    "beeper": "Opens Beeper app routes.",
    "callto": "Starts a call from a phone-style link.",
    "chatgpt": "Opens ChatGPT app routes.",
    "claude": "Opens Claude app routes.",
    "codex": "Opens Codex app routes.",
    "com.apple.iwork.keynote-share": "Handles Keynote share links.",
    "com.apple.iwork.numbers-share": "Handles Numbers share links.",
    "com.apple.iwork.pages-share": "Handles Pages share links.",
    "com.openai.chat": "Handles ChatGPT auth callback routes.",
    "com.raycast": "Alternate Raycast app scheme.",
    "cursor": "Opens a file at line and column.",
    "doc": "Opens documentation links.",
    "gh": "Short alias for GitHub app routes.",
    "ghapp": "Opens GitHub app routes.",
    "github-app": "Opens GitHub app routes.",
    "google-chrome": "Opens links in Google Chrome.",
    "interface-builder": "Opens Interface Builder routes.",
    "facetime": "Starts a FaceTime call.",
    "facetime-audio": "Starts a FaceTime Audio call.",
    "facetime-group": "Opens FaceTime group-call routes.",
    "facetime-open-link": "Opens FaceTime link routes.",
    "ichat": "Opens legacy iChat/Messages routes.",
    "im": "Opens instant-message routes.",
    "imessage": "Starts an iMessage conversation.",
    "itms-messages": "Opens Messages Store routes.",
    "itms-messagess": "Opens secure Messages Store routes.",
    "map": "Opens Maps search routes.",
    "maps": "Opens Maps search routes.",
    "message": "Opens a Mail message by Message-ID.",
    "messages": "Opens Messages routes.",
    "mail-pref-pane": "Opens Mail settings panes.",
    "mailto": "Opens an email compose window.",
    "ollama": "Opens Ollama app routes.",
    "onepassword": "Opens 1Password app routes.",
    "onepassword8": "Opens 1Password 8 app routes.",
    "openai": "Opens OpenAI app routes.",
    "orbstack": "Opens OrbStack app routes.",
    "phoneapp": "Opens Phone app routes.",
    "prefs": "Opens preference routes.",
    "raycast": "Opens Raycast routes.",
    "setappdiscovery": "Opens Setapp discovery routes.",
    "shortcuts": "Opens or runs Shortcuts.",
    "shortcuts-production": "Opens Shortcuts production routes.",
    "sip": "Starts a SIP call.",
    "slack": "Opens Slack app routes.",
    "sms": "Starts a message to a phone number.",
    "sms-private": "Opens private Messages routes.",
    "spotify": "Opens Spotify content by URI.",
    "tel": "Starts a phone call.",
    "tel-phoneapp": "Starts a Phone app call route.",
    "telephony": "Opens telephony routes.",
    "textream": "Opens Textream app routes.",
    "vscode": "Opens a file at line and column.",
    "vscode-insiders": "Opens a file at line and column in VS Code Insiders.",
    "windsurf-next": "Opens Windsurf Next app routes.",
    "workflow": "Opens legacy Workflow/Shortcuts routes.",
    "x-safari-https": "Opens Safari HTTPS start-page routes.",
    "x-webkit-app-launch": "Launches Safari web app routes.",
    "x-xcode-documentation": "Opens Xcode documentation.",
    "x-apple.systempreferences": "Opens a System Settings pane.",
    "xcdevice": "Opens Xcode device-management routes.",
    "xcdoc": "Opens XCDoc documentation routes.",
    "xcode": "Opens Xcode app routes.",
    "vmshow": "Opens voicemail routes.",
    "zoommtg": "Joins a Zoom meeting.",
    "zoomphonecall": "Starts a Zoom Phone call.",
    "zoomus": "Opens Zoom meeting routes.",
}


@dataclass(frozen=True)
class DeepLink:
    deeplink_format: str
    example_link: str
    description: str
    source: str


@dataclass(frozen=True)
class AppReport:
    name: str
    bundle_identifier: str | None
    path: str
    deeplinks: list[DeepLink]


def load_plist(path: Path) -> dict:
    with path.open("rb") as handle:
        return plistlib.load(handle)


def markdown_escape(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ")


def markdown_link_target(value: str) -> str:
    return DEEPLINK_OPENER_BASE + quote(value, safe="")


def markdown_example_link(value: str) -> str:
    return f"[`{markdown_escape(value)}`]({markdown_link_target(value)})"


def app_name_from_path(path: Path) -> str:
    name = path.name
    return name[:-4] if name.endswith(".app") else name


def iter_app_paths(app_dirs: Iterable[Path]) -> list[Path]:
    apps: list[Path] = []
    for app_dir in app_dirs:
        if not app_dir.exists():
            continue
        apps.extend(sorted(app_dir.glob("*.app"), key=lambda item: item.name.lower()))
    seen: set[str] = set()
    unique: list[Path] = []
    for app in apps:
        key = str(app.resolve())
        if key not in seen:
            seen.add(key)
            unique.append(app)
    return unique


def resolve_app_targets(targets: list[str], app_dirs: Iterable[Path]) -> list[Path]:
    all_apps = iter_app_paths(app_dirs)
    resolved: list[Path] = []

    for target in targets:
        target_path = Path(target).expanduser()
        if target_path.exists():
            resolved.append(target_path)
            continue

        query = target.lower().removesuffix(".app")
        exact = [
            app
            for app in all_apps
            if app_name_from_path(app).lower() == query
            or app.name.lower() == f"{query}.app"
        ]
        partial = [
            app
            for app in all_apps
            if query in app_name_from_path(app).lower() and app not in exact
        ]
        matches = exact or partial
        if not matches:
            print(f"warning: no app found for {target!r}", file=sys.stderr)
            continue
        resolved.append(matches[0])
        if len(matches) > 1:
            names = ", ".join(app.name for app in matches[1:4])
            print(
                f"warning: {target!r} matched multiple apps; using {matches[0].name}"
                + (f" over {names}" if names else ""),
                file=sys.stderr,
            )

    seen: set[str] = set()
    unique: list[Path] = []
    for app in resolved:
        key = str(app.resolve())
        if key not in seen:
            seen.add(key)
            unique.append(app)
    return unique


def info_plist_paths(app_path: Path, include_nested: bool) -> list[Path]:
    main = app_path / "Contents" / "Info.plist"
    paths = [main] if main.exists() else []
    if include_nested:
        paths.extend(
            path
            for path in sorted((app_path / "Contents").rglob("Info.plist"))
            if path != main
        )
    return paths


def source_label(app_path: Path, plist_path: Path) -> str:
    try:
        rel = plist_path.relative_to(app_path)
        return str(rel)
    except ValueError:
        return str(plist_path)


def example_for_scheme(scheme: str) -> str:
    normalized = scheme.lower()
    return KNOWN_EXAMPLES.get(normalized, f"{scheme}://")


def format_for_scheme(scheme: str) -> str:
    normalized = scheme.lower()
    if scheme in {"cursor", "vscode", "vscode-insiders"}:
        return f"{scheme}://file/<absolute-path>:<line>:<column>"
    if scheme in {"google-chrome", "googlechrome", "googlechromes"}:
        return f"{scheme}://<host>/<path>"
    if scheme in {"zoommtg", "zoomus"}:
        return f"{scheme}://<route>?<parameters>"
    if scheme in {"callto", "sip"}:
        return f"{scheme}://<address>"
    if scheme in {"facetime", "facetime-audio"}:
        return f"{scheme}://<phone-or-email>"
    if normalized == "message":
        return "message://<message-id>"
    if normalized in {"ichat", "im", "imessage"}:
        return f"{scheme}://<handle>"
    if normalized == "tel-phoneapp":
        return "tel-phoneapp://<phone-number>"
    if normalized == "zoomphonecall":
        return "zoomphonecall://<route>"
    if normalized == "spotify":
        return "spotify:<type>:<id>"
    if normalized == "sms":
        return "sms:<phone-number>"
    if normalized == "mailto":
        return "mailto:<email>[?<headers>]"
    if normalized == "tel":
        return "tel:<phone-number>"
    if normalized == "x-apple.systempreferences":
        return "x-apple.systempreferences:<pane-id>[?<anchor>]"
    return f"{scheme}://<route>"


def description_for_scheme(scheme: str, url_name: str | None) -> str:
    normalized = scheme.lower()
    if normalized in KNOWN_DESCRIPTIONS:
        return KNOWN_DESCRIPTIONS[normalized]
    if normalized.endswith("-share") or ".share" in normalized:
        return "Handles share links."
    if url_name and url_name != "unnamed URL type":
        label = re.sub(r"\b(URL|Protocol|Scheme|Deep Link)\b", "", url_name).strip()
        label = re.sub(r"\s+", " ", label)
        if label:
            return f"Opens {label} routes."
    return f"Opens {scheme} app routes."


def extract_url_types(app_path: Path, include_nested: bool) -> tuple[list[DeepLink], dict]:
    links: list[DeepLink] = []
    main_plist: dict = {}

    for plist_path in info_plist_paths(app_path, include_nested):
        try:
            plist = load_plist(plist_path)
        except Exception as exc:
            print(f"warning: could not read {plist_path}: {exc}", file=sys.stderr)
            continue

        if not main_plist:
            main_plist = plist

        for url_type in plist.get("CFBundleURLTypes", []) or []:
            url_name = url_type.get("CFBundleURLName") or "unnamed URL type"
            schemes = url_type.get("CFBundleURLSchemes", []) or []
            for scheme in schemes:
                if not scheme or scheme.lower() in IGNORED_SCHEMES:
                    continue
                source = source_label(app_path, plist_path)
                links.append(
                    DeepLink(
                        deeplink_format=format_for_scheme(scheme),
                        example_link=example_for_scheme(scheme),
                        description=description_for_scheme(scheme, url_name),
                        source=f"{source}:CFBundleURLTypes",
                    )
                )

    return links, main_plist


def likely_text_file(path: Path, max_bytes: int) -> bool:
    try:
        if path.stat().st_size > max_bytes:
            return False
    except OSError:
        return False
    return path.suffix.lower() in TEXT_SUFFIXES


def extract_bundle_urls(
    app_path: Path,
    registered_schemes: set[str],
    include_unregistered: bool,
    max_bytes: int,
    max_matches: int,
) -> list[DeepLink]:
    if not registered_schemes and not include_unregistered:
        return []

    registered_scheme_names = {scheme.lower() for scheme in registered_schemes}
    if include_unregistered:
        url_re = re.compile(
            r"\b([A-Za-z][A-Za-z0-9+.-]{1,63})://"
            r"[A-Za-z0-9._~:/?#\[\]@!&+,;=%-]+",
            re.IGNORECASE,
        )
    else:
        escaped = "|".join(re.escape(scheme) for scheme in sorted(registered_schemes))
        url_re = re.compile(
            rf"\b({escaped})://[A-Za-z0-9._~:/?#\[\]@!&+,;=%-]+",
            re.IGNORECASE,
        )
    found: dict[str, tuple[str, str]] = {}

    for path in sorted((app_path / "Contents").rglob("*")):
        if len(found) >= max_matches:
            break
        if not path.is_file() or not likely_text_file(path, max_bytes):
            continue
        try:
            text = path.read_text(errors="ignore")
        except OSError:
            continue
        for match in url_re.finditer(text):
            url = match.group(0).rstrip(".,;")
            if "$" in url or "..." in url:
                continue
            scheme = match.group(1)
            normalized_scheme = scheme.lower()
            if normalized_scheme in IGNORED_SCHEMES:
                continue
            if registered_schemes and not include_unregistered and normalized_scheme not in registered_scheme_names:
                continue
            if url not in found:
                found[url] = (scheme, source_label(app_path, path))
            if len(found) >= max_matches:
                break

    links: list[DeepLink] = []
    for url, (scheme, source) in sorted(found.items(), key=lambda item: item[0]):
        links.append(
            DeepLink(
                deeplink_format=f"{scheme}://<route>",
                example_link=url,
                description="Candidate route found in bundled source.",
                source=f"{source}:bundle-scan",
            )
        )
    return links


def dedupe_links(links: Iterable[DeepLink]) -> list[DeepLink]:
    seen: set[tuple[str, str, str]] = set()
    deduped: list[DeepLink] = []
    for link in links:
        key = (link.deeplink_format, link.example_link, link.source)
        if key in seen:
            continue
        seen.add(key)
        deduped.append(link)
    return deduped


def inspect_app(
    app_path: Path,
    include_nested: bool,
    scan_bundle: bool,
    scan_unregistered: bool,
    max_scan_bytes: int,
    max_scan_matches: int,
) -> AppReport:
    links, plist = extract_url_types(app_path, include_nested)

    if scan_bundle:
        schemes = {
            link.deeplink_format.split(":", 1)[0]
            for link in links
        }
        links.extend(
            extract_bundle_urls(
                app_path,
                schemes,
                include_unregistered=scan_unregistered,
                max_bytes=max_scan_bytes,
                max_matches=max_scan_matches,
            )
        )

    app_name = (
        plist.get("CFBundleDisplayName")
        or plist.get("CFBundleName")
        or app_name_from_path(app_path)
    )
    return AppReport(
        name=app_name,
        bundle_identifier=plist.get("CFBundleIdentifier"),
        path=str(app_path),
        deeplinks=dedupe_links(links),
    )


def app_report_to_markdown(report: AppReport) -> str:
    lines = [f"### {report.name}", ""]
    lines.append(f"- Bundle ID: `{report.bundle_identifier or 'unknown'}`")
    lines.append(f"- Source app: `{report.path}`")
    lines.append("")
    lines.append("| Deeplink format | Example link | Description |")
    lines.append("| --- | --- | --- |")
    if not report.deeplinks:
        lines.append("| _None found_ | _None found_ | No custom deeplink schemes found locally. |")
    else:
        for link in sorted(report.deeplinks, key=lambda item: item.deeplink_format.lower()):
            lines.append(
                "| "
                + " | ".join(
                    [
                        f"`{markdown_escape(link.deeplink_format)}`",
                        markdown_example_link(link.example_link),
                        markdown_escape(link.description),
                    ]
                )
                + " |"
            )
    return "\n".join(lines)


def reports_to_markdown(reports: list[AppReport]) -> str:
    return "\n\n".join(app_report_to_markdown(report) for report in reports)


def reports_to_json(reports: list[AppReport]) -> str:
    return json.dumps([asdict(report) for report in reports], indent=2, sort_keys=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Extract deeplink declarations from macOS .app bundles."
    )
    parser.add_argument(
        "targets",
        nargs="*",
        help="App names or paths. Names are matched in application directories.",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Inspect every .app found in the application directories.",
    )
    parser.add_argument(
        "--app-dir",
        action="append",
        type=Path,
        default=[],
        help="Application directory to search. Can be repeated.",
    )
    parser.add_argument(
        "--format",
        choices=("markdown", "json"),
        default="markdown",
        help="Output format.",
    )
    parser.add_argument(
        "--nested",
        action="store_true",
        help="Also inspect nested Info.plist files under the app bundle.",
    )
    parser.add_argument(
        "--scan-bundle",
        action="store_true",
        help="Search small text files for examples using registered schemes.",
    )
    parser.add_argument(
        "--scan-unregistered",
        action="store_true",
        help="With --scan-bundle, also report non-web custom schemes found in text files.",
    )
    parser.add_argument(
        "--max-scan-bytes",
        type=int,
        default=1_000_000,
        help="Largest text file to inspect when --scan-bundle is used.",
    )
    parser.add_argument(
        "--max-scan-matches",
        type=int,
        default=25,
        help="Maximum bundle-scan examples per app.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    app_dirs = args.app_dir or list(DEFAULT_APP_DIRS)

    if args.all:
        app_paths = iter_app_paths(app_dirs)
    else:
        if not args.targets:
            print("error: provide app targets or use --all", file=sys.stderr)
            return 2
        app_paths = resolve_app_targets(args.targets, app_dirs)

    reports = [
        inspect_app(
            app_path=app_path,
            include_nested=args.nested,
            scan_bundle=args.scan_bundle,
            scan_unregistered=args.scan_unregistered,
            max_scan_bytes=args.max_scan_bytes,
            max_scan_matches=args.max_scan_matches,
        )
        for app_path in app_paths
    ]

    if args.format == "json":
        print(reports_to_json(reports))
    else:
        print(reports_to_markdown(reports))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
