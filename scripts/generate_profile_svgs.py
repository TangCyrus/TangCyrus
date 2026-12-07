#!/usr/bin/env python3
"""Helios Observatory — Bespoke SOLAR-C GitHub Profile SVG Engine for TangCyrus.

Zero third-party dependencies (Python 3.10+ standard library only).
Built natively around the SOLAR-C (Solar Eclipse C + Diamond Ring + Brocade Orbits)
totem with dark/light editorial parity and daily live GitHub telemetry sync.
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
# PROFILE CONFIGURATION (TangCyrus / CyrusMi — Helios Observatory Edition)
# ==============================================================================
PROFILE_CONFIG: dict[str, Any] = {
    "username": "TangCyrus",
    "monogram_title": "C Y R U S",
    "handle_label": "TANGCYRUS  //  CYRUSMI",
    "eyebrow": "PERSIAN: KŪRUSH · THE SUN",
    "role": "AI Agent & Full-Stack Software Engineer",
    "slogans": [
        "Weaving code, agents & systems like sunlight on brocade",
        "Crafting CodeTrail, Terse & Hygieia — precision in motion",
        "From one real problem, build cleanly and refine endlessly",
    ],
    "disciplines": [
        {
            "num": "I",
            "title": "AGENT INTELLIGENCE",
            "items": ["Source-Backed Code Graphs", "Dependency & Impact Tracing", "DRY Agent Abstractions · MCP"],
        },
        {
            "num": "II",
            "title": "FULL-STACK SYSTEMS",
            "items": ["TypeScript · Vue 3 · Vite", "Python · FastAPI · SQLAlchemy", "PostgreSQL · Realtime APIs"],
        },
        {
            "num": "III",
            "title": "CRAFT & AUTOMATION",
            "items": ["Browser Render Diagnostics", "Playwright E2E · Pytest QA", "Personal OS · CI Workflows"],
        },
    ],
    "featured_projects": [
        {
            "slug": "codetrail",
            "repo": "CodeTrail",
            "index": "01",
            "category": "AGENT INTELLIGENCE",
            "title": "CodeTrail",
            "line1": "为 Coding Agent 提供带源码证据的",
            "line2": "代码理解、依赖追踪与改动影响分析。",
            "tags": ["Static Graph", "Impact Trace", "Coding Agents"],
            "fallback_lang": "TypeScript",
            "fallback_updated": "2026-11",
        },
        {
            "slug": "terse",
            "repo": "Terse",
            "index": "02",
            "category": "AGENT ARCHITECTURE",
            "title": "Terse",
            "line1": "减少 AI Agent 开发中的重复样板，",
            "line2": "提供可复用抽象、共享组件与 DRY 模式。",
            "tags": ["DRY Patterns", "Abstractions", "Agent SDK"],
            "fallback_lang": "JavaScript",
            "fallback_updated": "2026-11",
        },
        {
            "slug": "hygieia",
            "repo": "Hygieia",
            "index": "03",
            "category": "PERSONAL OS",
            "title": "Hygieia / 观己",
            "line1": "围绕健康、每日任务、饮食与工作计划",
            "line2": "构建的个人数据中心与日常工作台。",
            "tags": ["Life Dashboard", "Personal Data", "Full-Stack"],
            "fallback_lang": "JavaScript",
            "fallback_updated": "2026-10",
        },
        {
            "slug": "web-preview",
            "repo": "web-preview-scaling",
            "index": "04",
            "category": "RENDER DIAGNOSTICS",
            "title": "web-preview-scaling",
            "line1": "针对 CSS 视口、字号、断点与溢出的",
            "line2": "浏览器渲染诊断与自动化回归测试套件。",
            "tags": ["CSS Viewport", "Regression Suite", "Diagnostics"],
            "fallback_lang": "JavaScript",
            "fallback_updated": "2026-11",
        },
    ],
    "notes_feature": {
        "index": "05",
        "category": "OPEN ENGINEERING NOTES",
        "title": "Web 开发札记",
        "repo_label": "TangCyrus/-",
        "desc": "通过具体场景、代码示例与真实排障验证，把 Web 开发的底层原理讲清楚。",
    },
    "nav_pills": [
        {"slug": "x", "prefix": "X", "label": "@CyrusTangcyrus", "width": 204},
        {"slug": "gmail", "prefix": "MAIL", "label": "jinyangtang33@gmail.com", "width": 286},
        {"slug": "repos", "prefix": "WORKS", "label": "ALL REPOSITORIES", "width": 238},
    ],
    "fallback_stats": {
        "public_repos": 6,
        "total_stars": 0,
        "contributions_year": 175,
        "followers": 34,
        "total_bytes": 2860000,
        "top_languages": [
            ("JavaScript", 52.2),
            ("TypeScript", 35.7),
            ("Python+", 6.8),
            ("CSS", 5.3),
        ],
        "repo_meta": {},
    },
    # Signature Observatory Palettes: "solar-eclipse", "aurora-sun", "vermilion-sun"
    "palette": "solar-eclipse",
}

PALETTES: dict[str, dict[str, dict[str, str]]] = {
    "solar-eclipse": {
        "dark": {
            "bg": "#06080d",
            "bg2": "#0d121c",
            "surface": "#0b0f18",
            "surface_hi": "#121826",
            "border": "#1e2636",
            "border_gold": "rgba(255, 184, 48, 0.30)",
            "hairline": "#1c2433",
            "text": "#f4f6fa",
            "text_soft": "#cbd5e1",
            "text_muted": "#8896ab",
            "text_dim": "#58657a",
            "accent": "#ffb830",
            "accent2": "#ff6b35",
            "accent3": "#38bdf8",
            "chip_bg": "#111724",
            "chip_border": "#242e42",
            "glow_op": "0.26",
        },
        "light": {
            "bg": "#faf8f3",
            "bg2": "#f2ece0",
            "surface": "#ffffff",
            "surface_hi": "#fcfaf5",
            "border": "#e1d8c7",
            "border_gold": "rgba(180, 83, 9, 0.28)",
            "hairline": "#e6dece",
            "text": "#12141a",
            "text_soft": "#333947",
            "text_muted": "#5d6473",
            "text_dim": "#838a98",
            "accent": "#c26a06",
            "accent2": "#d94e1f",
            "accent3": "#0284c7",
            "chip_bg": "#f6f2e8",
            "chip_border": "#ded5c3",
            "glow_op": "0.14",
        },
    },
    "aurora-sun": {
        "dark": {
            "bg": "#070a11",
            "bg2": "#0e1522",
            "surface": "#0b111c",
            "surface_hi": "#121b2b",
            "border": "#1f2c40",
            "border_gold": "rgba(251, 191, 36, 0.30)",
            "hairline": "#1d293c",
            "text": "#f0f6fc",
            "text_soft": "#c9d5e3",
            "text_muted": "#8b9ab0",
            "text_dim": "#58697f",
            "accent": "#fbbf24",
            "accent2": "#00f5a0",
            "accent3": "#b59aff",
            "chip_bg": "#121a28",
            "chip_border": "#25344b",
            "glow_op": "0.24",
        },
        "light": {
            "bg": "#f8fafc",
            "bg2": "#eff3f8",
            "surface": "#ffffff",
            "surface_hi": "#f8fafc",
            "border": "#d6dfe9",
            "border_gold": "rgba(217, 119, 6, 0.28)",
            "hairline": "#e2e8f0",
            "text": "#0f172a",
            "text_soft": "#334155",
            "text_muted": "#526277",
            "text_dim": "#7b8ba1",
            "accent": "#d97706",
            "accent2": "#059669",
            "accent3": "#7c3aed",
            "chip_bg": "#f1f5f9",
            "chip_border": "#cbd5e1",
            "glow_op": "0.13",
        },
    },
    "vermilion-sun": {
        "dark": {
            "bg": "#0a0809",
            "bg2": "#140f11",
            "surface": "#110d0f",
            "surface_hi": "#1a1417",
            "border": "#2c2226",
            "border_gold": "rgba(244, 185, 66, 0.30)",
            "hairline": "#281f23",
            "text": "#faf5f0",
            "text_soft": "#dcd0c8",
            "text_muted": "#a3938c",
            "text_dim": "#6e605b",
            "accent": "#f4b942",
            "accent2": "#f04438",
            "accent3": "#fb923c",
            "chip_bg": "#191315",
            "chip_border": "#36292e",
            "glow_op": "0.24",
        },
        "light": {
            "bg": "#faf6ef",
            "bg2": "#f0e8dc",
            "surface": "#ffffff",
            "surface_hi": "#fbf8f2",
            "border": "#e2d7c7",
            "border_gold": "rgba(202, 138, 4, 0.30)",
            "hairline": "#e6dcd0",
            "text": "#171110",
            "text_soft": "#3d3330",
            "text_muted": "#695b55",
            "text_dim": "#8e7f78",
            "accent": "#b45309",
            "accent2": "#dc2626",
            "accent3": "#ea580c",
            "chip_bg": "#f5efe5",
            "chip_border": "#ddd1c0",
            "glow_op": "0.14",
        },
    },
}

LANG_COLORS: dict[str, str] = {
    "JavaScript": "#f2c94c",
    "TypeScript": "#38bdf8",
    "Python": "#f97316",
    "Python+": "#f97316",
    "Vue": "#34d399",
    "CSS": "#a78bfa",
    "HTML": "#fb7185",
    "Shell": "#4ade80",
    "Other": "#94a3b8",
}

FONT_SANS = (
    "'Inter', -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', "
    "'PingFang SC', 'Microsoft YaHei', 'Noto Sans SC', sans-serif"
)
FONT_MONO = (
    "'JetBrains Mono', 'Cascadia Code', 'SFMono-Regular', Consolas, "
    "'Liberation Mono', Menlo, monospace"
)


def esc(text: Any) -> str:
    return html.escape(str(text), quote=True)


def get_pal(mode: str, palette_key: str) -> dict[str, str]:
    return PALETTES.get(palette_key, PALETTES["solar-eclipse"])[mode]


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


def corner_brackets(x: float, y: float, w: float, h: float, size: float, color: str) -> str:
    """Precision observatory registration brackets."""
    x2, y2 = x + w, y + h
    return (
        f'<path d="M {x} {y + size} L {x} {y} L {x + size} {y}" stroke="{color}" stroke-width="1.2" fill="none" opacity="0.65" />'
        f'<path d="M {x2 - size} {y} L {x2} {y} L {x2} {y + size}" stroke="{color}" stroke-width="1.2" fill="none" opacity="0.65" />'
        f'<path d="M {x} {y2 - size} L {x} {y2} L {x + size} {y2}" stroke="{color}" stroke-width="1.2" fill="none" opacity="0.65" />'
        f'<path d="M {x2 - size} {y2} L {x2} {y2} L {x2} {y2 - size}" stroke="{color}" stroke-width="1.2" fill="none" opacity="0.65" />'
    )


def fetch_github_stats(username: str, token: str | None) -> dict[str, Any]:
    stats = dict(PROFILE_CONFIG["fallback_stats"])
    stats["repo_meta"] = {}
    headers = {
        "User-Agent": f"{username}-helios-observatory",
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


# ==============================================================================
# EXHIBIT 01 // SOLAR HORIZON MONOLITH HERO (860 x 312)
# ==============================================================================
def render_hero_svg(mode: str, config: dict[str, Any]) -> str:
    c = get_pal(mode, config["palette"])
    crescent_d, flare_d, mini_flare_d = build_solar_c_geometry()
    slogans = [str(s) for s in config["slogans"][:3]]
    while len(slogans) < 3:
        slogans.append(slogans[-1])

    # Subtle ambient starfield coordinates
    stars_coords = [
        (92, 62, 1.1, 0.38), (178, 44, 0.9, 0.25), (312, 56, 1.2, 0.32),
        (438, 48, 0.9, 0.24), (520, 82, 1.3, 0.35), (566, 212, 1.0, 0.28),
        (804, 62, 1.2, 0.40), (822, 224, 1.0, 0.30), (618, 52, 0.9, 0.26),
        (44, 214, 1.0, 0.26), (484, 240, 1.1, 0.24),
    ]
    starfield = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["accent"] if i % 3 == 0 else c["text_muted"]}" opacity="{op if mode == "dark" else op * 0.55:.2f}" />'
        for i, (x, y, r, op) in enumerate(stars_coords)
    )

    # Astronomical degree ticks around the SOLAR-C astrolabe
    ticks: list[str] = []
    for deg in range(0, 360, 10):
        rad = math.radians(deg)
        r1 = 68.0 if deg % 30 == 0 else 71.0
        r2 = 75.5
        x1, y1 = 70.0 + r1 * math.cos(rad), 70.0 + r1 * math.sin(rad)
        x2, y2 = 70.0 + r2 * math.cos(rad), 70.0 + r2 * math.sin(rad)
        sw = "1.3" if deg % 30 == 0 else "0.7"
        op = "0.62" if deg % 30 == 0 else "0.28"
        ticks.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c["accent"]}" stroke-width="{sw}" opacity="{op}" />'
        )

    # Synchronized typewriter reveal (18s loop, floating editorial strip with golden needle)
    total_dur = 18.0
    text_x = 56
    max_w = 512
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
    <clipPath id="hType{idx}">
      <rect x="{text_x}" y="190" width="0" height="30">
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
    <g clip-path="url(#hType{idx})" opacity="0">
      <animate attributeName="opacity" values="{op_vals}" keyTimes="{op_times}" dur="{total_dur:.1f}s" repeatCount="indefinite" />
      <text x="{text_x}" y="210" font-family="{FONT_MONO}" font-size="13.5" fill="{c['text_soft']}">{esc(line)}</text>
    </g>"""
        )
        cursor_key_times.extend(
            ["0" if idx == 0 else f"{t0:.4f}", f"{t_type_end:.4f}", f"{t_hold_end:.4f}", f"{t_erase_end:.4f}"]
        )
        cursor_x_vals.extend([str(text_x), str(text_x + width + 2), str(text_x + width + 2), str(text_x)])

    cursor_key_times.append("1")
    cursor_x_vals.append(str(text_x))

    # Top meridian ruler ticks
    ruler_ticks = "".join(
        f'<line x1="{x}" y1="22" x2="{x}" y2="{28 if x % 80 == 0 else 25}" stroke="{c["border"]}" stroke-width="1" />'
        for x in range(40, 821, 20)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="860" height="312" viewBox="0 0 860 312" fill="none" role="img" aria-label="Cyrus — SOLAR-C Celestial Observatory Banner">
  <defs>
    <linearGradient id="heroBg" x1="0" y1="0" x2="860" y2="312" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{c['bg']}" />
      <stop offset="100%" stop-color="{c['bg2']}" />
    </linearGradient>
    <linearGradient id="wordmarkGrad" x1="44" y1="90" x2="360" y2="140" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{c['text']}" />
      <stop offset="55%" stop-color="{c['accent']}" />
      <stop offset="100%" stop-color="{c['accent2']}" />
    </linearGradient>
    <linearGradient id="sunGrad" x1="22" y1="26" x2="100" y2="114" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{c['accent']}" />
      <stop offset="56%" stop-color="{c['accent2']}" />
      <stop offset="100%" stop-color="{c['accent3']}" />
    </linearGradient>
    <linearGradient id="orbitGrad" x1="14" y1="98" x2="126" y2="42" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{c['accent3']}" stop-opacity="0.16" />
      <stop offset="50%" stop-color="{c['accent']}" stop-opacity="0.82" />
      <stop offset="100%" stop-color="{c['accent2']}" stop-opacity="0.22" />
    </linearGradient>
    <linearGradient id="horizonStroke" x1="0" y1="0" x2="860" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{c['accent']}" stop-opacity="0" />
      <stop offset="48%" stop-color="{c['accent']}" stop-opacity="0.55" />
      <stop offset="78%" stop-color="{c['accent2']}" stop-opacity="0.72" />
      <stop offset="100%" stop-color="{c['accent']}" stop-opacity="0" />
    </linearGradient>
    <radialGradient id="eclipseAura" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{c['accent']}" stop-opacity="{c['glow_op']}" />
      <stop offset="48%" stop-color="{c['accent2']}" stop-opacity="0.09" />
      <stop offset="100%" stop-color="{c['accent']}" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="horizonGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{c['accent']}" stop-opacity="0.18" />
      <stop offset="100%" stop-color="{c['accent']}" stop-opacity="0" />
    </radialGradient>
    <clipPath id="heroFrame">
      <rect x="1" y="1" width="858" height="310" rx="18" />
    </clipPath>
    {''.join(clip_defs)}
  </defs>

  <style>
    @keyframes blinkNeedle {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0.12; }} }}
    @keyframes astrolabeSpin {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    @keyframes starBreath {{ 0%, 100% {{ opacity: 1; transform: scale(1) rotate(0deg); }} 50% {{ opacity: 0.76; transform: scale(0.88) rotate(11deg); }} }}
    @keyframes softPulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.42; }} }}
    .needle {{ animation: blinkNeedle 0.95s infinite; }}
    .astrolabe {{ transform-box: fill-box; transform-origin: center; animation: astrolabeSpin 52s linear infinite; }}
    .star-flare {{ transform-box: fill-box; transform-origin: center; animation: starBreath 3.6s ease-in-out infinite; }}
    .pulse-soft {{ animation: softPulse 2.6s ease-in-out infinite; }}
  </style>

  <g clip-path="url(#heroFrame)">
    <rect width="860" height="312" fill="url(#heroBg)" />

    <!-- Ambient Eclipse Corona & Planetary Horizon Glow -->
    <circle cx="694" cy="154" r="175" fill="url(#eclipseAura)" />
    <ellipse cx="640" cy="300" rx="340" ry="70" fill="url(#horizonGlow)" />

    <!-- Subtle Starfield -->
    {starfield}

    <!-- Sweeping Curved Celestial Horizon Arc -->
    <path d="M -40 288 Q 430 228 900 288" stroke="url(#horizonStroke)" stroke-width="1.2" fill="none" />

    <!-- Top Astronomical Meridian Ruler -->
    {ruler_ticks}
    <text x="44" y="38" font-family="{FONT_MONO}" font-size="12" letter-spacing="1.5" fill="{c['text_dim']}">00° E  ·  HELIOS OBSERVATORY</text>
    <text x="816" y="38" text-anchor="end" font-family="{FONT_MONO}" font-size="12" letter-spacing="1.2" fill="{c['accent']}"><tspan class="pulse-soft">●</tspan>  SOLAR-C  ·  ONLINE</text>
    <line x1="44" y1="48" x2="540" y2="48" stroke="{c['hairline']}" stroke-width="1" />

    <!-- Left Editorial Identity Stack -->
    <text x="44" y="84" font-family="{FONT_MONO}" font-size="12" font-weight="600" letter-spacing="2.4" fill="{c['accent']}">✦  {esc(config['eyebrow'])}</text>

    <!-- Monumental Spaced Wordmark -->
    <text x="42" y="138" font-family="{FONT_SANS}" font-size="46" font-weight="800" letter-spacing="5" fill="url(#wordmarkGrad)">{esc(config['monogram_title'])}</text>

    <!-- Architectural Handle & Role -->
    <text x="44" y="168" font-family="{FONT_MONO}" font-size="12.5" letter-spacing="1.4" fill="{c['text_muted']}">{esc(config['handle_label'])}   <tspan fill="{c['accent']}">·</tspan>   <tspan fill="{c['text_soft']}">{esc(config['role'])}</tspan></text>

    <!-- Minimalist Woven-Light Typewriter Strip (Zero Terminal Chrome!) -->
    <line x1="44" y1="194" x2="44" y2="216" stroke="{c['accent']}" stroke-width="2.5" stroke-linecap="round" />
    {''.join(slogan_nodes)}
    <rect class="needle" x="{text_x}" y="197" width="2.5" height="16" rx="1" fill="{c['accent']}">
      <animate attributeName="x" values="{';'.join(cursor_x_vals)}" keyTimes="{';'.join(cursor_key_times)}" dur="{total_dur:.1f}s" repeatCount="indefinite" />
    </rect>

    <!-- Right Sculptural SOLAR-C Eclipse Totem + Concentric Astrolabe -->
    <g transform="translate(612, 72) scale(1.18)">
      <!-- Rotating degree astrolabe -->
      <g class="astrolabe">
        <circle cx="70" cy="70" r="76" stroke="{c['border_gold']}" stroke-width="0.9" stroke-dasharray="14 8 3 8" />
        {''.join(ticks)}
      </g>
      <!-- Secondary fine orbital ring -->
      <circle cx="70" cy="70" r="61" stroke="{c['hairline']}" stroke-width="0.9" />
      <!-- Woven Brocade Light Orbits -->
      <ellipse cx="70" cy="70" rx="58" ry="19" transform="rotate(-28 70 70)" stroke="url(#orbitGrad)" stroke-width="1.6" />
      <ellipse cx="70" cy="70" rx="53" ry="15" transform="rotate(20 70 70)" stroke="{c['accent3']}" stroke-opacity="0.32" stroke-width="1.1" stroke-dasharray="4 5" />
      <!-- Sculptural Eclipse Crescent (Cyrus = Sun) -->
      <path d="{crescent_d}" fill="url(#sunGrad)" />
      <!-- Inner Brocade Filament -->
      <path d="M 52 38 A 34 34 0 0 0 52 102" stroke="{c['bg']}" stroke-opacity="0.46" stroke-width="1.8" stroke-linecap="round" />
      <!-- Shimmering 4-Point Diamond Ring Star -->
      <g class="star-flare">
        <path d="{flare_d}" fill="{c['accent']}" />
        <circle cx="93.0" cy="35.5" r="3.6" fill="{c['bg']}" />
        <circle cx="93.0" cy="35.5" r="1.9" fill="{c['accent']}" />
      </g>
      <path class="pulse-soft" d="{mini_flare_d}" fill="{c['accent2']}" opacity="0.90" />
    </g>

    <!-- Bottom Precision Coordinate Bar -->
    <line x1="44" y1="268" x2="816" y2="268" stroke="{c['hairline']}" stroke-width="1" />
    <text x="44" y="290" font-family="{FONT_MONO}" font-size="12" letter-spacing="1.2" fill="{c['text_dim']}">UTC+8  ·  AI AGENT &amp; WEB ARCHITECTURE</text>
    <text x="816" y="290" text-anchor="end" font-family="{FONT_MONO}" font-size="12" letter-spacing="1.4" fill="{c['text_muted']}">WEAVING SYSTEMS &amp; LIGHT  <tspan fill="{c['accent']}">✦</tspan></text>

    {corner_brackets(14, 14, 832, 284, 12, c['accent'])}
  </g>
  <rect x="1" y="1" width="858" height="310" rx="18" stroke="{c['border']}" stroke-width="1.2" />
</svg>
"""


# ==============================================================================
# EXHIBIT 02 // FLOATING CELESTIAL NAVIGATION PILLS
# ==============================================================================
def render_nav_pill_svg(mode: str, config: dict[str, Any], pill: dict[str, Any]) -> str:
    c = get_pal(mode, config["palette"])
    w = int(pill["width"])
    h = 38
    prefix = esc(pill["prefix"])
    label = esc(pill["label"])
    prefix_x = 30
    label_x = prefix_x + len(pill["prefix"]) * 8 + 14
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="{prefix} {label}">
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="19" fill="{c['surface']}" stroke="{c['border_gold']}" stroke-width="1.1" />
  <text x="16" y="23" font-family="{FONT_MONO}" font-size="12" fill="{c['accent']}">✦</text>
  <text x="{prefix_x}" y="23" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1" fill="{c['accent']}">{prefix}</text>
  <line x1="{label_x - 8}" y1="12" x2="{label_x - 8}" y2="26" stroke="{c['hairline']}" stroke-width="1" />
  <text x="{label_x}" y="23" font-family="{FONT_MONO}" font-size="12" font-weight="500" fill="{c['text']}">{label}</text>
  <text x="{w - 15}" y="23" text-anchor="end" font-family="{FONT_MONO}" font-size="12" fill="{c['text_muted']}">↗</text>
</svg>
"""


# ==============================================================================
# EXHIBIT 03 // UNIFIED SOLAR TELEMETRY & CRAFT ASTROLABE (860 x 304)
# ==============================================================================
def render_telemetry_svg(mode: str, config: dict[str, Any], stats: dict[str, Any], synced_at: str) -> str:
    c = get_pal(mode, config["palette"])
    fourth_label = "STARLIGHT" if stats.get("total_stars", 0) > 0 else "CODEBASE"
    fourth_val = (
        str(stats["total_stars"])
        if stats.get("total_stars", 0) > 0
        else format_bytes(int(stats.get("total_bytes", 0)))
    )
    metrics = [
        ("01 · PUBLIC WORKS", str(stats["public_repos"]), "repositories", c["accent"]),
        ("02 · ANNUAL ORBITS", str(stats["contributions_year"]), "contributions / 1y", c["accent2"]),
        ("03 · CONSTELLATION", str(stats["followers"]), "followers", c["accent3"]),
        (f"04 · {fourth_label}", fourth_val, "live github telemetry", c["accent"]),
    ]

    # 4 spacious editorial metric columns (x=36..824, total 788px, 197px each)
    metric_nodes: list[str] = []
    for i, (label, val, sub, col) in enumerate(metrics):
        mx = 36 + i * 198
        if i > 0:
            metric_nodes.append(
                f'<line x1="{mx - 12}" y1="62" x2="{mx - 12}" y2="128" stroke="{c["hairline"]}" stroke-width="1" />'
            )
        metric_nodes.append(
            f"""
    <rect x="{mx}" y="62" width="18" height="2" rx="1" fill="{col}" />
    <text x="{mx}" y="80" font-family="{FONT_MONO}" font-size="12" letter-spacing="0.8" fill="{c['text_muted']}">{esc(label)}</text>
    <text x="{mx}" y="112" font-family="{FONT_SANS}" font-size="28" font-weight="800" fill="{c['text']}">{esc(val)}</text>
    <text x="{mx}" y="128" font-family="{FONT_MONO}" font-size="12" fill="{c['text_dim']}">{esc(sub)}</text>"""
        )

    # Woven Language Light Spectrum Bar
    top_langs: list[tuple[str, float]] = list(stats["top_languages"])[:4]
    total_pct = sum(p for _, p in top_langs) or 100.0
    bar_x = 36
    bar_y = 152
    bar_w = 788
    bar_segs: list[str] = []
    legend_nodes: list[str] = []
    cur_x = float(bar_x)
    fallback_cols = [c["accent"], c["accent3"], c["accent2"], "#a78bfa"]

    for i, (lang, pct) in enumerate(top_langs):
        seg_w = max(12.0, (pct / total_pct) * bar_w)
        if i == len(top_langs) - 1:
            seg_w = max(12.0, (bar_x + bar_w) - cur_x)
        col = LANG_COLORS.get(lang, fallback_cols[i % len(fallback_cols)])
        bar_segs.append(f'<rect x="{cur_x:.1f}" y="{bar_y}" width="{seg_w:.1f}" height="6" fill="{col}" />')
        cur_x += seg_w
        lx = bar_x + i * 198
        short_lang = lang if len(lang) <= 11 else f"{lang[:10]}."
        legend_nodes.append(
            f'<circle cx="{lx + 4}" cy="174" r="3.5" fill="{col}" />'
            f'<text x="{lx + 14}" y="178" font-family="{FONT_MONO}" font-size="12" fill="{c["text_muted"]}">{esc(short_lang)}  <tspan fill="{c["text_soft"]}">{pct:.1f}%</tspan></text>'
        )

    # Bottom 3 Craft Discipline Columns (x=36..824)
    disc_nodes: list[str] = []
    disc_accents = [c["accent"], c["accent2"], c["accent3"]]
    for i, disc in enumerate(config["disciplines"][:3]):
        dx = 36 + i * 268
        if i > 0:
            disc_nodes.append(
                f'<line x1="{dx - 18}" y1="208" x2="{dx - 18}" y2="282" stroke="{c["hairline"]}" stroke-width="1" />'
            )
        items_svg = "".join(
            f'<text x="{dx}" y="{239 + j * 19}" font-family="{FONT_MONO}" font-size="12" fill="{c["text_muted"]}">· {esc(it)}</text>'
            for j, it in enumerate(disc["items"][:3])
        )
        disc_nodes.append(
            f"""
    <text x="{dx}" y="218" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1.2" fill="{disc_accents[i]}">{esc(disc['num'])}  //  {esc(disc['title'])}</text>
    {items_svg}"""
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="860" height="304" viewBox="0 0 860 304" fill="none" role="img" aria-label="TangCyrus Solar Telemetry and Craft Disciplines">
  <defs>
    <linearGradient id="telBg" x1="0" y1="0" x2="860" y2="304" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{c['bg']}" />
      <stop offset="100%" stop-color="{c['bg2']}" />
    </linearGradient>
    <radialGradient id="telGlow" cx="15%" cy="0%" r="60%">
      <stop offset="0%" stop-color="{c['accent']}" stop-opacity="0.10" />
      <stop offset="100%" stop-color="{c['accent']}" stop-opacity="0" />
    </radialGradient>
    <clipPath id="telFrame"><rect x="1" y="1" width="858" height="302" rx="16" /></clipPath>
    <clipPath id="specClip"><rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="6" rx="3" /></clipPath>
  </defs>

  <g clip-path="url(#telFrame)">
    <rect width="860" height="304" fill="url(#telBg)" />
    <rect width="860" height="304" fill="url(#telGlow)" />

    <!-- Subtle Section Header -->
    <text x="36" y="34" font-family="{FONT_MONO}" font-size="12" font-weight="600" letter-spacing="2" fill="{c['accent']}">✦  OBSERVATORY TELEMETRY &amp; CRAFT</text>
    <text x="824" y="34" text-anchor="end" font-family="{FONT_MONO}" font-size="12" fill="{c['text_dim']}">SYNCED · {esc(synced_at)}</text>
    <line x1="36" y1="46" x2="824" y2="46" stroke="{c['hairline']}" stroke-width="1" />

    <!-- 4 Live Metric Monoliths -->
    {''.join(metric_nodes)}

    <!-- Woven Light Language Spectrum -->
    <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="6" rx="3" fill="{c['chip_bg']}" />
    <g clip-path="url(#specClip)">{''.join(bar_segs)}</g>
    {''.join(legend_nodes)}

    <line x1="36" y1="194" x2="824" y2="194" stroke="{c['hairline']}" stroke-width="1" />

    <!-- 3 Craft Discipline Columns -->
    {''.join(disc_nodes)}

    {corner_brackets(14, 14, 832, 276, 10, c['border_gold'])}
  </g>
  <rect x="1" y="1" width="858" height="302" rx="16" stroke="{c['border']}" stroke-width="1.2" />
</svg>
"""


# ==============================================================================
# EXHIBIT 04 // SCULPTURAL ECLIPSE WORK CARDS (420 x 182) + NOTES BANNER (860 x 82)
# ==============================================================================
def render_project_card_svg(
    mode: str, config: dict[str, Any], proj: dict[str, Any], repo_meta: dict[str, Any]
) -> str:
    c = get_pal(mode, config["palette"])
    meta = repo_meta.get(proj["repo"], {})
    lang = meta.get("lang") or proj["fallback_lang"]
    updated = meta.get("updated") or proj["fallback_updated"]
    stars = int(meta.get("stars", 0))
    lang_color = LANG_COLORS.get(lang, c["accent3"])
    right_badge = f"★ {stars}" if stars > 0 else f"{updated}"

    tags_svg: list[str] = []
    tx = 24
    for tag in proj["tags"][:3]:
        tw = max(78, len(tag) * 7 + 22)
        tags_svg.append(
            f'<rect x="{tx}" y="138" width="{tw}" height="22" rx="11" fill="{c["chip_bg"]}" stroke="{c["chip_border"]}" stroke-width="1" />'
            f'<text x="{tx + tw / 2:.1f}" y="153" text-anchor="middle" font-family="{FONT_MONO}" font-size="12" fill="{c["text_muted"]}">{esc(tag)}</text>'
        )
        tx += tw + 8

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="420" height="182" viewBox="0 0 420 182" fill="none" role="img" aria-label="{esc(proj['title'])}">
  <defs>
    <linearGradient id="wkBg" x1="0" y1="0" x2="420" y2="182" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{c['bg']}" />
      <stop offset="100%" stop-color="{c['bg2']}" />
    </linearGradient>
    <radialGradient id="wkAura" cx="92%" cy="8%" r="55%">
      <stop offset="0%" stop-color="{c['accent']}" stop-opacity="0.14" />
      <stop offset="100%" stop-color="{c['accent']}" stop-opacity="0" />
    </radialGradient>
    <clipPath id="wkFrame"><rect x="1" y="1" width="418" height="180" rx="14" /></clipPath>
  </defs>

  <g clip-path="url(#wkFrame)">
    <rect width="420" height="182" fill="url(#wkBg)" />
    <rect width="420" height="182" fill="url(#wkAura)" />

    <!-- Top Golden Hairline Accent -->
    <rect x="24" y="1" width="44" height="2.2" rx="1" fill="{c['accent']}" />

    <!-- Eyebrow & Primary Language -->
    <text x="24" y="30" font-family="{FONT_MONO}" font-size="12" letter-spacing="1.2" fill="{c['accent']}">{esc(proj['index'])}  ·  {esc(proj['category'])}</text>
    <circle cx="312" cy="26" r="3.5" fill="{lang_color}" />
    <text x="322" y="30" font-family="{FONT_MONO}" font-size="12" fill="{c['text_muted']}">{esc(lang)}</text>

    <!-- Title & Live Meta -->
    <text x="24" y="64" font-family="{FONT_SANS}" font-size="20" font-weight="800" fill="{c['text']}">{esc(proj['title'])}</text>
    <text x="396" y="62" text-anchor="end" font-family="{FONT_MONO}" font-size="12" fill="{c['text_muted']}">{esc(right_badge)}  <tspan fill="{c['accent']}">↗</tspan></text>

    <!-- Hairline Separator -->
    <line x1="24" y1="78" x2="396" y2="78" stroke="{c['hairline']}" stroke-width="1" />

    <!-- Editorial Chinese Description -->
    <text x="24" y="102" font-family="{FONT_SANS}" font-size="13.5" fill="{c['text_soft']}">{esc(proj['line1'])}</text>
    <text x="24" y="122" font-family="{FONT_SANS}" font-size="13.5" fill="{c['text_soft']}">{esc(proj['line2'])}</text>

    <!-- Minimalist Capsule Tags -->
    {''.join(tags_svg)}

    {corner_brackets(10, 10, 400, 162, 8, c['border_gold'])}
  </g>
  <rect x="1" y="1" width="418" height="180" rx="14" stroke="{c['border']}" stroke-width="1.2" />
</svg>
"""


def render_notes_banner_svg(mode: str, config: dict[str, Any]) -> str:
    c = get_pal(mode, config["palette"])
    n = config["notes_feature"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="860" height="84" viewBox="0 0 860 84" fill="none" role="img" aria-label="{esc(n['title'])}">
  <defs>
    <linearGradient id="nbBg" x1="0" y1="0" x2="860" y2="84" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{c['bg']}" />
      <stop offset="100%" stop-color="{c['bg2']}" />
    </linearGradient>
    <clipPath id="nbFrame"><rect x="1" y="1" width="858" height="82" rx="14" /></clipPath>
  </defs>
  <g clip-path="url(#nbFrame)">
    <rect width="860" height="84" fill="url(#nbBg)" />
    <rect x="1" y="22" width="3" height="40" rx="1.5" fill="{c['accent']}" />
    <text x="26" y="34" font-family="{FONT_MONO}" font-size="12" letter-spacing="1.4" fill="{c['accent']}">{esc(n['index'])}  ·  {esc(n['category'])}</text>
    <text x="26" y="60" font-family="{FONT_SANS}" font-size="16" font-weight="800" fill="{c['text']}">{esc(n['title'])}  <tspan font-family="{FONT_MONO}" font-size="12" font-weight="500" fill="{c['text_dim']}">({esc(n['repo_label'])})</tspan></text>
    <text x="288" y="59" font-family="{FONT_SANS}" font-size="13" fill="{c['text_muted']}">{esc(n['desc'])}</text>
    <text x="834" y="47" text-anchor="end" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{c['accent']}">READ NOTES ↗</text>
  </g>
  <rect x="1" y="1" width="858" height="82" rx="14" stroke="{c['border']}" stroke-width="1.2" />
</svg>
"""


# ==============================================================================
# EXHIBIT 05 // CELESTIAL HORIZON FOOTER WITH MINIATURE SOLAR-C SEAL (860 x 96)
# ==============================================================================
def render_footer_svg(mode: str, config: dict[str, Any]) -> str:
    c = get_pal(mode, config["palette"])
    crescent_d, flare_d, _ = build_solar_c_geometry()
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="860" height="96" viewBox="0 0 860 96" fill="none" role="img" aria-label="Cyrus Solar-C Horizon Footer">
  <defs>
    <linearGradient id="ftBg" x1="0" y1="0" x2="860" y2="96" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{c['bg']}" />
      <stop offset="100%" stop-color="{c['bg2']}" />
    </linearGradient>
    <linearGradient id="ftSun" x1="22" y1="26" x2="100" y2="114" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{c['accent']}" />
      <stop offset="60%" stop-color="{c['accent2']}" />
      <stop offset="100%" stop-color="{c['accent3']}" />
    </linearGradient>
    <linearGradient id="ftLine" x1="0" y1="0" x2="860" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{c['accent']}" stop-opacity="0" />
      <stop offset="50%" stop-color="{c['accent']}" stop-opacity="0.55" />
      <stop offset="100%" stop-color="{c['accent']}" stop-opacity="0" />
    </linearGradient>
    <clipPath id="ftFrame"><rect x="1" y="1" width="858" height="94" rx="16" /></clipPath>
  </defs>

  <g clip-path="url(#ftFrame)">
    <rect width="860" height="96" fill="url(#ftBg)" />
    <path d="M -20 92 Q 430 48 880 92" stroke="url(#ftLine)" stroke-width="1.2" fill="none" />

    <!-- Miniature SOLAR-C Emblem -->
    <g transform="translate(26, 20) scale(0.38)">
      <path d="{crescent_d}" fill="url(#ftSun)" />
      <path d="{flare_d}" fill="{c['accent']}" />
    </g>

    <text x="90" y="42" font-family="{FONT_SANS}" font-size="14" font-weight="700" fill="{c['text']}">Stay curious. Keep weaving light.</text>
    <text x="90" y="64" font-family="{FONT_SANS}" font-size="12.5" fill="{c['text_muted']}">从一个具体的问题出发，把想法做出来，再持续打磨。</text>

    <text x="828" y="44" text-anchor="end" font-family="{FONT_MONO}" font-size="12" letter-spacing="1.6" fill="{c['accent']}">✦  SOLAR-C  ·  CYRUS</text>
    <text x="828" y="64" text-anchor="end" font-family="{FONT_MONO}" font-size="12" fill="{c['text_dim']}">AUTO-SYNCED · ZERO 3RD-PARTY SERVERS</text>
  </g>
  <rect x="1" y="1" width="858" height="94" rx="16" stroke="{c['border']}" stroke-width="1.2" />
</svg>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Helios Observatory SOLAR-C GitHub Profile SVGs.")
    parser.add_argument("--out-dir", default="assets", help="Output directory for SVG files")
    parser.add_argument("--offline", action="store_true", help="Skip live GitHub API call")
    parser.add_argument("--accent", choices=list(PALETTES.keys()), default=None, help="Palette override")
    args = parser.parse_args()

    config = dict(PROFILE_CONFIG)
    if args.accent:
        config["palette"] = args.accent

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
        outputs[f"solar-hero-{mode}.svg"] = render_hero_svg(mode, config)
        outputs[f"solar-telemetry-{mode}.svg"] = render_telemetry_svg(mode, config, stats, synced_at)
        outputs[f"solar-notes-{mode}.svg"] = render_notes_banner_svg(mode, config)
        outputs[f"solar-footer-{mode}.svg"] = render_footer_svg(mode, config)
        for pill in config["nav_pills"]:
            outputs[f"solar-pill-{pill['slug']}-{mode}.svg"] = render_nav_pill_svg(mode, config, pill)
        for proj in config["featured_projects"]:
            outputs[f"solar-work-{proj['slug']}-{mode}.svg"] = render_project_card_svg(
                mode, config, proj, stats.get("repo_meta", {})
            )

    for filename, svg_content in outputs.items():
        target = out_dir / filename
        target.write_text(svg_content, encoding="utf-8", newline="\n")
        print(f"[write] {target.name} ({len(svg_content)} bytes)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
