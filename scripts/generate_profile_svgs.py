#!/usr/bin/env python3
"""Generate dark & light adaptive Solar-Terminal SVGs for TangCyrus's GitHub Profile.

Zero third-party dependencies (Python 3.10+ standard library only).
Features the signature SOLAR-C (Solar Eclipse C + Diamond Ring Star + Woven Light Orbits)
totem and Solar Eclipse palette, with live GitHub GraphQL/REST telemetry sync.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import math
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

# ==============================================================================
# PROFILE CONFIGURATION (TangCyrus / CyrusMi — Solar Craft Edition)
# ==============================================================================
PROFILE_CONFIG: dict[str, Any] = {
    "username": "TangCyrus",
    "display_name": "TANGCYRUS",
    "alias": "CyrusMi",
    "badge": "AI AGENT · FULL-STACK",
    "subtitle": "// PERSIAN: SUN · WEAVING LIGHT",
    "status_text": "SOLAR · ONLINE",
    "slogans": [
        "Weaving code, agents & systems like sunlight on brocade",
        "Building CodeTrail, Terse & Hygieia — TS × Vue × Python",
        "Cyrus (Persian: Sun) — crafting clear, resilient software",
    ],
    "neofetch_rows": [
        ("Origin", "Cyrus (Persian: Sun) · Solar Craft"),
        ("Role", "AI Agent & Full-Stack Software Engineer"),
        ("Frontend", "TypeScript · JavaScript · Vue 3 · Vite · CSS"),
        ("Backend", "Python · FastAPI · Node.js · SQLAlchemy"),
        ("Agent Lab", "Code Intelligence · DRY Patterns · Dev Tooling"),
    ],
    "stack_panels": [
        {
            "id": "01",
            "title": "AI AGENT TOOLING",
            "status": "ACTIVE",
            "cmd": "$ codetrail analyze --diff HEAD",
            "items": ["Code Graph", "Impact Trace", "DRY Patterns", "MCP / CLI", "Eval Loops", "Agent SDK"],
        },
        {
            "id": "02",
            "title": "FRONTEND & WEB",
            "status": "RUNNING",
            "cmd": "$ vite build --mode production",
            "items": ["TypeScript", "JavaScript", "Vue 3", "Vite", "CSS / Layout", "Playwright"],
        },
        {
            "id": "03",
            "title": "BACKEND & DATA",
            "status": "VERIFIED",
            "cmd": "$ uvicorn app.main:app --workers 4",
            "items": ["Python 3", "FastAPI", "Node.js", "SQLAlchemy", "PostgreSQL", "REST / WS"],
        },
        {
            "id": "04",
            "title": "DEVOPS & QUALITY",
            "status": "SYNCED",
            "cmd": "$ pytest -q && npm run test:e2e",
            "items": ["Git", "GH Actions", "Pytest", "Docker", "Pre-commit", "Linux / PS"],
        },
    ],
    "featured_projects": [
        {
            "slug": "codetrail",
            "repo": "CodeTrail",
            "index": "01",
            "title": "CodeTrail",
            "line1": "为 Coding Agent 提供带源码证据的",
            "line2": "代码理解、依赖追踪与改动影响分析。",
            "tags": ["TypeScript", "Static Graph", "Agent Tool"],
            "fallback_lang": "TypeScript",
            "fallback_updated": "2026-11",
        },
        {
            "slug": "terse",
            "repo": "Terse",
            "index": "02",
            "title": "Terse",
            "line1": "减少 AI Agent 开发中的重复样板，",
            "line2": "提供可复用抽象、共享组件与 DRY 模式。",
            "tags": ["JavaScript", "TypeScript", "DRY Patterns"],
            "fallback_lang": "JavaScript",
            "fallback_updated": "2026-11",
        },
        {
            "slug": "hygieia",
            "repo": "Hygieia",
            "index": "03",
            "title": "Hygieia / 观己",
            "line1": "围绕健康、每日任务、饮食与工作计划",
            "line2": "构建的个人数据中心与日常工作台。",
            "tags": ["JavaScript", "TypeScript", "Python"],
            "fallback_lang": "JavaScript",
            "fallback_updated": "2026-10",
        },
        {
            "slug": "web-preview",
            "repo": "web-preview-scaling",
            "index": "04",
            "title": "web-preview-scaling",
            "line1": "针对 CSS 视口、字号、断点与溢出的",
            "line2": "浏览器渲染诊断与自动化回归测试套件。",
            "tags": ["JavaScript", "CSS Diagnostics", "Tests"],
            "fallback_lang": "JavaScript",
            "fallback_updated": "2026-11",
        },
    ],
    "action_buttons": [
        {"slug": "x", "prefix": "X://", "label": "@CyrusTangcyrus", "width": 208},
        {"slug": "gmail", "prefix": "MAIL://", "label": "jinyangtang33@gmail.com", "width": 284},
        {"slug": "repos", "prefix": "GIT://", "label": "ALL REPOSITORIES", "width": 224},
    ],
    "fallback_stats": {
        "public_repos": 6,
        "total_stars": 0,
        "contributions_year": 174,
        "followers": 34,
        "total_bytes": 2860000,
        "top_languages": [
            ("JavaScript", 52.2),
            ("TypeScript", 35.7),
            ("CSS", 5.3),
            ("Python+", 6.8),
        ],
        "repo_meta": {},
    },
    # Signature default palette: "solar-eclipse"
    # Also available: "aurora-sun", "vermilion-sun", "emerald", "cyan", "amber", "violet"
    "accent_preset": "solar-eclipse",
}

ACCENT_PRESETS: dict[str, dict[str, dict[str, str]]] = {
    "solar-eclipse": {
        "dark": {
            "bg": "#080a0f",
            "bg2": "#0e131e",
            "chrome": "#111622",
            "panel": "#0f141f",
            "panel_border": "#242c3d",
            "border": "#283246",
            "text": "#f8fafc",
            "text_muted": "#94a3b8",
            "text_dim": "#64748b",
            "grid_dot": "#212b3d",
            "chip_bg": "#151c2b",
            "chip_border": "#2a354b",
            "status_bar": "#0c1018",
            "pill_text": "#160c02",
            "accent": "#ffb830",
            "accent2": "#ff6b35",
            "accent3": "#38bdf8",
            "accent_soft": "rgba(255, 184, 48, 0.13)",
            "accent_border": "rgba(255, 184, 48, 0.38)",
        },
        "light": {
            "bg": "#faf9f5",
            "bg2": "#f3efe5",
            "chrome": "#eee9dc",
            "panel": "#ffffff",
            "panel_border": "#e2dacb",
            "border": "#d6cdbb",
            "text": "#111318",
            "text_muted": "#575b68",
            "text_dim": "#767a87",
            "grid_dot": "#d5ccb9",
            "chip_bg": "#f5f1e7",
            "chip_border": "#dcd3c1",
            "status_bar": "#ebe5d7",
            "pill_text": "#ffffff",
            "accent": "#d97706",
            "accent2": "#ea580c",
            "accent3": "#0284c7",
            "accent_soft": "rgba(217, 119, 6, 0.10)",
            "accent_border": "rgba(217, 119, 6, 0.32)",
        },
    },
    "aurora-sun": {
        "dark": {
            "accent": "#fbbf24",
            "accent2": "#00f5a0",
            "accent3": "#b59aff",
            "accent_soft": "rgba(251, 191, 36, 0.14)",
            "accent_border": "rgba(251, 191, 36, 0.38)",
            "pill_text": "#140c02",
        },
        "light": {
            "accent": "#d97706",
            "accent2": "#059669",
            "accent3": "#7c3aed",
            "accent_soft": "rgba(217, 119, 6, 0.10)",
            "accent_border": "rgba(217, 119, 6, 0.30)",
            "pill_text": "#ffffff",
        },
    },
    "vermilion-sun": {
        "dark": {
            "bg": "#0c0a0b",
            "bg2": "#151113",
            "chrome": "#191416",
            "panel": "#141012",
            "panel_border": "#30262a",
            "border": "#382c31",
            "accent": "#f04438",
            "accent2": "#f4b942",
            "accent3": "#fb923c",
            "accent_soft": "rgba(240, 68, 56, 0.15)",
            "accent_border": "rgba(240, 68, 56, 0.38)",
            "pill_text": "#ffffff",
        },
        "light": {
            "bg": "#faf7f2",
            "bg2": "#f2ece2",
            "chrome": "#ece4d8",
            "panel": "#ffffff",
            "panel_border": "#e4dbd0",
            "border": "#d6cabd",
            "accent": "#dc2626",
            "accent2": "#ca8a04",
            "accent3": "#ea580c",
            "accent_soft": "rgba(220, 38, 38, 0.10)",
            "accent_border": "rgba(220, 38, 38, 0.30)",
            "pill_text": "#ffffff",
        },
    },
    "emerald": {
        "dark": {
            "accent": "#00f5a0",
            "accent2": "#38bdf8",
            "accent3": "#b59aff",
            "accent_soft": "rgba(0, 245, 160, 0.14)",
            "accent_border": "rgba(0, 245, 160, 0.36)",
        },
        "light": {
            "accent": "#059669",
            "accent2": "#0284c7",
            "accent3": "#7c3aed",
            "accent_soft": "rgba(5, 150, 105, 0.10)",
            "accent_border": "rgba(5, 150, 105, 0.30)",
        },
    },
    "cyan": {
        "dark": {
            "accent": "#38bdf8",
            "accent2": "#00f5a0",
            "accent3": "#b59aff",
            "accent_soft": "rgba(56, 189, 248, 0.14)",
            "accent_border": "rgba(56, 189, 248, 0.36)",
        },
        "light": {
            "accent": "#0284c7",
            "accent2": "#0d9488",
            "accent3": "#7c3aed",
            "accent_soft": "rgba(2, 132, 199, 0.10)",
            "accent_border": "rgba(2, 132, 199, 0.30)",
        },
    },
    "amber": {
        "dark": {
            "accent": "#fbbf24",
            "accent2": "#fb7185",
            "accent3": "#38bdf8",
            "accent_soft": "rgba(251, 191, 36, 0.14)",
            "accent_border": "rgba(251, 191, 36, 0.36)",
            "pill_text": "#160c02",
        },
        "light": {
            "accent": "#d97706",
            "accent2": "#e11d48",
            "accent3": "#0284c7",
            "accent_soft": "rgba(217, 119, 6, 0.10)",
            "accent_border": "rgba(217, 119, 6, 0.30)",
        },
    },
    "violet": {
        "dark": {
            "accent": "#b59aff",
            "accent2": "#38bdf8",
            "accent3": "#00f5a0",
            "accent_soft": "rgba(181, 154, 255, 0.16)",
            "accent_border": "rgba(181, 154, 255, 0.38)",
        },
        "light": {
            "accent": "#7c3aed",
            "accent2": "#0284c7",
            "accent3": "#059669",
            "accent_soft": "rgba(124, 58, 237, 0.10)",
            "accent_border": "rgba(124, 58, 237, 0.30)",
        },
    },
}

THEMES: dict[str, dict[str, str]] = {
    "dark": {
        "bg": "#0b1017",
        "bg2": "#101824",
        "chrome": "#141d29",
        "panel": "#111924",
        "panel_border": "#223044",
        "border": "#243247",
        "text": "#e6edf3",
        "text_muted": "#8b9ab0",
        "text_dim": "#5c6d84",
        "grid_dot": "#1e2c3f",
        "chip_bg": "#172231",
        "chip_border": "#283952",
        "status_bar": "#0f1722",
        "pill_text": "#06140f",
        "scanline_opacity": "0.05",
    },
    "light": {
        "bg": "#f8fafc",
        "bg2": "#f1f5f9",
        "chrome": "#e8eef5",
        "panel": "#ffffff",
        "panel_border": "#d6e0ec",
        "border": "#cbd5e1",
        "text": "#0f172a",
        "text_muted": "#475569",
        "text_dim": "#64748b",
        "grid_dot": "#cbd5e1",
        "chip_bg": "#f1f5f9",
        "chip_border": "#cbd5e1",
        "status_bar": "#e2e8f0",
        "pill_text": "#ffffff",
        "scanline_opacity": "0.025",
    },
}

LANG_COLORS: dict[str, str] = {
    "JavaScript": "#f1e05a",
    "TypeScript": "#3178c6",
    "Python": "#3572A5",
    "Python+": "#3572A5",
    "Vue": "#41B883",
    "CSS": "#7c5cbf",
    "HTML": "#e34c26",
    "Shell": "#89e051",
    "Go": "#00ADD8",
    "Rust": "#DEA584",
    "Other": "#64748b",
}

FONT_MONO = (
    "'JetBrains Mono', 'Cascadia Code', 'Fira Code', 'SFMono-Regular', "
    "Consolas, 'Liberation Mono', Menlo, monospace"
)
FONT_UI = (
    "'JetBrains Mono', 'SFMono-Regular', Consolas, 'PingFang SC', "
    "'Microsoft YaHei', 'Noto Sans SC', sans-serif"
)


def esc(text: Any) -> str:
    return html.escape(str(text), quote=True)


def get_palette(mode: str, accent_preset: str) -> dict[str, str]:
    preset = ACCENT_PRESETS.get(accent_preset, ACCENT_PRESETS["solar-eclipse"])
    merged = dict(THEMES[mode])
    merged.update(preset[mode])
    return merged


def format_bytes(num_bytes: int) -> str:
    if num_bytes >= 1_000_000:
        return f"{num_bytes / 1_000_000:.1f} MB"
    if num_bytes >= 1_000:
        return f"{num_bytes / 1_000:.0f} KB"
    return f"{num_bytes} B"


def measure_text_px(text: str, ascii_w: float = 8.45, cjk_w: float = 14.5) -> int:
    return int(round(sum(cjk_w if ord(ch) > 127 else ascii_w for ch in text)))


def circle_intersections(
    x0: float, y0: float, r0: float, x1: float, y1: float, r1: float
) -> tuple[tuple[float, float], tuple[float, float]]:
    dx, dy = x1 - x0, y1 - y0
    d = math.hypot(dx, dy)
    a = (r0 * r0 - r1 * r1 + d * d) / (2.0 * d)
    h = math.sqrt(max(0.0, r0 * r0 - a * a))
    xm = x0 + a * dx / d
    ym = y0 + a * dy / d
    rx = -dy * (h / d)
    ry = dx * (h / d)
    return (xm + rx, ym + ry), (xm - rx, ym - ry)


def star4_path(cx: float, cy: float, r_outer: float, r_inner: float) -> str:
    pts = [
        (cx, cy - r_outer),
        (cx + r_inner, cy - r_inner),
        (cx + r_outer, cy),
        (cx + r_inner, cy + r_inner),
        (cx, cy + r_outer),
        (cx - r_inner, cy + r_inner),
        (cx - r_outer, cy),
        (cx - r_inner, cy - r_inner),
    ]
    return " ".join(
        [f"M {pts[0][0]:.2f} {pts[0][1]:.2f}"] + [f"L {x:.2f} {y:.2f}" for x, y in pts[1:]] + ["Z"]
    )


def build_solar_c_geometry() -> tuple[str, str, str]:
    """Return exact SVG path strings (crescent, main diamond flare, mini flare) on 140x140 space."""
    (ix1, iy1), (ix2, iy2) = circle_intersections(66, 70, 44, 84, 70, 36)
    p_top, p_bot = (ix1, iy1), (ix2, iy2)
    if p_top[1] > p_bot[1]:
        p_top, p_bot = p_bot, p_top
    crescent_d = (
        f"M {p_top[0]:.2f} {p_top[1]:.2f} "
        f"A 44 44 0 1 0 {p_bot[0]:.2f} {p_bot[1]:.2f} "
        f"A 36 36 0 1 1 {p_top[0]:.2f} {p_top[1]:.2f} Z"
    )
    flare_d = star4_path(93.0, 35.5, 17.5, 3.6)
    mini_flare_d = star4_path(112.0, 52.0, 5.8, 1.3)
    return crescent_d, flare_d, mini_flare_d


def fetch_github_stats(username: str, token: str | None) -> dict[str, Any]:
    stats = dict(PROFILE_CONFIG["fallback_stats"])
    stats["repo_meta"] = {}
    headers = {
        "User-Agent": f"{username}-solar-terminal-profile",
        "Accept": "application/vnd.github+json",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    if token:
        gql_query = {
            "query": """
            query($login: String!) {
              user(login: $login) {
                followers { totalCount }
                repositories(first: 30, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, orderBy: {field: UPDATED_AT, direction: DESC}) {
                  totalCount
                  nodes {
                    name
                    stargazerCount
                    forkCount
                    updatedAt
                    primaryLanguage { name }
                    languages(first: 8, orderBy: {field: SIZE, direction: DESC}) {
                      edges { size node { name } }
                    }
                  }
                }
                contributionsCollection {
                  contributionCalendar { totalContributions }
                }
              }
            }
            """,
            "variables": {"login": username},
        }
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=json.dumps(gql_query).encode("utf-8"),
            headers={**headers, "Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        user = payload.get("data", {}).get("user")
        if not user:
            raise ValueError(f"GraphQL returned no user data: {payload.get('errors')}")

        stats["followers"] = int(user["followers"]["totalCount"])
        repos_block = user["repositories"]
        stats["public_repos"] = int(repos_block["totalCount"])
        stats["contributions_year"] = int(
            user["contributionsCollection"]["contributionCalendar"]["totalContributions"]
        )

        total_stars = 0
        lang_totals: dict[str, int] = {}
        repo_meta: dict[str, dict[str, Any]] = {}
        for node in repos_block.get("nodes", []):
            total_stars += int(node.get("stargazerCount", 0))
            updated_raw = str(node.get("updatedAt") or "")
            primary = (node.get("primaryLanguage") or {}).get("name")
            repo_meta[node["name"]] = {
                "stars": int(node.get("stargazerCount", 0)),
                "forks": int(node.get("forkCount", 0)),
                "lang": primary or "Docs",
                "updated": updated_raw[:7] if len(updated_raw) >= 7 else "",
            }
            for edge in (node.get("languages") or {}).get("edges", []):
                lname = edge["node"]["name"]
                lang_totals[lname] = lang_totals.get(lname, 0) + int(edge["size"])

        stats["total_stars"] = total_stars
        stats["repo_meta"] = repo_meta
        total_bytes = sum(lang_totals.values())
        if total_bytes > 0:
            stats["total_bytes"] = total_bytes
            sorted_langs = sorted(lang_totals.items(), key=lambda kv: kv[1], reverse=True)
            top3 = sorted_langs[:3]
            rest = sorted_langs[3:]
            result = [(k, round(v * 100.0 / total_bytes, 1)) for k, v in top3]
            if rest:
                rest_bytes = sum(v for _, v in rest)
                rest_pct = round(rest_bytes * 100.0 / total_bytes, 1)
                if rest_pct > 0:
                    rest_label = "Python+" if any(k == "Python" for k, _ in rest) else "Other"
                    result.append((rest_label, rest_pct))
            stats["top_languages"] = result
        return stats

    def api_get(url: str) -> Any:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))

    user_data = api_get(f"https://api.github.com/users/{username}")
    stats["public_repos"] = int(user_data.get("public_repos", stats["public_repos"]))
    stats["followers"] = int(user_data.get("followers", stats["followers"]))
    return stats


def render_hero_svg(mode: str, config: dict[str, Any]) -> str:
    c = get_palette(mode, config["accent_preset"])
    username = esc(config["username"])
    display_name = esc(config["display_name"])
    alias = esc(config["alias"])
    badge = esc(config["badge"])
    subtitle = esc(config["subtitle"])
    status_text = esc(config["status_text"])
    slogans = [str(s) for s in config["slogans"][:3]]
    while len(slogans) < 3:
        slogans.append(slogans[-1])

    crescent_d, flare_d, mini_flare_d = build_solar_c_geometry()

    total_dur = 18.0
    text_x = 64
    max_w = 548
    clip_defs: list[str] = []
    slogan_nodes: list[str] = []
    cursor_x_vals: list[str] = []
    cursor_key_times: list[str] = []

    for idx, line in enumerate(slogans):
        width = min(max_w, max(120, measure_text_px(line) + 8))
        t0 = idx * 6.0 / total_dur
        t_type_end = (idx * 6.0 + 2.3) / total_dur
        t_hold_end = (idx * 6.0 + 4.9) / total_dur
        t_erase_end = (idx * 6.0 + 5.75) / total_dur
        t_next = ((idx + 1) * 6.0 - 0.02) / total_dur

        w_vals = f"0;0;{width};{width};0;0"
        w_times = (
            f"0;{t0:.4f};{t_type_end:.4f};{t_hold_end:.4f};{t_erase_end:.4f};1"
            if idx > 0
            else f"0;0.0050;{t_type_end:.4f};{t_hold_end:.4f};{t_erase_end:.4f};1"
        )
        clip_defs.append(
            f"""
    <clipPath id="typeClip{idx}">
      <rect x="{text_x}" y="158" width="0" height="32">
        <animate attributeName="width" values="{w_vals}" keyTimes="{w_times}" dur="{total_dur:.1f}s" repeatCount="indefinite" />
      </rect>
    </clipPath>"""
        )

        op_vals = "0;0;1;1;0;0"
        op_times = (
            f"0;{max(0.0, t0 - 0.002):.4f};{t0:.4f};{t_erase_end:.4f};{min(1.0, t_next):.4f};1"
            if idx > 0
            else f"0;0.0001;0.0020;{t_erase_end:.4f};{t_next:.4f};1"
        )
        slogan_nodes.append(
            f"""
  <g clip-path="url(#typeClip{idx})" opacity="0">
    <animate attributeName="opacity" values="{op_vals}" keyTimes="{op_times}" dur="{total_dur:.1f}s" repeatCount="indefinite" />
    <text x="{text_x}" y="179" font-family="{FONT_MONO}" font-size="14" fill="{c['text']}">{esc(line)}</text>
  </g>"""
        )

        cursor_key_times.extend(
            ["0" if idx == 0 else f"{t0:.4f}", f"{t_type_end:.4f}", f"{t_hold_end:.4f}", f"{t_erase_end:.4f}"]
        )
        cursor_x_vals.extend([str(text_x), str(text_x + width + 2), str(text_x + width + 2), str(text_x)])

    cursor_key_times.append("1")
    cursor_x_vals.append(str(text_x))

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="850" height="278" viewBox="0 0 850 278" fill="none" role="img" aria-label="{username} Solar-C Geek Terminal Banner">
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="850" y2="278" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{c['bg']}" />
      <stop offset="100%" stop-color="{c['bg2']}" />
    </linearGradient>
    <linearGradient id="titleGrad" x1="34" y1="88" x2="460" y2="128" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{c['accent']}" />
      <stop offset="56%" stop-color="{c['accent2']}" />
      <stop offset="100%" stop-color="{c['accent3']}" />
    </linearGradient>
    <linearGradient id="solarSun" x1="22" y1="26" x2="100" y2="114" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{c['accent']}" />
      <stop offset="56%" stop-color="{c['accent2']}" />
      <stop offset="100%" stop-color="{c['accent3']}" />
    </linearGradient>
    <linearGradient id="solarOrbit" x1="14" y1="98" x2="126" y2="42" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{c['accent3']}" stop-opacity="0.18" />
      <stop offset="50%" stop-color="{c['accent']}" stop-opacity="0.82" />
      <stop offset="100%" stop-color="{c['accent2']}" stop-opacity="0.22" />
    </linearGradient>
    <linearGradient id="scanGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{c['accent']}" stop-opacity="0" />
      <stop offset="50%" stop-color="{c['accent']}" stop-opacity="0.14" />
      <stop offset="100%" stop-color="{c['accent']}" stop-opacity="0" />
    </linearGradient>
    <radialGradient id="coronaGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{c['accent']}" stop-opacity="0.26" />
      <stop offset="52%" stop-color="{c['accent2']}" stop-opacity="0.09" />
      <stop offset="100%" stop-color="{c['accent']}" stop-opacity="0" />
    </radialGradient>
    <pattern id="dotGrid" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="{c['grid_dot']}" opacity="0.65" />
    </pattern>
    <pattern id="scanlines" width="4" height="4" patternUnits="userSpaceOnUse">
      <rect width="4" height="1" fill="#000000" opacity="{c['scanline_opacity']}" />
    </pattern>
    <clipPath id="frameClip">
      <rect x="1" y="1" width="848" height="276" rx="14" />
    </clipPath>
    {''.join(clip_defs)}
  </defs>

  <style>
    @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0.12; }} }}
    @keyframes pulse {{ 0%, 100% {{ opacity: 1; transform: scale(1); }} 50% {{ opacity: 0.55; transform: scale(0.86); }} }}
    @keyframes slowSpin {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    @keyframes starShimmer {{ 0%, 100% {{ opacity: 1; transform: scale(1) rotate(0deg); }} 50% {{ opacity: 0.78; transform: scale(0.88) rotate(10deg); }} }}
    @keyframes beamMove {{ 0% {{ transform: translateX(-180px); }} 100% {{ transform: translateX(920px); }} }}
    .cursor-blink {{ animation: blink 0.9s infinite; }}
    .dot-pulse {{ transform-box: fill-box; transform-origin: center; animation: pulse 2.4s ease-in-out infinite; }}
    .ring-cw {{ transform-box: fill-box; transform-origin: center; animation: slowSpin 36s linear infinite; }}
    .star-shimmer {{ transform-box: fill-box; transform-origin: center; animation: starShimmer 3.4s ease-in-out infinite; }}
    .beam {{ animation: beamMove 10s linear infinite; }}
  </style>

  <g clip-path="url(#frameClip)">
    <rect width="850" height="278" fill="url(#bgGrad)" />
    <rect width="850" height="278" fill="url(#dotGrid)" />
    <circle cx="732" cy="142" r="126" fill="url(#coronaGlow)" />
    <rect class="beam" x="0" y="38" width="140" height="206" fill="url(#scanGrad)" />

    <!-- Top Terminal Window Chrome -->
    <rect x="0" y="0" width="850" height="38" fill="{c['chrome']}" />
    <line x1="0" y1="38" x2="850" y2="38" stroke="{c['border']}" stroke-width="1" />
    <circle cx="22" cy="19" r="6" fill="#ff5f56" />
    <circle cx="42" cy="19" r="6" fill="#ffbd2e" />
    <circle cx="62" cy="19" r="6" fill="#27c93f" />
    <text x="425" y="23" text-anchor="middle" font-family="{FONT_MONO}" font-size="12" fill="{c['text_muted']}">{username}@solar — zsh — SOLAR-C EDITION</text>

    <!-- Live Status Pill -->
    <rect x="690" y="8" width="144" height="22" rx="11" fill="{c['accent_soft']}" stroke="{c['accent_border']}" stroke-width="1" />
    <circle class="dot-pulse" cx="705" cy="19" r="4" fill="{c['accent']}" />
    <text x="717" y="23" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{c['accent']}">{status_text}</text>

    <!-- Terminal Boot Command -->
    <text x="34" y="68" font-family="{FONT_MONO}" font-size="13" fill="{c['accent']}">➜</text>
    <text x="52" y="68" font-family="{FONT_MONO}" font-size="13" fill="{c['accent3']}">~</text>
    <text x="70" y="68" font-family="{FONT_MONO}" font-size="13" fill="{c['text_muted']}">./cyrus.sh --origin "persian:sun" --mode build</text>

    <!-- Main Identity Title -->
    <text x="34" y="119" font-family="{FONT_MONO}" font-size="38" font-weight="800" letter-spacing="2" fill="url(#titleGrad)">{display_name}</text>
    <text x="292" y="115" font-family="{FONT_MONO}" font-size="15" font-weight="600" fill="{c['text_muted']}">// {alias}</text>

    <!-- Solar Role Tag -->
    <rect x="34" y="131" width="220" height="22" rx="5" fill="{c['chip_bg']}" stroke="{c['accent_border']}" stroke-width="1" />
    <text x="46" y="146" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{c['accent']}">[ ☀ {badge} ]</text>
    <text x="266" y="146" font-family="{FONT_MONO}" font-size="12" fill="{c['text_muted']}">{subtitle}</text>

    <!-- Animated Typewriter Command Row -->
    <rect x="34" y="158" width="594" height="32" rx="6" fill="{c['panel']}" stroke="{c['panel_border']}" stroke-width="1" />
    <text x="46" y="179" font-family="{FONT_MONO}" font-size="14" font-weight="700" fill="{c['accent']}">&gt;</text>

    {''.join(slogan_nodes)}

    <rect class="cursor-blink" x="{text_x}" y="166" width="8" height="16" rx="1.5" fill="{c['accent']}">
      <animate attributeName="x" values="{';'.join(cursor_x_vals)}" keyTimes="{';'.join(cursor_key_times)}" dur="{total_dur:.1f}s" repeatCount="indefinite" />
    </rect>

    <!-- Quick Spec Strip -->
    <text x="34" y="218" font-family="{FONT_MONO}" font-size="12" fill="{c['text_dim']}">STACK:</text>
    <text x="86" y="218" font-family="{FONT_MONO}" font-size="12" fill="{c['text']}">TypeScript · JavaScript · Python · Vue 3 · FastAPI · AI Agents</text>

    <!-- Right-side Signature Animated SOLAR-C Eclipse Totem -->
    <g transform="translate(656, 66) scale(1.09)">
      <!-- Outer precision solar telemetry degree ring -->
      <circle class="ring-cw" cx="70" cy="70" r="64" stroke="{c['accent_border']}" stroke-width="1" stroke-dasharray="6 6 2 6" />
      <!-- Woven Brocade Orbital Light Threads -->
      <ellipse cx="70" cy="70" rx="58" ry="19" transform="rotate(-28 70 70)" stroke="url(#solarOrbit)" stroke-width="1.6" />
      <ellipse cx="70" cy="70" rx="53" ry="15" transform="rotate(20 70 70)" stroke="{c['accent3']}" stroke-opacity="0.32" stroke-width="1.2" stroke-dasharray="5 5" />
      <!-- Sculptural Solar Eclipse Crescent forming unmistakable C -->
      <path d="{crescent_d}" fill="url(#solarSun)" />
      <!-- Delicate inner filament along crescent spine -->
      <path d="M 52 38 A 34 34 0 0 0 52 102" stroke="{c['bg']}" stroke-opacity="0.45" stroke-width="1.8" stroke-linecap="round" />
      <!-- Dawn Diamond Ring Star Flare -->
      <g class="star-shimmer">
        <path d="{flare_d}" fill="{c['accent']}" />
        <circle cx="93.0" cy="35.5" r="3.6" fill="{c['bg']}" />
        <circle cx="93.0" cy="35.5" r="1.9" fill="{c['accent']}" />
      </g>
      <path class="dot-pulse" d="{mini_flare_d}" fill="{c['accent2']}" opacity="0.92" />
    </g>

    <!-- Tmux / Powerline Bottom Status Bar -->
    <rect x="0" y="244" width="850" height="34" fill="{c['status_bar']}" />
    <line x1="0" y1="244" x2="850" y2="244" stroke="{c['border']}" stroke-width="1" />
    <polygon points="0,244 92,244 104,261 92,278 0,278" fill="{c['accent']}" />
    <text x="14" y="265" font-family="{FONT_MONO}" font-size="12" font-weight="800" fill="{c['pill_text']}">☀ SOLAR</text>
    <polygon points="100,244 190,244 202,261 190,278 100,278 112,261" fill="{c['chip_bg']}" />
    <text x="122" y="265" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{c['accent3']}">⎇ main</text>
    <text x="218" y="265" font-family="{FONT_MONO}" font-size="12" fill="{c['text_muted']}">~/github/{username}/README.md</text>
    <text x="832" y="265" text-anchor="end" font-family="{FONT_MONO}" font-size="12" fill="{c['text_muted']}">SOLAR-C  │  UTF-8  │  <tspan fill="{c['accent']}" font-weight="700">✓ READY</tspan></text>

    <rect width="850" height="278" fill="url(#scanlines)" />
  </g>
  <rect x="1" y="1" width="848" height="276" rx="14" stroke="{c['border']}" stroke-width="1.5" />
</svg>
"""


def render_neofetch_svg(mode: str, config: dict[str, Any], stats: dict[str, Any], synced_at: str) -> str:
    c = get_palette(mode, config["accent_preset"])
    username = esc(config["username"])
    alias = esc(config["alias"])

    rows_svg: list[str] = []
    y = 104
    for key, val in config["neofetch_rows"]:
        rows_svg.append(
            f'<text x="316" y="{y}" font-family="{FONT_MONO}" font-size="13" font-weight="700" fill="{c["accent"]}">{esc(key)}</text>'
            f'<text x="404" y="{y}" font-family="{FONT_MONO}" font-size="13" fill="{c["text_dim"]}">:</text>'
            f'<text x="420" y="{y}" font-family="{FONT_MONO}" font-size="13" fill="{c["text"]}">{esc(val)}</text>'
        )
        y += 23

    fourth_label = "STARS" if stats.get("total_stars", 0) > 0 else "CODEBASE"
    fourth_val = (
        str(stats["total_stars"])
        if stats.get("total_stars", 0) > 0
        else format_bytes(int(stats.get("total_bytes", 0)))
    )

    metrics = [
        ("PUBLIC REPOS", str(stats["public_repos"]), c["accent"]),
        ("CONTRIB / 1Y", str(stats["contributions_year"]), c["accent2"]),
        ("FOLLOWERS", str(stats["followers"]), c["accent3"]),
        (fourth_label, fourth_val, c["accent"]),
    ]
    metric_cards: list[str] = []
    card_w = 118
    gap = 12
    start_x = 316
    for i, (label, value, color) in enumerate(metrics):
        cx = start_x + i * (card_w + gap)
        metric_cards.append(
            f"""
    <rect x="{cx}" y="226" width="{card_w}" height="52" rx="8" fill="{c['panel']}" stroke="{c['panel_border']}" stroke-width="1" />
    <text x="{cx + 12}" y="244" font-family="{FONT_MONO}" font-size="12" fill="{c['text_dim']}">{esc(label)}</text>
    <text x="{cx + 12}" y="268" font-family="{FONT_MONO}" font-size="18" font-weight="800" fill="{color}">{esc(value)}</text>"""
        )

    top_langs: list[tuple[str, float]] = list(stats["top_languages"])[:4]
    total_pct = sum(p for _, p in top_langs) or 100.0
    bar_x = 316
    bar_y = 298
    bar_total_w = 508
    bar_segments: list[str] = []
    legend_items: list[str] = []
    cur_x = float(bar_x)
    fallback_colors = [c["accent"], c["accent2"], c["accent3"], "#f59e0b"]

    for i, (lang, pct) in enumerate(top_langs):
        seg_w = max(8.0, (pct / total_pct) * bar_total_w)
        if i == len(top_langs) - 1:
            seg_w = max(8.0, (bar_x + bar_total_w) - cur_x)
        color = LANG_COLORS.get(lang, fallback_colors[i % len(fallback_colors)])
        bar_segments.append(
            f'<rect x="{cur_x:.1f}" y="{bar_y}" width="{seg_w:.1f}" height="10" fill="{color}" />'
        )
        cur_x += seg_w
        lx = bar_x + i * 128
        short_lang = lang if len(lang) <= 10 else f"{lang[:9]}."
        legend_items.append(
            f'<circle cx="{lx + 5}" cy="326" r="4.5" fill="{color}" />'
            f'<text x="{lx + 15}" y="330" font-family="{FONT_MONO}" font-size="12" fill="{c["text_muted"]}">{esc(short_lang)} {pct:.0f}%</text>'
        )

    ansi_colors = ["#1f2937", "#ef4444", c["accent"], c["accent2"], c["accent3"], "#a78bfa", "#06b6d4", "#e2e8f0"]
    swatches = "".join(
        f'<rect x="{44 + i * 28}" y="294" width="22" height="14" rx="3" fill="{col}" />'
        for i, col in enumerate(ansi_colors)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="850" height="360" viewBox="0 0 850 360" fill="none" role="img" aria-label="{username} Neofetch Developer Telemetry">
  <defs>
    <linearGradient id="nfBg" x1="0" y1="0" x2="850" y2="360" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{c['bg']}" />
      <stop offset="100%" stop-color="{c['bg2']}" />
    </linearGradient>
    <linearGradient id="cubeScan" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{c['accent']}" stop-opacity="0" />
      <stop offset="50%" stop-color="{c['accent']}" stop-opacity="0.28" />
      <stop offset="100%" stop-color="{c['accent']}" stop-opacity="0" />
    </linearGradient>
    <clipPath id="nfFrame"><rect x="1" y="1" width="848" height="358" rx="14" /></clipPath>
    <clipPath id="langBarClip"><rect x="{bar_x}" y="{bar_y}" width="{bar_total_w}" height="10" rx="5" /></clipPath>
    <clipPath id="emblemClip"><rect x="34" y="64" width="244" height="214" rx="10" /></clipPath>
  </defs>

  <style>
    @keyframes scanVertical {{ 0% {{ transform: translateY(-40px); }} 100% {{ transform: translateY(230px); }} }}
    @keyframes nodeGlow {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    .vscan {{ animation: scanVertical 4.8s ease-in-out infinite; }}
    .glow1 {{ animation: nodeGlow 2.4s ease-in-out infinite; }}
    .glow2 {{ animation: nodeGlow 2.4s ease-in-out 0.8s infinite; }}
    .glow3 {{ animation: nodeGlow 2.4s ease-in-out 1.6s infinite; }}
  </style>

  <g clip-path="url(#nfFrame)">
    <rect width="850" height="360" fill="url(#nfBg)" />
    <rect x="0" y="0" width="850" height="38" fill="{c['chrome']}" />
    <line x1="0" y1="38" x2="850" y2="38" stroke="{c['border']}" stroke-width="1" />
    <circle cx="22" cy="19" r="6" fill="#ff5f56" />
    <circle cx="42" cy="19" r="6" fill="#ffbd2e" />
    <circle cx="62" cy="19" r="6" fill="#27c93f" />
    <text x="86" y="23" font-family="{FONT_MONO}" font-size="12" fill="{c['accent']}">➜</text>
    <text x="104" y="23" font-family="{FONT_MONO}" font-size="12" fill="{c['text_muted']}">neofetch --user {username} --live</text>
    <text x="826" y="23" text-anchor="end" font-family="{FONT_MONO}" font-size="12" fill="{c['text_dim']}">SYNC: {esc(synced_at)}</text>

    <g clip-path="url(#emblemClip)">
      <rect x="34" y="64" width="244" height="214" rx="10" fill="{c['panel']}" stroke="{c['panel_border']}" stroke-width="1" />
      <text x="48" y="84" font-family="{FONT_MONO}" font-size="12" fill="{c['text_dim']}">┌─ SYS://CYRUS</text>
      <text x="264" y="84" text-anchor="end" font-family="{FONT_MONO}" font-size="12" fill="{c['accent']}">☀ 2.6</text>

      <g transform="translate(156, 168)">
        <polygon points="0,-60 52,-30 52,30 0,60 -52,30 -52,-30" fill="none" stroke="{c['accent']}" stroke-width="2" />
        <line x1="0" y1="-60" x2="0" y2="0" stroke="{c['accent2']}" stroke-width="1.5" stroke-dasharray="4 3" />
        <line x1="0" y1="0" x2="52" y2="30" stroke="{c['accent2']}" stroke-width="1.5" stroke-dasharray="4 3" />
        <line x1="0" y1="0" x2="-52" y2="30" stroke="{c['accent2']}" stroke-width="1.5" stroke-dasharray="4 3" />
        <polygon points="0,-60 52,-30 0,0 -52,-30" fill="{c['accent']}" fill-opacity="0.10" />
        <polygon points="0,-24 21,-12 21,12 0,24 -21,12 -21,-12" fill="{c['bg']}" stroke="{c['accent3']}" stroke-width="1.8" />
        <text x="0" y="5" text-anchor="middle" font-family="{FONT_MONO}" font-size="14" font-weight="800" fill="{c['text']}">CYR</text>
        <circle class="glow1" cx="0" cy="-60" r="3.5" fill="{c['accent']}" />
        <circle class="glow2" cx="52" cy="30" r="3.5" fill="{c['accent2']}" />
        <circle class="glow3" cx="-52" cy="30" r="3.5" fill="{c['accent3']}" />
      </g>

      <text x="156" y="258" text-anchor="middle" font-family="{FONT_MONO}" font-size="12" fill="{c['text_muted']}">NODE: SOLAR-AGENT-01</text>
      <rect class="vscan" x="34" y="64" width="244" height="36" fill="url(#cubeScan)" />
    </g>

    {swatches}
    <text x="156" y="330" text-anchor="middle" font-family="{FONT_MONO}" font-size="12" fill="{c['text_dim']}">SOLAR TERMINAL PALETTE</text>

    <text x="316" y="72" font-family="{FONT_MONO}" font-size="16" font-weight="800" fill="{c['accent']}">{username}<tspan fill="{c['text_muted']}" font-weight="400">@</tspan><tspan fill="{c['accent2']}">github</tspan><tspan fill="{c['text_dim']}" font-size="12" font-weight="400">  ({alias})</tspan></text>
    <line x1="316" y1="82" x2="824" y2="82" stroke="{c['border']}" stroke-width="1" stroke-dasharray="6 4" />

    {''.join(rows_svg)}
    {''.join(metric_cards)}

    <rect x="{bar_x}" y="{bar_y}" width="{bar_total_w}" height="10" rx="5" fill="{c['chip_bg']}" />
    <g clip-path="url(#langBarClip)">{''.join(bar_segments)}</g>
    {''.join(legend_items)}
  </g>

  <rect x="1" y="1" width="848" height="358" rx="14" stroke="{c['border']}" stroke-width="1.5" />
</svg>
"""


def render_stack_svg(mode: str, config: dict[str, Any]) -> str:
    c = get_palette(mode, config["accent_preset"])
    panels = config["stack_panels"][:4]
    accents = [c["accent"], c["accent2"], c["accent3"], c["accent"]]

    cards_svg: list[str] = []
    positions = [(28, 58), (436, 58), (28, 198), (436, 198)]
    card_w = 386
    card_h = 126

    for idx, panel in enumerate(panels):
        px, py = positions[idx]
        col = accents[idx]
        pills: list[str] = []
        for s_idx, item in enumerate(panel["items"][:6]):
            row = s_idx // 3
            col_idx = s_idx % 3
            sx = px + 16 + col_idx * 120
            sy = py + 42 + row * 26
            pills.append(
                f'<rect x="{sx}" y="{sy}" width="112" height="20" rx="4" fill="{c["chip_bg"]}" stroke="{c["chip_border"]}" stroke-width="1" />'
                f'<text x="{sx + 56}" y="{sy + 14}" text-anchor="middle" font-family="{FONT_MONO}" font-size="12" fill="{c["text"]}">{esc(item)}</text>'
            )

        cards_svg.append(
            f"""
    <g>
      <rect x="{px}" y="{py}" width="{card_w}" height="{card_h}" rx="10" fill="{c['panel']}" stroke="{c['panel_border']}" stroke-width="1" />
      <rect x="{px}" y="{py + 12}" width="3" height="20" rx="1.5" fill="{col}" />
      <text x="{px + 16}" y="{py + 26}" font-family="{FONT_MONO}" font-size="13" font-weight="800" fill="{c['text']}">{esc(panel['id'])} // {esc(panel['title'])}</text>
      <rect x="{px + card_w - 88}" y="{py + 11}" width="74" height="20" rx="10" fill="{c['accent_soft']}" stroke="{c['accent_border']}" stroke-width="1" />
      <text x="{px + card_w - 51}" y="{py + 25}" text-anchor="middle" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{col}">{esc(panel['status'])}</text>
      {''.join(pills)}
      <text x="{px + 16}" y="{py + 112}" font-family="{FONT_MONO}" font-size="12" fill="{c['text_dim']}">{esc(panel['cmd'])}</text>
    </g>"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="850" height="344" viewBox="0 0 850 344" fill="none" role="img" aria-label="Engineering Stack Matrix">
  <defs>
    <linearGradient id="stBg" x1="0" y1="0" x2="850" y2="344" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{c['bg']}" />
      <stop offset="100%" stop-color="{c['bg2']}" />
    </linearGradient>
    <clipPath id="stFrame"><rect x="1" y="1" width="848" height="342" rx="14" /></clipPath>
  </defs>
  <g clip-path="url(#stFrame)">
    <rect width="850" height="344" fill="url(#stBg)" />
    <rect x="0" y="0" width="850" height="38" fill="{c['chrome']}" />
    <line x1="0" y1="38" x2="850" y2="38" stroke="{c['border']}" stroke-width="1" />
    <circle cx="22" cy="19" r="6" fill="#ff5f56" />
    <circle cx="42" cy="19" r="6" fill="#ffbd2e" />
    <circle cx="62" cy="19" r="6" fill="#27c93f" />
    <text x="86" y="23" font-family="{FONT_MONO}" font-size="12" fill="{c['accent']}">➜</text>
    <text x="104" y="23" font-family="{FONT_MONO}" font-size="12" fill="{c['text_muted']}">tree -L 2 --status ./engineering-stack</text>
    <text x="826" y="23" text-anchor="end" font-family="{FONT_MONO}" font-size="12" fill="{c['accent']}">4 MODULES LOADED</text>
    {''.join(cards_svg)}
  </g>
  <rect x="1" y="1" width="848" height="342" rx="14" stroke="{c['border']}" stroke-width="1.5" />
</svg>
"""


def render_action_button_svg(mode: str, config: dict[str, Any], btn: dict[str, Any]) -> str:
    c = get_palette(mode, config["accent_preset"])
    w = int(btn["width"])
    h = 38
    prefix = esc(btn["prefix"])
    label = esc(btn["label"])
    prefix_x = 18
    label_x = prefix_x + len(btn["prefix"]) * 8 + 6
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="{prefix} {label}">
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="9" fill="{c['panel']}" stroke="{c['accent_border']}" stroke-width="1.2" />
  <rect x="1" y="9" width="3" height="20" rx="1.5" fill="{c['accent']}" />
  <text x="{prefix_x}" y="23" font-family="{FONT_MONO}" font-size="12" font-weight="700" fill="{c['accent']}">{prefix}</text>
  <text x="{label_x}" y="23" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{c['text']}">{label}</text>
  <text x="{w - 14}" y="23" text-anchor="end" font-family="{FONT_MONO}" font-size="12" fill="{c['text_dim']}">↗</text>
</svg>
"""


def render_project_card_svg(
    mode: str, config: dict[str, Any], proj: dict[str, Any], repo_meta: dict[str, Any]
) -> str:
    c = get_palette(mode, config["accent_preset"])
    meta = repo_meta.get(proj["repo"], {})
    lang = meta.get("lang") or proj["fallback_lang"]
    updated = meta.get("updated") or proj["fallback_updated"]
    stars = int(meta.get("stars", 0))
    lang_color = LANG_COLORS.get(lang, c["accent3"])
    right_badge = f"★ {stars}" if stars > 0 else f"UPD {updated}"

    tags_svg: list[str] = []
    tx = 20
    for tag in proj["tags"][:3]:
        tw = max(72, len(tag) * 7 + 20)
        tags_svg.append(
            f'<rect x="{tx}" y="130" width="{tw}" height="22" rx="5" fill="{c["chip_bg"]}" stroke="{c["chip_border"]}" stroke-width="1" />'
            f'<text x="{tx + tw / 2:.1f}" y="145" text-anchor="middle" font-family="{FONT_MONO}" font-size="12" fill="{c["text_muted"]}">{esc(tag)}</text>'
        )
        tx += tw + 8

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="416" height="170" viewBox="0 0 416 170" fill="none" role="img" aria-label="{esc(proj['title'])}">
  <defs>
    <linearGradient id="pBg" x1="0" y1="0" x2="416" y2="170" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{c['bg']}" />
      <stop offset="100%" stop-color="{c['bg2']}" />
    </linearGradient>
    <clipPath id="pFrame"><rect x="1" y="1" width="414" height="168" rx="12" /></clipPath>
  </defs>
  <g clip-path="url(#pFrame)">
    <rect width="416" height="170" fill="url(#pBg)" />
    <rect x="0" y="0" width="416" height="32" fill="{c['chrome']}" />
    <line x1="0" y1="32" x2="416" y2="32" stroke="{c['border']}" stroke-width="1" />
    <circle cx="18" cy="16" r="4.5" fill="#ff5f56" />
    <circle cx="33" cy="16" r="4.5" fill="#ffbd2e" />
    <circle cx="48" cy="16" r="4.5" fill="#27c93f" />
    <text x="66" y="20" font-family="{FONT_MONO}" font-size="12" fill="{c['text_muted']}">~/repos/{esc(proj['repo'])}</text>
    <circle cx="308" cy="16" r="4" fill="{lang_color}" />
    <text x="318" y="20" font-family="{FONT_MONO}" font-size="12" fill="{c['text_muted']}">{esc(lang)}</text>

    <rect x="0" y="46" width="3.5" height="24" rx="1.5" fill="{c['accent']}" />
    <text x="20" y="63" font-family="{FONT_UI}" font-size="16" font-weight="800" fill="{c['text']}"><tspan fill="{c['accent']}" font-family="{FONT_MONO}">{esc(proj['index'])}/</tspan> {esc(proj['title'])}</text>
    <text x="396" y="62" text-anchor="end" font-family="{FONT_MONO}" font-size="12" fill="{c['accent3']}">{esc(right_badge)} ↗</text>

    <text x="20" y="92" font-family="{FONT_UI}" font-size="13" fill="{c['text_muted']}">{esc(proj['line1'])}</text>
    <text x="20" y="112" font-family="{FONT_UI}" font-size="13" fill="{c['text_muted']}">{esc(proj['line2'])}</text>

    {''.join(tags_svg)}
  </g>
  <rect x="1" y="1" width="414" height="168" rx="12" stroke="{c['border']}" stroke-width="1.4" />
</svg>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate TangCyrus Solar-Terminal GitHub Profile SVGs.")
    parser.add_argument("--out-dir", default="assets", help="Output directory for generated SVGs")
    parser.add_argument("--offline", action="store_true", help="Skip live GitHub API call")
    parser.add_argument("--accent", choices=list(ACCENT_PRESETS.keys()), default=None)
    args = parser.parse_args()

    config = dict(PROFILE_CONFIG)
    if args.accent:
        config["accent_preset"] = args.accent

    username = os.getenv("GITHUB_PROFILE_USER", config["username"])
    config["username"] = username
    token = os.getenv("PROFILE_GITHUB_TOKEN") or os.getenv("GITHUB_TOKEN")

    if args.offline:
        stats = dict(config["fallback_stats"])
    else:
        try:
            stats = fetch_github_stats(username, token)
            print(
                f"[ok] Live stats for {username}: repos={stats['public_repos']} "
                f"contrib={stats['contributions_year']} followers={stats['followers']} "
                f"langs={stats['top_languages']}"
            )
        except (urllib.error.URLError, TimeoutError, ValueError, KeyError) as exc:
            print(f"[warn] GitHub API fetch failed ({exc}); using fallback stats.", file=sys.stderr)
            stats = dict(config["fallback_stats"])

    utc8 = dt.timezone(dt.timedelta(hours=8))
    synced_at = dt.datetime.now(utc8).strftime("%Y-%m-%d %H:%M UTC+8")

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    outputs: dict[str, str] = {}
    for mode in ("dark", "light"):
        outputs[f"terminal-hero-{mode}.svg"] = render_hero_svg(mode, config)
        outputs[f"terminal-neofetch-{mode}.svg"] = render_neofetch_svg(mode, config, stats, synced_at)
        outputs[f"terminal-stack-{mode}.svg"] = render_stack_svg(mode, config)
        for btn in config["action_buttons"]:
            outputs[f"terminal-btn-{btn['slug']}-{mode}.svg"] = render_action_button_svg(mode, config, btn)
        for proj in config["featured_projects"]:
            outputs[f"terminal-proj-{proj['slug']}-{mode}.svg"] = render_project_card_svg(
                mode, config, proj, stats.get("repo_meta", {})
            )

    for filename, svg_content in outputs.items():
        target = out_dir / filename
        target.write_text(svg_content, encoding="utf-8", newline="\n")
        print(f"[write] {target.name} ({len(svg_content)} bytes)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
