#!/usr/bin/env python3
"""Regenerate the project card blocks in the GitHub profile README.

Reads the public repositories of the configured GitHub owner via the REST API,
merges them with the curated entries from projects.json and rewrites the
content between the PROJECTS markers in README.md.
"""

from __future__ import annotations

import html
import json
import os
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "projects.json"
README_PATH = ROOT / "README.md"
ICON_EXTS = (".svg", ".png", ".webp")
DEFAULT_ICON = "assets/projects/default.svg"

MARKERS = {
    "ru": ("<!-- PROJECTS:START -->", "<!-- PROJECTS:END -->"),
    "en": ("<!-- PROJECTS-EN:START -->", "<!-- PROJECTS-EN:END -->"),
}

LINK_LABELS = {
    "ru": {"site": "Сайт", "code": "Код", "releases": "Релизы"},
    "en": {"site": "Website", "code": "Code", "releases": "Releases"},
}


def fetch_repos(owner: str) -> dict[str, dict]:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "wellpopoff-profile-updater",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    repos: list[dict] = []
    page = 1
    while True:
        url = (
            f"https://api.github.com/users/{owner}/repos"
            f"?type=owner&per_page=100&sort=full_name&page={page}"
        )
        request = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                batch = json.load(response)
        except Exception as exc:  # noqa: BLE001 - surfaced to the workflow log
            print(f"error: failed to fetch repositories: {exc}", file=sys.stderr)
            raise SystemExit(1) from exc
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return {repo["name"]: repo for repo in repos}


def resolve_icon(entry: dict, repo: str) -> str:
    configured = entry.get("icon")
    if configured and (ROOT / configured).is_file():
        return configured
    for name in (repo, repo.lower()):
        for ext in ICON_EXTS:
            candidate = f"assets/projects/{name}{ext}"
            if (ROOT / candidate).is_file():
                return candidate
    return DEFAULT_ICON


def resolve_site(entry: dict, data: dict, owner: str, repo: str) -> str | None:
    site = (entry.get("site") or "").strip()
    if not site:
        homepage = (data.get("homepage") or "").strip()
        if homepage:
            site = homepage if homepage.startswith(("http://", "https://")) else f"https://{homepage}"
        elif data.get("has_pages"):
            site = f"https://{owner}.github.io/{repo}/"
    return site or None


def resolve_meta(entry: dict, data: dict) -> str:
    meta = (entry.get("meta") or "").strip()
    if meta:
        return meta
    parts: list[str] = []
    language = data.get("language")
    if language:
        parts.append(language)
    license_info = data.get("license") or {}
    spdx = license_info.get("spdx_id")
    if spdx and spdx != "NOASSERTION":
        parts.append(spdx)
    return " · ".join(parts)


def make_entry(entry: dict, data: dict, owner: str, repo: str) -> dict:
    repo = data["name"]
    site = resolve_site(entry, data, owner, repo)
    repo_url = f"https://github.com/{owner}/{repo}"
    return {
        "repo": repo,
        "category": entry.get("category") or "other",
        "icon": resolve_icon(entry, repo),
        "ru": (entry.get("ru") or data.get("description") or "").strip(),
        "en": (entry.get("en") or data.get("description") or "").strip(),
        "meta": resolve_meta(entry, data),
        "site": site,
        "repo_url": repo_url,
        "releases_url": f"{repo_url}/releases",
    }


def collect_entries(config: dict, api_repos: dict[str, dict]) -> list[dict]:
    owner = config.get("owner", "wellpopoff")
    profile_repo = config.get("profile_repo", owner)
    entries: list[dict] = []
    seen: set[str] = set()

    for item in config.get("projects", []):
        repo = item.get("repo")
        if not repo or repo in seen or repo == profile_repo:
            continue
        data = api_repos.get(repo)
        if data is None:
            print(f"warning: repository {owner}/{repo} not found, skipping", file=sys.stderr)
            continue
        seen.add(repo)
        entries.append(make_entry(item, data, owner, repo))

    for name in sorted(api_repos):
        if name in seen or name == profile_repo:
            continue
        data = api_repos[name]
        if data.get("fork") or data.get("archived"):
            continue
        fallback = {
            "category": "other",
            "ru": data.get("description") or "",
            "en": data.get("description") or "",
        }
        entries.append(make_entry(fallback, data, owner, name))

    return entries


def render_card(item: dict, lang: str) -> str:
    labels = LINK_LABELS[lang]
    repo = html.escape(item["repo"])
    href = html.escape(item["site"] or item["repo_url"], quote=True)
    href_repo = html.escape(item["repo_url"], quote=True)
    href_releases = html.escape(item["releases_url"], quote=True)
    icon = html.escape(item["icon"], quote=True)

    lines = [
        f'<a href="{href}"><img src="{icon}" width="56" height="56" alt=""></a>',
        f'<h3><a href="{href}">{repo}</a></h3>',
    ]
    description = item.get(lang) or ""
    if description:
        lines.append(f"<p>{html.escape(description)}</p>")
    meta = item.get("meta") or ""
    if meta:
        lines.append(f"<p><sub>{html.escape(meta)}</sub></p>")

    links: list[str] = []
    if item.get("site"):
        links.append(f'<a href="{href}">{labels["site"]}</a>')
    links.append(f'<a href="{href_repo}">{labels["code"]}</a>')
    links.append(f'<a href="{href_releases}">{labels["releases"]}</a>')
    lines.append("<p>" + " · ".join(links) + "</p>")

    body = "\n".join(f"    {line}" for line in lines)
    return f'<td width="50%" valign="top">\n{body}\n  </td>'


def render_table(items: list[dict], lang: str) -> str:
    rows: list[str] = []
    for index in range(0, len(items), 2):
        pair = items[index : index + 2]
        cells = [render_card(item, lang) for item in pair]
        if len(cells) == 1:
            cells.append('<td width="50%" valign="top"></td>')
        joined = "\n".join(f"  {cell}" for cell in cells)
        rows.append(f"<tr>\n{joined}\n</tr>")
    return "<table>\n" + "\n".join(rows) + "\n</table>"


def render_block(entries: list[dict], lang: str, config: dict) -> str:
    categories = config.get("categories", [])
    chunks: list[str] = []
    known_ids: set[str] = set()
    for category in categories:
        cat_id = category.get("id", "other")
        known_ids.add(cat_id)
        items = [entry for entry in entries if entry["category"] == cat_id]
        if not items:
            continue
        title = category.get("title_ru" if lang == "ru" else "title_en") or cat_id
        chunks.append(f"### {title}\n\n{render_table(items, lang)}")
    leftover = [entry for entry in entries if entry["category"] not in known_ids]
    if leftover:
        title = "Другие проекты" if lang == "ru" else "Other projects"
        chunks.append(f"### {title}\n\n{render_table(leftover, lang)}")
    return "\n\n".join(chunks)


def replace_block(text: str, start: str, end: str, content: str) -> str:
    start_index = text.find(start)
    if start_index == -1:
        raise SystemExit(f"error: marker not found in README.md: {start}")
    content_start = start_index + len(start)
    end_index = text.find(end, content_start)
    if end_index == -1:
        raise SystemExit(f"error: marker not found in README.md: {end}")
    return text[:content_start] + "\n\n" + content.strip("\n") + "\n\n" + text[end_index:]


def main() -> int:
    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    owner = config.get("owner", "wellpopoff")
    api_repos = fetch_repos(owner)
    entries = collect_entries(config, api_repos)

    original = README_PATH.read_text(encoding="utf-8")
    updated = original
    for lang, (start, end) in MARKERS.items():
        block = render_block(entries, lang, config)
        updated = replace_block(updated, start, end, block)

    if updated == original:
        print("README.md is up to date")
        return 0
    README_PATH.write_text(updated, encoding="utf-8")
    print(f"README.md updated ({len(entries)} projects)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
