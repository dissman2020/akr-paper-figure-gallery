# -*- coding: utf-8 -*-
"""
编译 AKR 顶会论文主架构图灵感画廊（outputs/akr_paper_figure_gallery/）：
1) 合并 174 张视觉过检顶会论文主架构图 + 4 批学术中文翻译（中文标题 + 中文图注 + 中文摘要）；
2) 将 216-DPI 高清主图落盘至 images/，生成 840px WebP 缩略图至 thumbs/；
3) 产出 data/figures.json、data/manifest.csv、.nojekyll 与本地双击即看 + GitHub Pages 直推双兼容的 index.html。
"""

from __future__ import annotations

import csv
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

from PIL import Image

Image.MAX_IMAGE_PIXELS = None

SCRIPTS_DIR = Path(__file__).resolve().parent
BASE_DIR = SCRIPTS_DIR.parent
DATA_DIR = BASE_DIR / "data"
IMAGES_DIR = BASE_DIR / "images"
THUMBS_DIR = BASE_DIR / "thumbs"
SCRATCH_DIR = Path(r"C:\Users\LKK\.gemini\antigravity\brain\46a8d2d4-739e-4675-810a-277e71bb4e33\scratch")

THUMB_MAX_W = 840
THUMB_MAX_H = 1200


def make_webp_thumb(src_path: Path, dst_path: Path) -> None:
    with Image.open(src_path) as im:
        rgb = im.convert("RGB")
        rgb.thumbnail((THUMB_MAX_W, THUMB_MAX_H), Image.Resampling.LANCZOS)
        rgb.save(dst_path, format="WEBP", quality=84, method=4)


def load_translations() -> dict[str, dict[str, str]]:
    merged: dict[str, dict[str, str]] = {}
    for k in range(1, 5):
        p = SCRATCH_DIR / f"akr_tr_out_{k}.json"
        if not p.exists():
            raise FileNotFoundError(f"缺少翻译批次文件: {p}")
        data = json.loads(p.read_text(encoding="utf-8"))
        for key, val in data.items():
            merged[key] = {
                "title_zh": (val.get("title_zh") or "").strip(),
                "figure_caption_zh": (val.get("figure_caption_zh") or "").strip(),
                "abstract_zh": (val.get("abstract_zh") or "").strip(),
            }
    return merged


def build_index_html(payload: dict[str, Any]) -> str:
    safe_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    return rf"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>AKR 顶会论文主架构图灵感画廊 · 异构知识路由与协同取证</title>
<style>
:root {{
  --bg: #f6f7fb;
  --surface: #ffffff;
  --surface-2: #f1f3f9;
  --glass: rgba(246, 247, 251, 0.90);
  --border: #e4e7f0;
  --border-strong: #cfd6e6;
  --text: #111827;
  --text-2: #4b5563;
  --muted: #6b7280;
  --accent: #4f46e5;
  --accent-soft: #eef2ff;
  --accent-text: #3730a3;
  --teal: #0d9488;
  --teal-soft: #f0fdfa;
  --amber: #b45309;
  --amber-soft: #fffbeb;
  --rose: #be123c;
  --rose-soft: #fff1f2;
  --ink-pill: #111827;
  --ink-pill-text: #ffffff;
  --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.04);
  --shadow-md: 0 8px 24px rgba(15, 23, 42, 0.08);
  --shadow-lg: 0 24px 60px rgba(15, 23, 42, 0.24);
  --radius: 14px;
}}

[data-theme="dark"] {{
  --bg: #0b0f19;
  --surface: #131a2a;
  --surface-2: #1b2438;
  --glass: rgba(11, 15, 25, 0.90);
  --border: #24304a;
  --border-strong: #334366;
  --text: #f3f4f6;
  --text-2: #cbd5e1;
  --muted: #94a3b8;
  --accent: #818cf8;
  --accent-soft: rgba(99, 102, 241, 0.18);
  --accent-text: #c7d2fe;
  --teal: #2dd4bf;
  --teal-soft: rgba(20, 184, 166, 0.16);
  --amber: #fbbf24;
  --amber-soft: rgba(245, 158, 11, 0.16);
  --rose: #fb7185;
  --rose-soft: rgba(244, 63, 94, 0.16);
  --ink-pill: #e2e8f0;
  --ink-pill-text: #0f172a;
  --shadow-sm: 0 1px 3px rgba(0, 0, 0, 0.25);
  --shadow-md: 0 10px 28px rgba(0, 0, 0, 0.42);
  --shadow-lg: 0 24px 60px rgba(0, 0, 0, 0.65);
}}

* {{ box-sizing: border-box; }}
html {{ scroll-behavior: smooth; }}
body {{
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
  -webkit-font-smoothing: antialiased;
  line-height: 1.5;
}}
a {{ color: inherit; }}

/* 顶会专属语义配色（致敬 Top-Conf Figure Gallery） */
.v-ICLR {{ background: #4f46e5; color: #fff; }}
.v-ACL {{ background: #2563eb; color: #fff; }}
.v-NeurIPS {{ background: #e11d48; color: #fff; }}
.v-EMNLP {{ background: #d97706; color: #fff; }}
.v-ICML {{ background: #0d9488; color: #fff; }}
.v-SIGIR {{ background: #9333ea; color: #fff; }}
.v-WWW {{ background: #0284c7; color: #fff; }}
.v-KDD {{ background: #ea580c; color: #fff; }}
.v-NAACL {{ background: #059669; color: #fff; }}
.v-AAAI {{ background: #7c3aed; color: #fff; }}
.v-COLM {{ background: #334155; color: #fff; }}
.v-OTHER {{ background: #475569; color: #fff; }}
.v-ARXIV {{ background: #64748b; color: #fff; }}

/* 顶部品牌区 */
.hero-header {{
  max-width: 1440px;
  margin: 0 auto;
  padding: 24px 24px 14px;
}}
.brand-row {{
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
}}
.brand-left {{
  display: flex;
  align-items: center;
  gap: 14px;
}}
.brand-icon {{
  width: 48px;
  height: 48px;
  border-radius: 14px;
  background: linear-gradient(135deg, #4f46e5 0%, #9333ea 50%, #e11d48 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  font-size: 19px;
  font-weight: 850;
  letter-spacing: -0.04em;
  box-shadow: 0 6px 18px rgba(79, 70, 229, 0.28);
  flex-shrink: 0;
}}
.brand-title {{
  margin: 0;
  font-size: 23px;
  font-weight: 800;
  letter-spacing: -0.02em;
}}
.brand-sub {{
  margin: 3px 0 0;
  font-size: 13.5px;
  color: var(--text-2);
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 5px;
}}
.vc {{ font-weight: 750; }}
.vc-iclr {{ color: #4f46e5; }}
.vc-acl {{ color: #2563eb; }}
.vc-neurips {{ color: #e11d48; }}
.vc-emnlp {{ color: #d97706; }}
.vc-icml {{ color: #0d9488; }}
.vc-sigir {{ color: #9333ea; }}
.vc-www {{ color: #0284c7; }}
.vc-kdd {{ color: #ea580c; }}

.brand-actions {{
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
}}
.btn-util {{
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 7px 13px;
  border-radius: 999px;
  border: 1px solid var(--border);
  background: var(--surface);
  color: var(--text);
  font-size: 12.5px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.15s ease;
}}
.btn-util:hover {{ border-color: var(--accent); color: var(--accent); transform: translateY(-1px); }}
.btn-util.active {{ background: var(--accent); border-color: var(--accent); color: #fff; }}

.stats-row {{
  margin-top: 13px;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
}}
.stat-pill {{
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 5px 12px;
  border-radius: 999px;
  font-size: 12.5px;
  font-weight: 650;
  background: var(--surface);
  border: 1px solid var(--border);
  color: var(--text);
}}
.stat-pill.topc {{ background: var(--accent-soft); border-color: transparent; color: var(--accent-text); }}
.stat-pill.fresh {{ background: var(--teal-soft); border-color: transparent; color: var(--teal); }}
.stat-pill.cite {{ background: var(--amber-soft); border-color: transparent; color: var(--amber); }}
.stat-pill.fav {{ background: var(--rose-soft); border-color: transparent; color: var(--rose); cursor: pointer; }}
.stat-note {{ margin-left: auto; font-size: 12px; color: var(--muted); }}

/* 吸顶毛玻璃 4 维筛选工具栏 */
.toolbar-wrap {{
  position: sticky;
  top: 0;
  z-index: 40;
  background: var(--glass);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border-top: 1px solid var(--border);
  border-bottom: 1px solid var(--border);
  transition: box-shadow 0.2s ease;
}}
.toolbar-wrap.scrolled {{ box-shadow: 0 6px 20px rgba(15, 23, 42, 0.07); }}
.toolbar {{
  max-width: 1440px;
  margin: 0 auto;
  padding: 12px 24px 13px;
  display: flex;
  flex-direction: column;
  gap: 9px;
}}
.search-bar-row {{
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 10px;
}}
.search-box {{
  position: relative;
  flex: 1 1 300px;
  max-width: 520px;
}}
.search-box input {{
  width: 100%;
  padding: 9px 34px 9px 36px;
  border-radius: 999px;
  border: 1px solid var(--border-strong);
  background: var(--surface);
  color: var(--text);
  font-size: 13.5px;
  outline: none;
  transition: border-color 0.15s, box-shadow 0.15s;
}}
.search-box input:focus {{ border-color: var(--accent); box-shadow: 0 0 0 3px var(--accent-soft); }}
.search-ico {{ position: absolute; left: 13px; top: 50%; transform: translateY(-50%); color: var(--muted); font-size: 14px; pointer-events: none; }}
.search-clear {{
  position: absolute; right: 9px; top: 50%; transform: translateY(-50%);
  width: 22px; height: 22px; border-radius: 50%; border: none;
  background: var(--surface-2); color: var(--muted); font-size: 14px;
  cursor: pointer; display: none; align-items: center; justify-content: center;
}}
.search-clear.show {{ display: inline-flex; }}
.search-clear:hover {{ background: var(--border); color: var(--text); }}

.result-summary {{
  font-size: 13px; color: var(--text-2); font-weight: 550;
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 440px;
}}
.result-summary strong {{ color: var(--text); font-weight: 750; }}

.sort-controls {{ margin-left: auto; display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
.sort-label {{ font-size: 12.5px; color: var(--muted); }}
.sort-select {{
  padding: 6px 11px; border-radius: 999px; border: 1px solid var(--border-strong);
  background: var(--surface); color: var(--text); font-size: 12.5px; font-weight: 550;
  cursor: pointer; outline: none;
}}
.btn-reset-mini {{
  padding: 6px 12px; border-radius: 999px; border: 1px solid var(--rose);
  background: var(--rose-soft); color: var(--rose); font-size: 12.5px; font-weight: 600;
  cursor: pointer; display: none;
}}
.btn-reset-mini.show {{ display: inline-flex; }}

.filter-rows {{ display: flex; flex-direction: column; gap: 7px; }}
.filter-line {{ display: flex; flex-wrap: wrap; align-items: center; gap: 6px; }}
.filter-group-inline {{ display: flex; flex-wrap: wrap; align-items: center; gap: 6px; margin-right: 14px; }}
.facet-tag {{
  display: inline-flex; align-items: center; gap: 4px;
  padding: 3px 10px; border-radius: 999px; font-size: 12px; font-weight: 700;
  user-select: none; flex-shrink: 0;
}}
.facet-tag.venue {{ background: var(--accent-soft); color: var(--accent-text); }}
.facet-tag.year {{ background: var(--teal-soft); color: var(--teal); }}
.facet-tag.dim {{ background: var(--amber-soft); color: var(--amber); }}
.facet-tag.pattern {{ background: #f3e8ff; color: #7e22ce; }}
[data-theme="dark"] .facet-tag.pattern {{ background: rgba(168, 85, 247, 0.2); color: #d8b4fe; }}

.pill {{
  display: inline-flex; align-items: center; gap: 4px;
  padding: 4px 10px; border-radius: 999px; border: 1px solid var(--border);
  background: var(--surface); color: var(--text-2); font-size: 12px; font-weight: 550;
  cursor: pointer; transition: all 0.14s ease; white-space: nowrap;
}}
.pill:hover {{ border-color: var(--border-strong); color: var(--text); }}
.pill .cnt {{ font-size: 11px; opacity: 0.65; }}
.pill.active-ink {{ background: var(--ink-pill); border-color: var(--ink-pill); color: var(--ink-pill-text); }}
.pill.active-teal {{ background: var(--teal); border-color: var(--teal); color: #fff; }}
.pill.active-amber {{ background: #d97706; border-color: #d97706; color: #fff; }}
.pill.active-purple {{ background: var(--accent); border-color: var(--accent); color: #fff; }}
.pill.active-ink .cnt, .pill.active-teal .cnt, .pill.active-amber .cnt, .pill.active-purple .cnt {{ opacity: 0.85; }}

/* JS 最短列有序瀑布流 */
.gallery-main {{ max-width: 1440px; margin: 0 auto; padding: 20px 24px 56px; }}
.masonry-grid {{ display: flex; align-items: flex-start; gap: 18px; }}
.masonry-col {{ flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 18px; }}

.card {{
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  overflow: hidden;
  box-shadow: var(--shadow-sm);
  cursor: pointer;
  transition: transform 0.18s ease, box-shadow 0.18s ease, border-color 0.18s ease;
  display: flex;
  flex-direction: column;
}}
.card:hover {{ transform: translateY(-3px); box-shadow: var(--shadow-md); border-color: var(--border-strong); }}
.card.is-award {{ border-color: rgba(225, 29, 72, 0.35); }}

.img-slot {{
  position: relative;
  width: 100%;
  background: #ffffff;
  overflow: hidden;
  border-bottom: 1px solid var(--border);
}}
.img-slot img {{
  width: 100%; height: 100%; display: block; object-fit: contain; background: #ffffff;
  transition: transform 0.28s ease;
}}
.card:hover .img-slot img {{ transform: scale(1.018); }}

.card-ribbon {{
  position: absolute; top: 9px; left: 9px;
  display: inline-flex; align-items: center; gap: 4px;
  padding: 3px 8px; border-radius: 999px;
  font-size: 11px; font-weight: 750;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.16);
}}
.fav-btn-card {{
  position: absolute; top: 9px; right: 9px;
  width: 30px; height: 30px; border-radius: 50%;
  border: 1px solid rgba(255, 255, 255, 0.5);
  background: rgba(15, 23, 42, 0.56); color: #fff; font-size: 14px;
  cursor: pointer; display: inline-flex; align-items: center; justify-content: center;
  opacity: 0; transition: opacity 0.15s ease, transform 0.15s ease, background 0.15s ease;
}}
.card:hover .fav-btn-card, .fav-btn-card.is-fav {{ opacity: 1; }}
.fav-btn-card.is-fav {{ background: #e11d48; border-color: #e11d48; }}
.fav-btn-card:hover {{ transform: scale(1.1); }}

.card-body {{ padding: 12px 14px 13px; display: flex; flex-direction: column; gap: 6px; }}
.card-badges {{ display: flex; flex-wrap: wrap; align-items: center; gap: 5px; }}
.b-chip {{ font-size: 11px; font-weight: 650; padding: 2px 7px; border-radius: 6px; white-space: nowrap; }}
.b-dim {{ background: var(--amber-soft); color: var(--amber); }}
.b-pattern {{ background: var(--surface-2); color: var(--text-2); }}
.b-cite {{ background: var(--accent-soft); color: var(--accent-text); margin-left: auto; }}

.card-title-zh {{
  margin: 0; font-size: 14.2px; font-weight: 750; line-height: 1.4; color: var(--text);
  display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden;
}}
.card-title-en {{
  margin: 0; font-size: 12px; color: var(--muted); line-height: 1.38;
  display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden;
}}
.card-cap-preview {{
  margin: 0; font-size: 12px; color: var(--text-2); line-height: 1.48;
  display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden;
}}
.card.is-featured {{
  border-color: rgba(217, 119, 6, 0.45);
  box-shadow: 0 2px 10px rgba(217, 119, 6, 0.08);
}}
.card.is-featured:hover {{
  border-color: #d97706;
}}
.b-pick {{
  background: linear-gradient(135deg, #f59e0b 0%, #ea580c 100%);
  color: #ffffff;
}}
.card-takeaway {{
  margin: 1px 0 0;
  padding: 6px 8px;
  border-radius: 8px;
  background: var(--amber-soft);
  border-left: 3px solid #d97706;
  font-size: 11.8px;
  line-height: 1.45;
  color: var(--text);
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}}
.facet-tag.pick {{
  background: linear-gradient(135deg, #fef3c7 0%, #ffedd5 100%);
  color: #b45309;
  border: 1px solid rgba(217, 119, 6, 0.25);
}}
[data-theme="dark"] .facet-tag.pick {{
  background: rgba(245, 158, 11, 0.2);
  color: #fbbf24;
}}
.pill.active-gold {{
  background: linear-gradient(135deg, #d97706 0%, #ea580c 100%);
  border-color: #d97706;
  color: #ffffff;
  font-weight: 650;
}}
.pill.active-gold .cnt {{ opacity: 0.9; }}
.stat-pill.pick-stat {{
  background: linear-gradient(135deg, #fef3c7 0%, #ffedd5 100%);
  border: 1px solid rgba(217, 119, 6, 0.35);
  color: #b45309;
  cursor: pointer;
}}
[data-theme="dark"] .stat-pill.pick-stat {{
  background: rgba(245, 158, 11, 0.18);
  color: #fbbf24;
}}
.lb-takeaway-box {{
  padding: 7px 11px;
  border-radius: 9px;
  background: var(--amber-soft);
  border: 1px solid rgba(217, 119, 6, 0.32);
  border-left: 4px solid #d97706;
  font-size: 12.2px;
  line-height: 1.5;
  color: var(--text);
}}
.lb-takeaway-box .tk-head {{
  font-weight: 750;
  color: var(--amber);
  margin-bottom: 3px;
}}

/* 三维科研 Taste 量化评分样式 */
.b-taste-S {{ background: linear-gradient(135deg, #059669 0%, #0d9488 100%); color: #ffffff; font-weight: 800; }}
.b-taste-A {{ background: #4f46e5; color: #ffffff; font-weight: 750; }}
.b-taste-B {{ background: var(--surface-2); color: var(--text-2); border: 1px solid var(--border-strong); }}
.b-taste-C {{ background: var(--rose-soft); color: var(--rose); border: 1px solid rgba(190, 18, 60, 0.28); font-weight: 750; }}
.b-taste-mla {{
  background: var(--surface-2);
  color: var(--text-2);
  font-variant-numeric: tabular-nums;
  font-size: 10.8px;
  font-weight: 650;
}}
.card.is-tier-S {{
  border-color: rgba(5, 150, 105, 0.42);
  box-shadow: 0 2px 10px rgba(5, 150, 105, 0.08);
}}
.card.is-tier-S:hover {{ border-color: #059669; }}
.card-taste-line {{
  margin: 1px 0 0;
  padding: 5px 8px;
  border-radius: 7px;
  background: var(--surface-2);
  border-left: 3px solid var(--teal);
  font-size: 11.6px;
  line-height: 1.44;
  color: var(--text-2);
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}}
.card-taste-line.is-warn {{
  background: var(--rose-soft);
  border-left-color: var(--rose);
  color: var(--text);
}}
.facet-tag.taste {{
  background: linear-gradient(135deg, #d1fae5 0%, #ccfbf1 100%);
  color: #065f46;
  border: 1px solid rgba(5, 150, 105, 0.25);
}}
[data-theme="dark"] .facet-tag.taste {{
  background: rgba(16, 185, 129, 0.2);
  color: #6ee7b7;
}}
.pill.active-emerald {{
  background: linear-gradient(135deg, #059669 0%, #0d9488 100%);
  border-color: #059669;
  color: #ffffff;
  font-weight: 650;
}}
.pill.active-emerald .cnt {{ opacity: 0.9; }}
.pill.active-rose {{
  background: #be123c;
  border-color: #be123c;
  color: #ffffff;
  font-weight: 650;
}}
.pill.active-rose .cnt {{ opacity: 0.9; }}
.stat-pill.taste-s-stat {{
  background: linear-gradient(135deg, #d1fae5 0%, #ccfbf1 100%);
  border: 1px solid rgba(5, 150, 105, 0.35);
  color: #065f46;
  cursor: pointer;
}}
[data-theme="dark"] .stat-pill.taste-s-stat {{
  background: rgba(16, 185, 129, 0.18);
  color: #6ee7b7;
}}

/* 灯箱三维 Taste 评估卡片（默认单行收起，零挤压摘要完整阅读） */
.lb-taste-card {{
  padding: 5px 10px;
  border-radius: 9px;
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-left: 4px solid #0d9488;
  display: flex;
  flex-direction: column;
  gap: 0;
  font-size: 12px;
  line-height: 1.46;
}}
.lb-taste-card.is-open {{
  padding: 8px 11px;
  gap: 6px;
}}
.lb-taste-card.tier-S {{ border-left-color: #059669; background: rgba(16, 185, 129, 0.07); }}
.lb-taste-card.tier-A {{ border-left-color: #4f46e5; background: rgba(79, 70, 229, 0.06); }}
.lb-taste-card.tier-C {{ border-left-color: #be123c; background: rgba(190, 18, 60, 0.06); }}
.lb-taste-head {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 6px;
  cursor: pointer;
  user-select: none;
}}
.lb-taste-title {{
  display: inline-flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 5px;
  font-weight: 800;
  color: var(--text);
  font-size: 12.2px;
}}
.lb-taste-body {{
  display: flex;
  flex-direction: column;
  gap: 6px;
  padding-top: 6px;
  margin-top: 2px;
  border-top: 1px dashed var(--border-strong);
}}
.lb-taste-body.collapsed {{ display: none; }}
.lb-taste-bars {{
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 8px;
}}
.taste-bar-item {{
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 7px;
  padding: 4px 7px;
}}
.taste-bar-top {{
  display: flex;
  justify-content: space-between;
  font-size: 11px;
  font-weight: 700;
  color: var(--text-2);
  margin-bottom: 3px;
}}
.taste-bar-track {{
  height: 5px;
  border-radius: 999px;
  background: var(--border);
  overflow: hidden;
}}
.taste-bar-fill {{ height: 100%; border-radius: 999px; }}
.tb-m {{ background: #4f46e5; }}
.tb-l {{ background: #0d9488; }}
.tb-a {{ background: #d97706; }}
.lb-taste-analogy {{
  color: var(--text);
  font-size: 12.2px;
}}
.lb-taste-notes {{
  display: flex;
  flex-direction: column;
  gap: 3px;
  padding-top: 4px;
  border-top: 1px dashed var(--border-strong);
  color: var(--text-2);
  font-size: 11.8px;
}}
.lb-taste-notes.collapsed {{ display: none; }}
.lb-taste-notes strong {{ color: var(--text); }}
.btn-taste-toggle {{
  border: 1px solid var(--border-strong);
  background: var(--surface);
  color: var(--text-2);
  border-radius: 999px;
  padding: 2px 8px;
  font-size: 11px;
  font-weight: 600;
  cursor: pointer;
}}
.btn-taste-toggle:hover {{ border-color: var(--accent); color: var(--accent); }}

/* 量表弹窗 */
.rubric-dialog {{
  width: min(860px, 94vw);
  max-height: 88vh;
  overflow-y: auto;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 20px 24px;
  box-shadow: var(--shadow-lg);
  color: var(--text);
}}
.rubric-dialog h3 {{ margin: 0 0 10px; font-size: 18px; }}
.rubric-dialog table {{ width: 100%; border-collapse: collapse; font-size: 12.8px; margin: 10px 0 14px; }}
.rubric-dialog th, .rubric-dialog td {{ border: 1px solid var(--border); padding: 7px 9px; text-align: left; vertical-align: top; }}
.rubric-dialog th {{ background: var(--surface-2); font-weight: 700; }}
.card-foot {{
  margin-top: 2px; padding-top: 7px; border-top: 1px dashed var(--border);
  display: flex; align-items: center; justify-content: space-between;
  font-size: 11.5px; color: var(--muted); gap: 8px;
}}
.card-foot-cta {{ color: var(--accent); font-weight: 650; white-space: nowrap; }}

.empty-state {{ text-align: center; padding: 72px 20px; display: none; }}
.empty-state.show {{ display: block; }}
.empty-state .ico {{ font-size: 46px; margin-bottom: 10px; }}
.empty-state p {{ color: var(--text-2); margin: 0 0 18px; font-size: 15px; }}
.btn-primary {{
  display: inline-flex; align-items: center; justify-content: center; gap: 6px;
  padding: 9px 18px; border-radius: 999px; border: none; background: var(--accent);
  color: #fff; font-size: 13.5px; font-weight: 650; cursor: pointer;
}}
.sentinel {{ text-align: center; padding: 24px 0 8px; color: var(--muted); font-size: 13px; }}

/* 增强版高清灯箱 */
.lightbox-backdrop {{
  position: fixed; inset: 0; z-index: 100;
  background: rgba(15, 23, 42, 0.80); backdrop-filter: blur(8px);
  display: none; align-items: center; justify-content: center; padding: 10px;
}}
.lightbox-backdrop.open {{ display: flex; }}

.lightbox-modal {{
  width: min(1780px, 98vw);
  height: 96vh;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 16px;
  box-shadow: var(--shadow-lg);
  overflow: hidden;
  display: grid;
  grid-template-columns: minmax(0, 1.10fr) minmax(540px, 1.05fr);
  position: relative;
  transition: grid-template-columns 0.18s ease;
}}
.lightbox-modal.wide-text {{
  grid-template-columns: minmax(0, 0.70fr) minmax(660px, 1.40fr);
}}
@media (max-width: 1080px) {{
  .lightbox-modal, .lightbox-modal.wide-text {{ grid-template-columns: 1fr; grid-template-rows: 42vh 1fr; height: 96vh; }}
}}

.lb-stage {{
  position: relative; background: #0f172a;
  display: flex; align-items: center; justify-content: center;
  overflow: hidden; user-select: none;
}}
.lb-canvas {{
  width: 100%; height: 100%; display: flex; align-items: center; justify-content: center;
  overflow: hidden; cursor: zoom-in;
}}
.lb-canvas.zoomed {{ cursor: grab; }}
.lb-canvas.dragging {{ cursor: grabbing; }}
.lb-canvas img {{
  max-width: 96%; max-height: 92%; object-fit: contain;
  background: #ffffff; border-radius: 6px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.36);
  transform-origin: center center; transition: transform 0.12s ease-out; will-change: transform;
}}
.lb-canvas.dragging img {{ transition: none; }}

.lb-zoom-bar {{
  position: absolute; bottom: 14px; left: 50%; transform: translateX(-50%);
  display: flex; align-items: center; gap: 4px; padding: 5px 8px; border-radius: 999px;
  background: rgba(15, 23, 42, 0.84); border: 1px solid rgba(255, 255, 255, 0.15);
  color: #fff; font-size: 12px; z-index: 5;
}}
.lb-zoom-bar button {{
  border: none; background: transparent; color: #e2e8f0; padding: 4px 8px;
  border-radius: 999px; cursor: pointer; font-size: 12px; font-weight: 600;
}}
.lb-zoom-bar button:hover {{ background: rgba(255, 255, 255, 0.16); color: #fff; }}
.lb-zoom-pct {{ min-width: 44px; text-align: center; font-variant-numeric: tabular-nums; color: #93c5fd; font-weight: 700; }}

.lb-nav-btn {{
  position: absolute; top: 50%; transform: translateY(-50%);
  width: 40px; height: 40px; border-radius: 50%;
  border: 1px solid rgba(255, 255, 255, 0.22);
  background: rgba(15, 23, 42, 0.72); color: #fff; font-size: 20px;
  cursor: pointer; display: inline-flex; align-items: center; justify-content: center; z-index: 6;
}}
.lb-nav-btn:hover {{ background: rgba(79, 70, 229, 0.92); }}
.lb-nav-prev {{ left: 12px; }}
.lb-nav-next {{ right: 12px; }}
.lb-nav-btn:disabled {{ opacity: 0.28; cursor: not-allowed; }}

.lb-hd-badge {{
  position: absolute; top: 12px; left: 12px; padding: 4px 10px; border-radius: 999px;
  background: rgba(15, 23, 42, 0.78); color: #e2e8f0; font-size: 11.5px; font-weight: 600; z-index: 5;
}}

.lb-sidebar {{
  display: flex; flex-direction: column; height: 100%; overflow-y: auto;
  padding: 14px 20px 14px; gap: 8px; background: var(--surface);
}}
.lb-top-row {{ display: flex; align-items: flex-start; justify-content: space-between; gap: 10px; }}
.lb-badges {{ display: flex; flex-wrap: wrap; gap: 5px; }}
.lb-close {{
  width: 30px; height: 30px; border-radius: 50%; border: 1px solid var(--border);
  background: var(--surface-2); color: var(--text); font-size: 18px; cursor: pointer;
  flex-shrink: 0; display: inline-flex; align-items: center; justify-content: center;
}}
.lb-close:hover {{ background: var(--rose-soft); color: var(--rose); border-color: var(--rose); }}

.lb-title {{ margin: 0; font-size: 16.5px; font-weight: 800; line-height: 1.32; color: var(--text); word-break: break-word; }}
.lb-title-sub {{ margin: -3px 0 0; font-size: 12.5px; color: var(--accent); font-weight: 650; line-height: 1.36; }}
.lb-authors {{
  margin: 0; font-size: 11.8px; color: var(--muted); line-height: 1.42;
  display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden;
  cursor: pointer;
}}
.lb-authors.expanded {{ display: block; -webkit-line-clamp: unset; }}

/* 摘要 + 图注卡片（全展开无内层滚动条，尽量一屏看完） */
.abstract-box {{
  border: 1px solid var(--border); border-radius: 12px; background: var(--bg);
  padding: 10px 14px; display: flex; flex-direction: column; gap: 8px;
  flex: 1 0 auto;
}}
.abstract-head {{ display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap; }}
.abstract-source-tag {{ font-size: 12px; font-weight: 750; color: var(--accent-text); }}
.abstract-btns {{ display: flex; align-items: center; gap: 6px; }}
.btn-lang-toggle {{
  display: inline-flex; align-items: center; gap: 5px; padding: 5px 12px; border-radius: 999px;
  border: 1px solid var(--accent); background: var(--accent); color: #fff;
  font-size: 12px; font-weight: 650; cursor: pointer; transition: all 0.15s ease;
}}
.btn-lang-toggle:hover {{ opacity: 0.9; transform: translateY(-1px); }}
.btn-lang-toggle.is-zh {{ background: var(--teal); border-color: var(--teal); }}
.btn-copy-abs {{
  padding: 5px 9px; border-radius: 999px; border: 1px solid var(--border-strong);
  background: var(--surface); color: var(--text-2); font-size: 11.5px; cursor: pointer;
}}
.btn-copy-abs:hover {{ border-color: var(--accent); color: var(--accent); }}

.caption-block {{
  padding: 8px 11px; border-radius: 8px; background: var(--surface);
  border-left: 3px solid var(--accent); font-size: 13.5px; line-height: 1.52; color: var(--text-2);
}}
.caption-block strong {{ color: var(--text); }}
.abstract-text {{
  margin: 0; font-size: 16px; line-height: 1.72; color: var(--text);
  white-space: pre-wrap;
}}

.lb-actions {{ margin-top: auto; padding-top: 4px; display: flex; flex-wrap: wrap; gap: 6px; }}
.lb-btn {{
  display: inline-flex; align-items: center; justify-content: center; gap: 5px;
  padding: 6px 11px; border-radius: 9px; border: 1px solid var(--border-strong);
  background: var(--surface); color: var(--text); font-size: 12px; font-weight: 600;
  text-decoration: none; cursor: pointer; transition: all 0.15s ease;
}}
.lb-btn:hover {{ border-color: var(--accent); color: var(--accent); }}
.lb-btn.primary {{ background: var(--accent); border-color: var(--accent); color: #fff; }}
.lb-btn.primary:hover {{ opacity: 0.92; color: #fff; }}
.lb-btn.fav-active {{ background: var(--rose-soft); border-color: var(--rose); color: var(--rose); }}

.toast {{
  position: fixed; bottom: 24px; right: 24px; z-index: 200;
  padding: 10px 16px; border-radius: 10px; background: #111827; color: #fff;
  font-size: 13px; font-weight: 600; box-shadow: var(--shadow-md);
  opacity: 0; transform: translateY(10px); pointer-events: none; transition: all 0.2s ease;
}}
.toast.show {{ opacity: 1; transform: translateY(0); }}

.site-footer {{
  max-width: 1440px; margin: 0 auto; padding: 24px 24px 48px;
  border-top: 1px solid var(--border); color: var(--muted); font-size: 12.5px;
  display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 20px;
}}
.site-footer h4 {{ margin: 0 0 8px; color: var(--text); font-size: 13.5px; }}
.site-footer p {{ margin: 0 0 6px; line-height: 1.65; }}
</style>
</head>
<body>

<header class="hero-header">
  <div class="brand-row">
    <div class="brand-left">
      <div class="brand-icon">AKR</div>
      <div>
        <h1 class="brand-title">AKR 顶会论文主架构图灵感画廊</h1>
        <p class="brand-sub">
          专为异构知识路由与协同取证（AKR）精选 · 216-DPI 论文主架构图 ·
          <span class="vc vc-iclr">ICLR</span>·<span class="vc vc-acl">ACL</span>·<span class="vc vc-emnlp">EMNLP</span>·<span class="vc vc-neurips">NeurIPS</span>·<span class="vc vc-icml">ICML</span>·<span class="vc vc-www">WWW</span>·<span class="vc vc-sigir">SIGIR</span>·<span class="vc vc-kdd">KDD</span>
        </p>
      </div>
    </div>
    <div class="brand-actions">
      <button class="btn-util" id="btn-taste-s" title="一键筛选 S 级（14–15分）科研品味典范论文">🏆 S级典范 (<span id="taste-s-btn">0</span>)</button>
      <button class="btn-util" id="btn-pick-all" title="一键筛选 18 篇 AKR 重点借鉴论文">⭐ 重点借鉴 (<span id="pick-count-btn">0</span>)</button>
      <button class="btn-util" id="btn-rubric" title="查看三维科研 Taste 量化评分规则与全库统计">📐 评分量表</button>
      <button class="btn-util" id="btn-fav-only" title="仅查看已收藏的主架构图">☆ 仅看收藏 (<span id="fav-count-btn">0</span>)</button>
      <button class="btn-util" id="btn-export-md" title="导出当前筛选结果为 Markdown 灵感笔记">导出 Markdown</button>
      <button class="btn-util" id="btn-export-csv" title="导出当前筛选结果为 CSV 表格">导出 CSV</button>
      <button class="btn-util" id="btn-theme" title="切换深色/浅色主题">🌙 深色</button>
    </div>
  </div>
  <div class="stats-row" id="global-stats"></div>
</header>

<div class="toolbar-wrap" id="toolbar-wrap">
  <div class="toolbar">
    <div class="search-bar-row">
      <div class="search-box">
        <span class="search-ico">🔍</span>
        <input id="search-input" type="search" placeholder="搜索论文中英文标题、摘要、图注、作者或方法名（如 Self-RAG / GraphRAG / routing / sufficiency / memory）…" autocomplete="off" />
        <button class="search-clear" id="search-clear" title="清除搜索">×</button>
      </div>
      <div class="result-summary" id="result-summary"></div>
      <div class="sort-controls">
        <span class="sort-label">排序</span>
        <select class="sort-select" id="sort-select">
          <option value="rank">综合推荐（顶会+AKR 相关性）</option>
          <option value="taste_desc">🏆 科研 Taste 总分降序 (15→3)</option>
          <option value="taste_m">动机破框分降序 (M)</option>
          <option value="taste_l">逻辑直觉分降序 (L)</option>
          <option value="taste_a">架构审美分降序 (A)</option>
          <option value="taste_asc">⚠️ 避坑警示优先 (低分→高分)</option>
          <option value="year">年份最新优先</option>
          <option value="cite">学术引用量降序</option>
          <option value="venue">按顶会分组</option>
          <option value="title">标题 A–Z</option>
        </select>
        <button class="btn-reset-mini" id="btn-reset-top">重置筛选</button>
      </div>
    </div>

    <div class="filter-rows">
      <div class="filter-line" id="row-taste"></div>
      <div class="filter-line" id="row-pick"></div>
      <div class="filter-line" id="row-venue"></div>
      <div class="filter-line">
        <div class="filter-group-inline" id="row-year"></div>
        <div class="filter-group-inline" id="row-dim"></div>
      </div>
      <div class="filter-line" id="row-pattern"></div>
    </div>
  </div>
</div>

<main class="gallery-main">
  <div class="masonry-grid" id="masonry-grid"></div>
  <div class="empty-state" id="empty-state">
    <div class="ico">🔍</div>
    <p>没有符合当前条件的论文主架构图，试试切换顶会、AKR 维度或关键词。</p>
    <button class="btn-primary" id="btn-reset-empty">重置全部筛选</button>
  </div>
  <div class="sentinel" id="sentinel"></div>
</main>

<footer class="site-footer">
  <div>
    <h4>关于本 AKR 灵感画廊</h4>
    <p>本画廊面向 <strong>AKR（异构知识面跨面知识路由与协同取证）</strong> 方法设计与论文绘图灵感，直接从 <code>ICLR / ACL / EMNLP / NeurIPS / ICML / SIGIR / WWW / KDD / NAACL / COLM / AAAI</code> 等顶会与高影响前沿论文 PDF 以 216 DPI 提取主方法架构图（Figure 1/2），并经 100% 逐张人工视觉巡检，彻底过滤无关领域、纯实验曲线与 GitHub 工程概念图。</p>
    <p>支持离线双击 <code>index.html</code> 免服务浏览，亦可直接部署至 GitHub Pages。论文与架构图版权归原作者及会议所有。</p>
  </div>
  <div>
    <h4>高频使用技巧</h4>
    <p>• 点开任意主架构图可<strong>滚轮缩放（最高 400%）并拖拽细看模块设计</strong>，右侧同步呈现原图 Caption 与官方论文摘要。</p>
    <p>• 点击摘要右上角<strong>「切换中文摘要」</strong>按钮，即可一键将论文标题、主图图注与全文摘要切换为流畅的学术简体中文对照阅读。</p>
    <p>• 键盘快捷键：<code>←</code>/<code>→</code> 切上下篇，<code>+</code>/<code>-</code>/<code>0</code> 缩放，<code>Esc</code> 关闭；支持一键复制 <strong>BibTeX</strong> 与导出筛选子集。</p>
  </div>
</footer>

<div class="lightbox-backdrop" id="lightbox" role="dialog" aria-modal="true" aria-label="论文主架构图详情">
  <div class="lightbox-modal">
    <div class="lb-stage">
      <div class="lb-hd-badge" id="lb-hd-badge"></div>
      <button class="lb-nav-btn lb-nav-prev" id="lb-prev" title="上一张 (←)">‹</button>
      <div class="lb-canvas" id="lb-canvas">
        <img id="lb-img" src="" alt="" draggable="false" />
      </div>
      <button class="lb-nav-btn lb-nav-next" id="lb-next" title="下一张 (→)">›</button>
      <div class="lb-zoom-bar">
        <button id="zoom-out" title="缩小 (-)">－</button>
        <span class="lb-zoom-pct" id="zoom-pct">100%</span>
        <button id="zoom-in" title="放大 (+)">＋</button>
        <button id="zoom-fit" title="适应窗口 (0)">适应</button>
        <button id="zoom-200" title="放大 200% 看清图内细节">200%</button>
      </div>
    </div>

    <aside class="lb-sidebar">
      <div class="lb-top-row">
        <div class="lb-badges" id="lb-badges"></div>
        <button class="lb-close" id="lb-close" title="关闭 (Esc)">×</button>
      </div>
      <h2 class="lb-title" id="lb-title"></h2>
      <p class="lb-title-sub" id="lb-title-sub"></p>
      <p class="lb-authors" id="lb-authors"></p>

      <div class="lb-takeaway-box" id="lb-takeaway" style="display:none;"></div>
      <div class="lb-taste-card" id="lb-taste" style="display:none;"></div>

      <section class="abstract-box">
        <div class="abstract-head">
          <span class="abstract-source-tag" id="lb-abs-source"></span>
          <div class="abstract-btns">
            <button class="btn-lang-toggle" id="btn-abs-lang">切换中文摘要</button>
            <button class="btn-copy-abs" id="btn-wide-text" title="进一步加宽右侧摘要栏">加宽阅读</button>
            <button class="btn-copy-abs" id="btn-copy-abs" title="复制当前摘要">复制</button>
          </div>
        </div>
        <div class="caption-block" id="lb-caption"></div>
        <p class="abstract-text" id="lb-abs-text"></p>
      </section>

      <div class="lb-actions">
        <a class="lb-btn primary" id="lb-download" href="#" download>⬇ 下载原图</a>
        <a class="lb-btn" id="lb-arxiv" href="#" target="_blank" rel="noopener">arXiv 主页 ↗</a>
        <a class="lb-btn" id="lb-pdf" href="#" target="_blank" rel="noopener">论文 PDF ↗</a>
        <button class="lb-btn" id="lb-copy-bib">复制 BibTeX</button>
        <a class="lb-btn" id="lb-raw" href="#" target="_blank" rel="noopener">新标签看原图</a>
        <button class="lb-btn" id="lb-fav">☆ 收藏</button>
      </div>
    </aside>
  </div>
</div>

<div class="lightbox-backdrop" id="rubric-modal" role="dialog" aria-modal="true" aria-label="三维科研 Taste 量化评分量表">
  <div class="rubric-dialog">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;">
      <h3>📐 三维科研 Taste 量化评分量表（3 维 × 1–5 分 = 15 分）</h3>
      <button class="lb-close" id="rubric-close" title="关闭">×</button>
    </div>
    <p style="margin:0 0 8px;font-size:13px;color:var(--text-2);">
      全部 174 篇论文均结合<strong>中英文完整摘要、图注与 216-DPI 真实主架构图</strong>逐篇评审，采用 12 批轮转分层同分布抽样消除批次偏移（12 批均值收敛于 9.33–10.53，全库均值 9.84/15，SD=2.90）。
    </p>
    <table>
      <thead>
        <tr>
          <th style="width:15%;">检视维度</th>
          <th style="width:27%;">核心拷问</th>
          <th style="width:20%;">5 分（典范）</th>
          <th style="width:19%;">3 分（顶会基准线）</th>
          <th style="width:19%;">1–2 分（避坑警示）</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>动机检视 (M)</strong><br/>破框洞察</td>
          <td>在既有框架内硬卷技巧，还是发现“理所当然却不合理”的默认假设？</td>
          <td>质疑人为研究框架或盲区，提出全新问题定义/视角</td>
          <td>针对公认已知痛点在旧框架内做扎实优化</td>
          <td>跟风嫁接热门技术、打补丁或纯概念拼贴</td>
        </tr>
        <tr>
          <td><strong>逻辑检视 (L)</strong><br/>直觉迁移</td>
          <td>拿掉花哨术语，能否用大白话或朴素生活例子讲清为何必然有效？</td>
          <td>迁移现实/跨学科已被反复验证的高置信机制，极自然</td>
          <td>逻辑合理但依赖复杂训练技巧、启发式阈值或公式</td>
          <td>术语包装重、生造多步规则、去名词后因果牵强</td>
        </tr>
        <tr>
          <td><strong>审美检视 (A)</strong><br/>主图极简</td>
          <td>把所有模块放进主图，去掉任一个因果链会不会立刻断掉？</td>
          <td>构图极简克制、因果流向一眼看穿、零冗余模块</td>
          <td>标准顶会流程/管线图，文字略密或含次要辅助框</td>
          <td>堆满松散模块/文字墙/无关卡通，甚至图内错拼</td>
        </tr>
      </tbody>
    </table>
    <p style="margin:0;font-size:12.5px;color:var(--text-2);">
      <strong>评级划分：</strong>
      🏆 <strong>S 级典范（14–15 分）</strong> ·
      ✨ <strong>A 级佳作（12–13 分）</strong> ·
      📘 <strong>B 级扎实（9–11 分）</strong> ·
      ⚠️ <strong>C 级警示（≤8 分）</strong>。可在主界面顶部直接按评级筛选或按总分 / 单维分数排序。
    </p>
  </div>
</div>

<div class="toast" id="toast"></div>

<script>
window.__AKR_GALLERY_DATA__ = {safe_json};
</script>
<script>
(function() {{
  const DATA = window.__AKR_GALLERY_DATA__;
  const ALL = DATA.records || [];

  const TASTE_TIERS = [
    {{ v: "S", label: "🏆 S级典范 (14-15)", cls: "active-emerald" }},
    {{ v: "A", label: "✨ A级佳作 (12-13)", cls: "active-purple" }},
    {{ v: "B", label: "📘 B级扎实 (9-11)", cls: "active-ink" }},
    {{ v: "C", label: "⚠️ C级警示 (≤8)", cls: "active-rose" }},
  ];
  const PICK_GROUPS = ["方向1 · 缺口状态机", "方向2 · 轨迹成本与效用", "方向3 · 跨面协同与仲裁", "主图画法与标杆"];
  const VENUE_ORDER = ["ACL", "ICLR", "EMNLP", "NeurIPS", "ICML", "WWW", "SIGIR", "KDD", "NAACL", "COLM", "AAAI", "CIKM/WSDM/TACL", "arXiv 前沿"];
  const YEARS = ["2026", "2025", "2024", "2023", "toponly"];
  const AKR_DIMS = ["跨面与多源路由", "表格×图×文档协同", "Agentic RAG 与多跳取证", "认识边界与验证抗噪", "记忆路由与上下文控制", "多智能体与工具编排"];
  const PATTERNS = ["主架构与框架图", "路由与决策流", "协同取证管线", "系统综述与分类图", "动机与范式对比"];

  const state = {{
    taste: "",
    pick: "",
    venue: "",
    year: "",
    dim: "",
    pattern: "",
    q: "",
    sort: "rank",
    favOnly: false,
    absLang: "en",
    tasteNotesOpen: false,
    favs: new Set(JSON.parse(localStorage.getItem("akr_topconf_favs_v1") || "[]")),
    filtered: [],
    renderedCount: 0,
    batchSize: 48,
    currentIdx: -1,
    zoom: 1, panX: 0, panY: 0, dragging: false, dragStartX: 0, dragStartY: 0
  }};

  if ((localStorage.getItem("akr_topconf_theme_v1") || "light") === "dark") {{
    document.documentElement.setAttribute("data-theme", "dark");
  }}

  const $ = (id) => document.getElementById(id);
  const gridEl = $("masonry-grid");
  const searchInput = $("search-input");
  const searchClear = $("search-clear");
  const sortSelect = $("sort-select");
  const resultSummary = $("result-summary");
  const emptyState = $("empty-state");
  const sentinel = $("sentinel");
  const lightbox = $("lightbox");
  const lbCanvas = $("lb-canvas");
  const lbImg = $("lb-img");
  const toastEl = $("toast");

  function showToast(msg) {{
    toastEl.textContent = msg;
    toastEl.classList.add("show");
    clearTimeout(showToast._t);
    showToast._t = setTimeout(() => toastEl.classList.remove("show"), 2000);
  }}

  function esc(str) {{
    return String(str || "").replace(/[&<>"']/g, (s) => ({{ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }}[s]));
  }}

  function venueClass(v) {{
    if (["ICLR","ACL","NeurIPS","EMNLP","ICML","SIGIR","WWW","KDD","NAACL","AAAI","COLM"].includes(v)) return "v-" + v;
    if (v === "arXiv 前沿") return "v-ARXIV";
    return "v-OTHER";
  }}

  function saveFavs() {{
    localStorage.setItem("akr_topconf_favs_v1", JSON.stringify([...state.favs]));
    $("fav-count-btn").textContent = String(state.favs.size);
    const el = $("stat-fav-num");
    if (el) el.textContent = String(state.favs.size);
  }}

  function readUrlState() {{
    const sp = new URLSearchParams(location.search);
    state.taste = sp.get("t") || "";
    state.pick = sp.get("pick") || "";
    state.venue = sp.get("v") || "";
    state.year = sp.get("y") || "";
    state.dim = sp.get("d") || "";
    state.pattern = sp.get("p") || "";
    state.q = sp.get("q") || "";
    state.sort = sp.get("s") || "rank";
    state.favOnly = sp.get("fav") === "1";
    searchInput.value = state.q;
    sortSelect.value = state.sort;
  }}

  function writeUrlState(hashId) {{
    const sp = new URLSearchParams();
    if (state.taste) sp.set("t", state.taste);
    if (state.pick) sp.set("pick", state.pick);
    if (state.venue) sp.set("v", state.venue);
    if (state.year) sp.set("y", state.year);
    if (state.dim) sp.set("d", state.dim);
    if (state.pattern) sp.set("p", state.pattern);
    if (state.q.trim()) sp.set("q", state.q.trim());
    if (state.sort && state.sort !== "rank") sp.set("s", state.sort);
    if (state.favOnly) sp.set("fav", "1");
    const qs = sp.toString();
    const hash = hashId ? "#f=" + encodeURIComponent(hashId) : "";
    try {{ history.replaceState(null, "", location.pathname + (qs ? "?" + qs : "") + hash); }} catch (e) {{}}
  }}

  function renderGlobalStats() {{
    const topCnt = ALL.filter((x) => x.venue !== "arXiv 前沿").length;
    const recent25 = ALL.filter((x) => x.venue_year >= 2025).length;
    const highCite = ALL.filter((x) => x.citations >= 50).length;
    const pickCnt = ALL.filter((x) => Boolean(x.featured_group)).length;
    const sCnt = ALL.filter((x) => x.taste_tier === "S").length;
    const meanTaste = DATA.taste_stats ? DATA.taste_stats.mean_total : (ALL.reduce((acc, x) => acc + (x.taste_total || 0), 0) / Math.max(1, ALL.length)).toFixed(2);
    $("pick-count-btn").textContent = String(pickCnt);
    $("taste-s-btn").textContent = String(sCnt);
    $("global-stats").innerHTML = `
      <span class="stat-pill">共 <strong>${{ALL.length}}</strong> 张 AKR 论文主架构图</span>
      <span class="stat-pill taste-s-stat" id="stat-taste-s-pill" title="点击一键筛选 S 级科研品味典范">🏆 S级典范 <strong>${{sCnt}}</strong> 篇 · 均分 ${{meanTaste}}/15</span>
      <span class="stat-pill pick-stat" id="stat-pick-pill" title="点击一键查看全部重点借鉴论文">⭐ 重点借鉴 <strong>${{pickCnt}}</strong> 篇</span>
      <span class="stat-pill topc">🏛 已确认顶会 ${{topCnt}} 篇（${{Math.round(topCnt * 100 / Math.max(1, ALL.length))}}%）</span>
      <span class="stat-pill fresh">✨ 2025–2026 前沿 ${{recent25}} 篇</span>
      <span class="stat-pill cite">🔥 高引标杆（50+ 引用）${{highCite}} 篇</span>
      <span class="stat-pill fav" id="stat-fav-pill">♥ 已收藏 <span id="stat-fav-num">${{state.favs.size}}</span></span>
      <span class="stat-note">216-DPI 论文 PDF 精准提取 · 100% 图文三维 Taste 量化评分</span>
    `;
    $("stat-taste-s-pill").onclick = () => {{ state.taste = state.taste === "S" ? "" : "S"; applyFilters(); }};
    $("stat-pick-pill").onclick = () => {{ state.pick = state.pick === "all" ? "" : "all"; applyFilters(); }};
    $("stat-fav-pill").onclick = () => {{ state.favOnly = !state.favOnly; applyFilters(); }};
    saveFavs();
  }}

  function renderFilters() {{
    const vc = {{}}, dc = {{}}, pc = {{}}, pkc = {{}}, tc = {{}};
    let totalPick = 0;
    ALL.forEach((r) => {{
      vc[r.venue] = (vc[r.venue] || 0) + 1;
      dc[r.akr_dim] = (dc[r.akr_dim] || 0) + 1;
      pc[r.pattern] = (pc[r.pattern] || 0) + 1;
      if (r.taste_tier) tc[r.taste_tier] = (tc[r.taste_tier] || 0) + 1;
      if (r.featured_group) {{
        pkc[r.featured_group] = (pkc[r.featured_group] || 0) + 1;
        totalPick += 1;
      }}
    }});

    $("row-taste").innerHTML =
      `<span class="facet-tag taste">★ 科研 Taste</span>` +
      `<button class="pill ${{state.taste === "" ? "active-ink" : ""}}" data-k="taste" data-v="">全部</button>` +
      TASTE_TIERS.filter((t) => tc[t.v]).map((t) =>
        `<button class="pill ${{state.taste === t.v ? t.cls : ""}}" data-k="taste" data-v="${{t.v}}">${{t.label}} <span class="cnt">${{tc[t.v]}}</span></button>`
      ).join("");

    $("row-pick").innerHTML =
      `<span class="facet-tag pick">★ 重点借鉴</span>` +
      `<button class="pill ${{state.pick === "" ? "active-ink" : ""}}" data-k="pick" data-v="">全部</button>` +
      `<button class="pill ${{state.pick === "all" ? "active-gold" : ""}}" data-k="pick" data-v="all">⭐ 全部重点借鉴 <span class="cnt">${{totalPick}}</span></button>` +
      PICK_GROUPS.filter((g) => pkc[g]).map((g) =>
        `<button class="pill ${{state.pick === g ? "active-gold" : ""}}" data-k="pick" data-v="${{esc(g)}}">${{esc(g)}} <span class="cnt">${{pkc[g]}}</span></button>`
      ).join("");

    $("row-venue").innerHTML =
      `<span class="facet-tag venue">● 顶会</span>` +
      `<button class="pill ${{state.venue === "" ? "active-ink" : ""}}" data-k="venue" data-v="">全部</button>` +
      VENUE_ORDER.filter((v) => vc[v]).map((v) =>
        `<button class="pill ${{state.venue === v ? "active-ink" : ""}}" data-k="venue" data-v="${{esc(v)}}">${{esc(v)}} <span class="cnt">${{vc[v]}}</span></button>`
      ).join("");

    $("row-year").innerHTML =
      `<span class="facet-tag year">● 年份</span>` +
      `<button class="pill ${{state.year === "" ? "active-teal" : ""}}" data-k="year" data-v="">全部</button>` +
      YEARS.map((y) => {{
        const lbl = y === "toponly" ? "仅看顶会录用" : y;
        return `<button class="pill ${{state.year === y ? "active-teal" : ""}}" data-k="year" data-v="${{y}}">${{lbl}}</button>`;
      }}).join("");

    $("row-dim").innerHTML =
      `<span class="facet-tag dim">● AKR 维度</span>` +
      `<button class="pill ${{state.dim === "" ? "active-amber" : ""}}" data-k="dim" data-v="">全部</button>` +
      AKR_DIMS.filter((d) => dc[d]).map((d) =>
        `<button class="pill ${{state.dim === d ? "active-amber" : ""}}" data-k="dim" data-v="${{esc(d)}}">${{esc(d)}} <span class="cnt">${{dc[d]}}</span></button>`
      ).join("");

    $("row-pattern").innerHTML =
      `<span class="facet-tag pattern">● 图型</span>` +
      `<button class="pill ${{state.pattern === "" ? "active-purple" : ""}}" data-k="pattern" data-v="">全部</button>` +
      PATTERNS.filter((p) => pc[p]).map((p) =>
        `<button class="pill ${{state.pattern === p ? "active-purple" : ""}}" data-k="pattern" data-v="${{esc(p)}}">${{esc(p)}} <span class="cnt">${{pc[p]}}</span></button>`
      ).join("");

    document.querySelectorAll(".filter-rows .pill").forEach((btn) => {{
      btn.onclick = () => {{
        const k = btn.dataset.k, v = btn.dataset.v;
        state[k] = state[k] === v ? "" : v;
        applyFilters();
      }};
    }});
  }}

  function applyFilters(keepHash) {{
    const q = state.q.trim().toLowerCase();
    const tokens = q ? q.split(/\s+/).filter(Boolean) : [];

    let list = ALL.filter((r) => {{
      if (state.taste && r.taste_tier !== state.taste) return false;
      if (state.pick) {{
        if (state.pick === "all") {{
          if (!r.featured_group) return false;
        }} else if (r.featured_group !== state.pick) {{
          return false;
        }}
      }}
      if (state.venue && r.venue !== state.venue) return false;
      if (state.year) {{
        if (state.year === "toponly") {{
          if (r.venue === "arXiv 前沿") return false;
        }} else if (String(r.venue_year) !== state.year) {{
          return false;
        }}
      }}
      if (state.dim && r.akr_dim !== state.dim) return false;
      if (state.pattern && r.pattern !== state.pattern) return false;
      if (state.favOnly && !state.favs.has(r.id)) return false;
      if (tokens.length) {{
        for (const tk of tokens) {{
          if (!r._search.includes(tk)) return false;
        }}
      }}
      return true;
    }});

    if (state.taste && state.sort === "rank") {{
      list.sort((a, b) => (b.taste_total || 0) - (a.taste_total || 0) || (b.citations || 0) - (a.citations || 0) || a.rank - b.rank);
    }} else if (state.pick && state.sort === "rank") {{
      list.sort((a, b) => PICK_GROUPS.indexOf(a.featured_group) - PICK_GROUPS.indexOf(b.featured_group) || (b.taste_total || 0) - (a.taste_total || 0) || a.rank - b.rank);
    }} else if (state.sort === "rank") list.sort((a, b) => a.rank - b.rank);
    else if (state.sort === "taste_desc") list.sort((a, b) => (b.taste_total || 0) - (a.taste_total || 0) || (b.score_motivation || 0) - (a.score_motivation || 0) || (b.citations || 0) - (a.citations || 0) || a.rank - b.rank);
    else if (state.sort === "taste_m") list.sort((a, b) => (b.score_motivation || 0) - (a.score_motivation || 0) || (b.taste_total || 0) - (a.taste_total || 0) || a.rank - b.rank);
    else if (state.sort === "taste_l") list.sort((a, b) => (b.score_logic || 0) - (a.score_logic || 0) || (b.taste_total || 0) - (a.taste_total || 0) || a.rank - b.rank);
    else if (state.sort === "taste_a") list.sort((a, b) => (b.score_aesthetics || 0) - (a.score_aesthetics || 0) || (b.taste_total || 0) - (a.taste_total || 0) || a.rank - b.rank);
    else if (state.sort === "taste_asc") list.sort((a, b) => (a.taste_total || 0) - (b.taste_total || 0) || (a.score_aesthetics || 0) - (b.score_aesthetics || 0) || a.rank - b.rank);
    else if (state.sort === "year") list.sort((a, b) => b.venue_year - a.venue_year || b.citations - a.citations || a.rank - b.rank);
    else if (state.sort === "cite") list.sort((a, b) => b.citations - a.citations || a.rank - b.rank);
    else if (state.sort === "venue") list.sort((a, b) => VENUE_ORDER.indexOf(a.venue) - VENUE_ORDER.indexOf(b.venue) || b.venue_year - a.venue_year);
    else if (state.sort === "title") list.sort((a, b) => a.title.localeCompare(b.title));

    state.filtered = list;
    renderFilters();
    updateSummary();
    if (!keepHash) writeUrlState(null);
    rebuildMasonry();
  }}

  function updateSummary() {{
    const hasFilter = Boolean(state.taste || state.pick || state.venue || state.year || state.dim || state.pattern || state.q.trim() || state.favOnly);
    searchClear.classList.toggle("show", Boolean(state.q.trim()));
    $("btn-reset-top").classList.toggle("show", hasFilter);
    $("btn-taste-s").classList.toggle("active", state.taste === "S");
    $("btn-pick-all").classList.toggle("active", Boolean(state.pick));
    $("btn-fav-only").classList.toggle("active", state.favOnly);

    const parts = [];
    if (state.taste) parts.push("Taste " + state.taste + "级");
    if (state.pick) parts.push(state.pick === "all" ? "⭐ 重点借鉴" : "⭐ " + state.pick);
    if (state.venue) parts.push(state.venue);
    if (state.year) parts.push(state.year === "toponly" ? "仅顶会" : state.year);
    if (state.dim) parts.push(state.dim);
    if (state.pattern) parts.push(state.pattern);
    if (state.favOnly) parts.push("收藏");
    if (state.q.trim()) parts.push("“" + state.q.trim() + "”");

    resultSummary.innerHTML = parts.length
      ? `<strong>${{state.filtered.length}}</strong> 张 · ${{esc(parts.join(" · "))}}`
      : `<strong>${{state.filtered.length}}</strong> / ${{ALL.length}} 张`;
  }}

  function getColCount() {{
    const w = window.innerWidth;
    if (w >= 1220) return 4;
    if (w >= 900) return 3;
    if (w >= 600) return 2;
    return 1;
  }}

  let colEls = [], colHeights = [];

  function rebuildMasonry() {{
    gridEl.innerHTML = "";
    state.renderedCount = 0;
    if (!state.filtered.length) {{
      emptyState.classList.add("show");
      sentinel.textContent = "";
      return;
    }}
    emptyState.classList.remove("show");
    const nCols = getColCount();
    colEls = [];
    colHeights = new Array(nCols).fill(0);
    for (let i = 0; i < nCols; i++) {{
      const c = document.createElement("div");
      c.className = "masonry-col";
      gridEl.appendChild(c);
      colEls.push(c);
    }}
    renderNextBatch();
  }}

  function buildCard(rec, idx) {{
    const art = document.createElement("article");
    const isAward = ["Oral", "Spotlight", "Best Paper"].includes(rec.venue_tier);
    const isFeatured = Boolean(rec.featured_group);
    const isTierS = rec.taste_tier === "S";
    art.className = "card" + (isFeatured ? " is-featured" : "") + (isTierS ? " is-tier-S" : "") + (isAward ? " is-award" : "");
    art.tabIndex = 0;
    art.setAttribute("role", "button");

    const isFav = state.favs.has(rec.id);
    const tierTxt = rec.venue_tier ? " · " + rec.venue_tier : "";
    const tasteChip = rec.taste_tier
      ? `<span class="b-chip b-taste-${{esc(rec.taste_tier)}}" title="科研品味总分 ${{rec.taste_total}}/15（动机${{rec.score_motivation}}·逻辑${{rec.score_logic}}·审美${{rec.score_aesthetics}}）">${{esc(rec.taste_tier)}} · ${{rec.taste_total}}/15</span>` +
        `<span class="b-chip b-taste-mla">动${{rec.score_motivation}}·逻${{rec.score_logic}}·审${{rec.score_aesthetics}}</span>`
      : "";
    const pickChip = isFeatured ? `<span class="b-chip b-pick">⭐ ${{esc(rec.featured_group)}}</span>` : "";
    const citeHtml = rec.citations >= 5 ? `<span class="b-chip b-cite">引用 ${{rec.citations.toLocaleString()}}</span>` : "";
    const takeawayHtml = rec.akr_takeaway ? `<p class="card-takeaway"><strong>💡 AKR 借鉴：</strong>${{esc(rec.akr_takeaway)}}</p>` : "";
    const tasteLineHtml = rec.taste_summary
      ? `<p class="card-taste-line ${{rec.taste_tier === "C" ? "is-warn" : ""}}"><strong>${{rec.taste_tier === "C" ? "⚠️ 避坑" : "🎯 品味"}}：</strong>${{esc(rec.taste_summary)}}</p>`
      : "";

    art.innerHTML = `
      <div class="img-slot" style="aspect-ratio: ${{rec.width}} / ${{rec.height}};">
        <img src="${{esc(rec.thumb_rel)}}" alt="${{esc(rec.title)}}" loading="lazy" decoding="async" />
        <span class="card-ribbon ${{venueClass(rec.venue)}}">${{esc(rec.venue)}} ${{rec.venue_year}}${{esc(tierTxt)}}</span>
        <button class="fav-btn-card ${{isFav ? "is-fav" : ""}}" title="${{isFav ? "取消收藏" : "收藏此图"}}">${{isFav ? "★" : "☆"}}</button>
      </div>
      <div class="card-body">
        <div class="card-badges">
          ${{tasteChip}}
          ${{pickChip}}
          <span class="b-chip b-dim">${{esc(rec.akr_dim)}}</span>
          <span class="b-chip b-pattern">${{esc(rec.pattern)}}</span>
          ${{citeHtml}}
        </div>
        <h3 class="card-title-zh">${{esc(rec.title_zh || rec.title)}}</h3>
        <p class="card-title-en">${{esc(rec.title)}}</p>
        ${{tasteLineHtml}}
        ${{takeawayHtml}}
        <p class="card-cap-preview">${{esc(rec.figure_caption_zh || rec.figure_caption)}}</p>
        <div class="card-foot">
          <span>Fig.${{rec.figure_num}} · arXiv:${{esc(rec.arxiv_id)}}</span>
          <span class="card-foot-cta">大图与评语 ↗</span>
        </div>
      </div>
    `;

    art.querySelector(".fav-btn-card").onclick = (e) => {{
      e.stopPropagation();
      toggleFav(rec.id);
      const b = e.currentTarget;
      const nowFav = state.favs.has(rec.id);
      b.classList.toggle("is-fav", nowFav);
      b.textContent = nowFav ? "★" : "☆";
      if (state.favOnly && !nowFav) applyFilters();
    }};
    art.onclick = () => openLightbox(idx);
    art.onkeydown = (e) => {{ if (e.key === "Enter" || e.key === " ") {{ e.preventDefault(); openLightbox(idx); }} }};
    return art;
  }}

  function renderNextBatch() {{
    if (state.renderedCount >= state.filtered.length) {{
      sentinel.textContent = state.filtered.length ? `已展示全部 ${{state.filtered.length}} 张 AKR 顶会论文主架构图` : "";
      return;
    }}
    const end = Math.min(state.filtered.length, state.renderedCount + state.batchSize);
    for (let i = state.renderedCount; i < end; i++) {{
      const rec = state.filtered[i];
      let minCol = 0;
      for (let c = 1; c < colHeights.length; c++) {{
        if (colHeights[c] < colHeights[minCol]) minCol = c;
      }}
      colEls[minCol].appendChild(buildCard(rec, i));
      const estH = Math.min(2.0, Math.max(0.32, rec.height / Math.max(1, rec.width))) + 0.65;
      colHeights[minCol] += estH;
    }}
    state.renderedCount = end;
    sentinel.textContent = state.renderedCount < state.filtered.length
      ? `正在加载更多（${{state.renderedCount}} / ${{state.filtered.length}}）…`
      : `已展示全部 ${{state.filtered.length}} 张 AKR 顶会论文主架构图`;
  }}

  function toggleFav(id) {{
    if (state.favs.has(id)) {{ state.favs.delete(id); showToast("已移出收藏夹"); }}
    else {{ state.favs.add(id); showToast("已收藏到灵感夹 ★"); }}
    saveFavs();
  }}

  // 灯箱缩放与平移
  function resetZoom() {{ state.zoom = 1; state.panX = 0; state.panY = 0; applyTransform(); }}
  function applyTransform() {{
    lbImg.style.transform = `translate(${{state.panX}}px, ${{state.panY}}px) scale(${{state.zoom}})`;
    $("zoom-pct").textContent = Math.round(state.zoom * 100) + "%";
    lbCanvas.classList.toggle("zoomed", state.zoom > 1.01);
  }}
  function setZoom(z) {{
    state.zoom = Math.max(0.5, Math.min(4.0, z));
    if (state.zoom <= 1.01) {{ state.panX = 0; state.panY = 0; }}
    applyTransform();
  }}

  function fitAbstractFont() {{
    if (!lightbox.classList.contains("open")) return;
    const sidebar = lightbox.querySelector(".lb-sidebar");
    const absEl = $("lb-abs-text");
    const capEl = $("lb-caption");
    if (!sidebar || !absEl) return;
    // 移动端上下布局不强行压字号
    if (window.innerWidth <= 1080) {{
      absEl.style.fontSize = "15px";
      absEl.style.lineHeight = "1.68";
      capEl.style.fontSize = "13px";
      return;
    }}
    let fs = state.absLang === "zh" ? 17.0 : 15.5;
    let lh = state.absLang === "zh" ? 1.74 : 1.62;
    let capFs = 13.5;
    absEl.style.fontSize = fs + "px";
    absEl.style.lineHeight = String(lh);
    capEl.style.fontSize = capFs + "px";

    // 自适应微调：在不出现滚动条的前提下保持尽可能大的清晰字号
    let guard = 0;
    while (sidebar.scrollHeight > sidebar.clientHeight + 1 && fs > 12.5 && guard < 24) {{
      fs = Math.round((fs - 0.5) * 10) / 10;
      if (fs <= 15.0) lh = Math.max(1.52, Math.round((lh - 0.04) * 100) / 100);
      if (fs <= 14.5 && capFs > 12.0) capFs = Math.round((capFs - 0.5) * 10) / 10;
      absEl.style.fontSize = fs + "px";
      absEl.style.lineHeight = String(lh);
      capEl.style.fontSize = capFs + "px";
      guard += 1;
    }}
  }}

  function renderLightboxLang(rec) {{
    const isZh = state.absLang === "zh";
    $("lb-title").textContent = isZh ? (rec.title_zh || rec.title) : rec.title;
    $("lb-title-sub").textContent = isZh ? rec.title : (rec.title_zh || "");

    $("lb-abs-source").textContent = isZh
      ? `📄 论文主图图注 & 摘要（学术中文译文 · arXiv:${{rec.arxiv_id}}）`
      : `📄 Figure Caption & Abstract（英文原文 · arXiv:${{rec.arxiv_id}}）`;

    const cap = isZh ? (rec.figure_caption_zh || rec.figure_caption) : rec.figure_caption;
    $("lb-caption").innerHTML = `<strong>主图说明（Fig.${{rec.figure_num}}, p.${{rec.figure_page}}）：</strong>${{esc(cap)}}`;
    $("lb-abs-text").textContent = isZh ? (rec.abstract_zh || rec.abstract_orig) : rec.abstract_orig;

    const btn = $("btn-abs-lang");
    btn.classList.toggle("is-zh", isZh);
    btn.textContent = isZh ? "查看英文原文" : "切换中文摘要";
    requestAnimationFrame(fitAbstractFont);
  }}

  function openLightbox(idx) {{
    if (idx < 0 || idx >= state.filtered.length) return;
    state.currentIdx = idx;
    const rec = state.filtered[idx];
    resetZoom();

    lbImg.src = rec.thumb_rel;
    const hi = new Image();
    hi.onload = () => {{ if (state.currentIdx === idx) lbImg.src = rec.image_rel; }};
    hi.src = rec.image_rel;
    lbImg.alt = rec.title;

    $("lb-hd-badge").textContent = `${{rec.venue}} ${{rec.venue_year}} · Fig.${{rec.figure_num}} · ${{rec.width}}×${{rec.height}} PNG (${{rec.size_kb}} KB) · #${{idx + 1}}/${{state.filtered.length}}`;
    const tierBadge = rec.venue_tier ? `<span class="b-chip" style="background:#be123c;color:#fff;">${{esc(rec.venue_tier)}}</span>` : "";
    const pickBadge = rec.featured_group ? `<span class="b-chip b-pick">⭐ ${{esc(rec.featured_group)}}</span>` : "";
    const citeBadge = rec.citations >= 1 ? `<span class="b-chip b-cite">引用 ${{rec.citations.toLocaleString()}}</span>` : "";
    $("lb-badges").innerHTML = `
      ${{pickBadge}}
      <span class="b-chip ${{venueClass(rec.venue)}}">${{esc(rec.venue)}} ${{rec.venue_year}}</span>
      ${{tierBadge}}
      <span class="b-chip b-dim">${{esc(rec.akr_dim)}}</span>
      <span class="b-chip b-pattern">${{esc(rec.pattern)}}</span>
      ${{citeBadge}}
    `;

    $("lb-authors").textContent = (rec.authors && rec.authors.length)
      ? "作者：" + rec.authors.join(", ") + (rec.published ? `（提交于 ${{rec.published}}）` : "")
      : "";

    const tkEl = $("lb-takeaway");
    if (rec.akr_takeaway) {{
      tkEl.style.display = "block";
      tkEl.innerHTML = `<div class="tk-head">⭐ AKR 重点借鉴要点（${{esc(rec.featured_group)}}）</div><div>${{esc(rec.akr_takeaway)}}</div>`;
    }} else {{
      tkEl.style.display = "none";
      tkEl.innerHTML = "";
    }}

    const tsEl = $("lb-taste");
    if (rec.taste_tier) {{
      const tierLabelMap = {{ S: "🏆 S级典范", A: "✨ A级佳作", B: "📘 B级扎实", C: "⚠️ C级警示" }};
      state.tasteNotesOpen = false;
      tsEl.className = "lb-taste-card tier-" + rec.taste_tier;
      tsEl.style.display = "flex";
      tsEl.innerHTML = `
        <div class="lb-taste-head" id="lb-taste-head" title="点击展开或收起三维科研评价">
          <span class="lb-taste-title">
            <span class="b-chip b-taste-${{esc(rec.taste_tier)}}">${{tierLabelMap[rec.taste_tier] || rec.taste_tier}} · ${{rec.taste_total}}/15</span>
            <span class="b-chip b-taste-mla">动${{rec.score_motivation}}·逻${{rec.score_logic}}·审${{rec.score_aesthetics}}</span>
            <span class="b-chip b-pattern">${{esc(rec.paper_type || "")}}</span>
          </span>
          <button class="btn-taste-toggle" id="btn-taste-notes-toggle" type="button">展开三维评价 ▾</button>
        </div>
        <div class="lb-taste-body collapsed" id="lb-taste-body">
          <div class="lb-taste-bars">
            <div class="taste-bar-item">
              <div class="taste-bar-top"><span>动机破框 M</span><span>${{rec.score_motivation}}/5</span></div>
              <div class="taste-bar-track"><div class="taste-bar-fill tb-m" style="width:${{rec.score_motivation * 20}}%"></div></div>
            </div>
            <div class="taste-bar-item">
              <div class="taste-bar-top"><span>逻辑直觉 L</span><span>${{rec.score_logic}}/5</span></div>
              <div class="taste-bar-track"><div class="taste-bar-fill tb-l" style="width:${{rec.score_logic * 20}}%"></div></div>
            </div>
            <div class="taste-bar-item">
              <div class="taste-bar-top"><span>主图审美 A</span><span>${{rec.score_aesthetics}}/5</span></div>
              <div class="taste-bar-track"><div class="taste-bar-fill tb-a" style="width:${{rec.score_aesthetics * 20}}%"></div></div>
            </div>
          </div>
          <div class="lb-taste-analogy"><strong>💬 大白话类比：</strong>${{esc(rec.plain_analogy)}} ｜ <strong>🎯 总评：</strong>${{esc(rec.taste_summary)}}</div>
          <div class="lb-taste-notes">
            <div><strong>• 动机检视：</strong>${{esc(rec.motivation_note)}}</div>
            <div><strong>• 逻辑检视：</strong>${{esc(rec.logic_note)}}</div>
            <div><strong>• 审美检视：</strong>${{esc(rec.aesthetics_note)}}</div>
          </div>
        </div>
      `;
      const toggleTaste = () => {{
        state.tasteNotesOpen = !state.tasteNotesOpen;
        tsEl.classList.toggle("is-open", state.tasteNotesOpen);
        $("lb-taste-body").classList.toggle("collapsed", !state.tasteNotesOpen);
        $("btn-taste-notes-toggle").textContent = state.tasteNotesOpen ? "收起三维评价 ▴" : "展开三维评价 ▾";
        requestAnimationFrame(fitAbstractFont);
      }};
      $("lb-taste-head").onclick = toggleTaste;
    }} else {{
      tsEl.style.display = "none";
      tsEl.innerHTML = "";
    }}

    renderLightboxLang(rec);

    const dl = $("lb-download");
    dl.href = rec.image_rel;
    dl.download = rec.filename;
    $("lb-arxiv").href = rec.arxiv_url;
    $("lb-pdf").href = rec.pdf_url;
    $("lb-raw").href = rec.image_rel;
    updateLbFav(rec);

    $("lb-prev").disabled = idx <= 0;
    $("lb-next").disabled = idx >= state.filtered.length - 1;

    lightbox.classList.add("open");
    document.body.style.overflow = "hidden";
    writeUrlState(rec.id);
    requestAnimationFrame(fitAbstractFont);
  }}

  function updateLbFav(rec) {{
    const f = state.favs.has(rec.id);
    const b = $("lb-fav");
    b.classList.toggle("fav-active", f);
    b.textContent = f ? "★ 已收藏" : "☆ 收藏";
  }}

  function closeLightbox() {{
    lightbox.classList.remove("open");
    document.body.style.overflow = "";
    state.currentIdx = -1;
    writeUrlState(null);
  }}

  $("lb-close").onclick = closeLightbox;
  lightbox.onclick = (e) => {{ if (e.target === lightbox) closeLightbox(); }};
  $("lb-prev").onclick = () => openLightbox(state.currentIdx - 1);
  $("lb-next").onclick = () => openLightbox(state.currentIdx + 1);
  $("zoom-in").onclick = () => setZoom(state.zoom + 0.35);
  $("zoom-out").onclick = () => setZoom(state.zoom - 0.35);
  $("zoom-fit").onclick = resetZoom;
  $("zoom-200").onclick = () => setZoom(2.0);

  lbCanvas.addEventListener("wheel", (e) => {{ e.preventDefault(); setZoom(state.zoom + (e.deltaY < 0 ? 0.22 : -0.22)); }}, {{ passive: false }});
  lbCanvas.addEventListener("mousedown", (e) => {{
    if (state.zoom <= 1.01) {{ setZoom(2.0); return; }}
    state.dragging = true;
    state.dragStartX = e.clientX - state.panX;
    state.dragStartY = e.clientY - state.panY;
    lbCanvas.classList.add("dragging");
  }});
  window.addEventListener("mousemove", (e) => {{
    if (!state.dragging) return;
    state.panX = e.clientX - state.dragStartX;
    state.panY = e.clientY - state.dragStartY;
    applyTransform();
  }});
  window.addEventListener("mouseup", () => {{
    if (state.dragging) {{ state.dragging = false; lbCanvas.classList.remove("dragging"); }}
  }});

  $("btn-abs-lang").onclick = () => {{
    state.absLang = state.absLang === "en" ? "zh" : "en";
    if (state.currentIdx >= 0) renderLightboxLang(state.filtered[state.currentIdx]);
  }};

  $("btn-wide-text").onclick = () => {{
    const modal = lightbox.querySelector(".lightbox-modal");
    const isWide = modal.classList.toggle("wide-text");
    $("btn-wide-text").textContent = isWide ? "还原宽度" : "加宽阅读";
    setTimeout(fitAbstractFont, 200);
  }};

  $("lb-authors").onclick = () => {{
    $("lb-authors").classList.toggle("expanded");
    requestAnimationFrame(fitAbstractFont);
  }};

  $("btn-copy-abs").onclick = async () => {{
    if (state.currentIdx < 0) return;
    try {{ await navigator.clipboard.writeText($("lb-abs-text").textContent || ""); showToast("已复制当前摘要"); }}
    catch (e) {{ showToast("请手动选中复制"); }}
  }};

  $("lb-copy-bib").onclick = async () => {{
    if (state.currentIdx < 0) return;
    const r = state.filtered[state.currentIdx];
    const firstAu = ((r.authors || ["author"])[0].split(/\s+/).pop() || "paper").toLowerCase().replace(/[^a-z]/g, "");
    const key = `${{firstAu}}${{r.venue_year}}_${{r.arxiv_id.replace(".", "_")}}`;
    const venueLine = r.venue !== "arXiv 前沿" ? `  booktitle = {{${{r.venue}} ${{r.venue_year}}}},\n` : "";
    const bib = `@inproceedings{{${{key}},\n  title = {{{{${{r.title}}}}}},\n  author = {{${{(r.authors || []).join(" and ")}}}},\n${{venueLine}}  year = {{${{r.venue_year}}}},\n  eprint = {{${{r.arxiv_id}}}},\n  archivePrefix = {{arXiv}}\n}}`;
    try {{ await navigator.clipboard.writeText(bib); showToast("已复制 BibTeX 引用"); }}
    catch (e) {{ showToast("请手动复制"); }}
  }};

  $("lb-fav").onclick = () => {{
    if (state.currentIdx < 0) return;
    const rec = state.filtered[state.currentIdx];
    toggleFav(rec.id);
    updateLbFav(rec);
    rebuildMasonry();
  }};

  window.addEventListener("keydown", (e) => {{
    if ($("rubric-modal").classList.contains("open")) {{
      if (e.key === "Escape") $("rubric-modal").classList.remove("open");
      return;
    }}
    if (!lightbox.classList.contains("open")) return;
    if (e.key === "Escape") closeLightbox();
    else if (e.key === "ArrowRight" && state.currentIdx < state.filtered.length - 1) openLightbox(state.currentIdx + 1);
    else if (e.key === "ArrowLeft" && state.currentIdx > 0) openLightbox(state.currentIdx - 1);
    else if (e.key === "+" || e.key === "=") setZoom(state.zoom + 0.35);
    else if (e.key === "-") setZoom(state.zoom - 0.35);
    else if (e.key === "0") resetZoom();
  }});

  let searchTimer = null;
  searchInput.addEventListener("input", () => {{
    clearTimeout(searchTimer);
    searchTimer = setTimeout(() => {{ state.q = searchInput.value; applyFilters(); }}, 140);
  }});
  searchClear.onclick = () => {{ state.q = ""; searchInput.value = ""; applyFilters(); searchInput.focus(); }};
  sortSelect.onchange = () => {{ state.sort = sortSelect.value; applyFilters(); }};

  function resetAll() {{
    state.taste = ""; state.pick = ""; state.venue = ""; state.year = ""; state.dim = ""; state.pattern = "";
    state.q = ""; state.favOnly = false; state.sort = "rank";
    searchInput.value = ""; sortSelect.value = "rank";
    applyFilters();
  }}
  $("btn-reset-top").onclick = resetAll;
  $("btn-reset-empty").onclick = resetAll;
  $("btn-taste-s").onclick = () => {{ state.taste = state.taste === "S" ? "" : "S"; applyFilters(); }};
  $("btn-pick-all").onclick = () => {{ state.pick = state.pick ? "" : "all"; applyFilters(); }};
  $("btn-fav-only").onclick = () => {{ state.favOnly = !state.favOnly; applyFilters(); }};
  $("btn-rubric").onclick = () => {{ $("rubric-modal").classList.add("open"); }};
  $("rubric-close").onclick = () => {{ $("rubric-modal").classList.remove("open"); }};
  $("rubric-modal").onclick = (e) => {{ if (e.target === $("rubric-modal")) $("rubric-modal").classList.remove("open"); }};

  function downloadFile(name, content, mime) {{
    const blob = new Blob([content], {{ type: mime }});
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url; a.download = name; document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }}

  $("btn-export-csv").onclick = () => {{
    const cols = ["rank","taste_tier","taste_total","score_motivation","score_logic","score_aesthetics","paper_type","plain_analogy","taste_summary","motivation_note","logic_note","aesthetics_note","featured_group","akr_takeaway","venue","venue_year","venue_tier","citations","akr_dim","pattern","arxiv_id","title","title_zh","figure_num","figure_caption_zh","abstract_zh","arxiv_url","pdf_url"];
    const eCsv = (v) => '"' + String(v ?? "").replace(/"/g, '""') + '"';
    const lines = [cols.join(",")].concat(state.filtered.map((r) => cols.map((c) => eCsv(r[c])).join(",")));
    downloadFile(`akr_topconf_figures_${{state.filtered.length}}.csv`, "\uFEFF" + lines.join("\r\n"), "text/csv;charset=utf-8");
    showToast(`已导出 ${{state.filtered.length}} 篇 CSV 表格（含 Taste 评分）`);
  }};

  $("btn-export-md").onclick = () => {{
    const md = [
      `# AKR 顶会论文主架构图灵感精选（${{state.filtered.length}} 篇）\n`,
      ...state.filtered.map((r, i) =>
        `## ${{i + 1}}. [${{r.venue}} ${{r.venue_year}}] ${{r.title_zh}} (${{r.title}})\n` +
        (r.taste_tier ? `- **科研 Taste 量化评分**：**${{r.taste_tier}}级 · ${{r.taste_total}}/15**（动机 ${{r.score_motivation}}/5 · 逻辑 ${{r.score_logic}}/5 · 审美 ${{r.score_aesthetics}}/5 ｜ ${{r.paper_type}}）\n  - **大白话类比**：${{r.plain_analogy}}\n  - **一句话总评**：${{r.taste_summary}}\n  - **三维细评**：动机：${{r.motivation_note}} ｜ 逻辑：${{r.logic_note}} ｜ 审美：${{r.aesthetics_note}}\n` : "") +
        (r.featured_group ? `- **⭐ 重点借鉴（${{r.featured_group}}）**：${{r.akr_takeaway}}\n` : "") +
        `- **AKR 维度**：${{r.akr_dim}} ｜ **图型**：${{r.pattern}} ｜ **论文**：[arXiv:${{r.arxiv_id}}](${{r.arxiv_url}}) ([PDF](${{r.pdf_url}}))\n` +
        `- **主图说明（Fig.${{r.figure_num}}）**：${{r.figure_caption_zh}}\n` +
        `- **中文摘要**：${{r.abstract_zh}}\n`
      )
    ].join("\n");
    downloadFile(`akr_topconf_figures_${{state.filtered.length}}.md`, md, "text/markdown;charset=utf-8");
    showToast(`已导出 ${{state.filtered.length}} 篇 Markdown 笔记（含 Taste 评分）`);
  }};

  function syncTheme() {{
    const isDark = document.documentElement.getAttribute("data-theme") === "dark";
    $("btn-theme").textContent = isDark ? "☀ 浅色" : "🌙 深色";
  }}
  syncTheme();
  $("btn-theme").onclick = () => {{
    const isDark = document.documentElement.getAttribute("data-theme") === "dark";
    if (isDark) {{ document.documentElement.removeAttribute("data-theme"); localStorage.setItem("akr_topconf_theme_v1", "light"); }}
    else {{ document.documentElement.setAttribute("data-theme", "dark"); localStorage.setItem("akr_topconf_theme_v1", "dark"); }}
    syncTheme();
  }};

  window.addEventListener("scroll", () => {{ $("toolbar-wrap").classList.toggle("scrolled", window.scrollY > 140); }}, {{ passive: true }});
  new IntersectionObserver((entries) => {{ if (entries[0] && entries[0].isIntersecting) renderNextBatch(); }}, {{ rootMargin: "420px" }}).observe(sentinel);

  let lastCols = getColCount(), rTimer = null;
  window.addEventListener("resize", () => {{
    clearTimeout(rTimer);
    rTimer = setTimeout(() => {{
      const nc = getColCount();
      if (nc !== lastCols) {{ lastCols = nc; rebuildMasonry(); }}
      fitAbstractFont();
    }}, 160);
  }});

  ALL.forEach((r) => {{
    r._search = [
      r.taste_tier ? r.taste_tier + "级" : "", r.paper_type, r.plain_analogy, r.taste_summary,
      r.motivation_note, r.logic_note, r.aesthetics_note,
      r.featured_group, r.akr_takeaway,
      r.title, r.title_zh, r.venue, r.venue_year, r.venue_tier,
      r.akr_dim, r.pattern, r.arxiv_id, (r.authors || []).join(" "),
      r.figure_caption, r.figure_caption_zh, r.abstract_orig, r.abstract_zh
    ].join(" ").toLowerCase();
  }});

  readUrlState();
  renderGlobalStats();
  applyFilters(true);

  if (location.hash && location.hash.startsWith("#f=")) {{
    const tid = decodeURIComponent(location.hash.slice(3));
    const hi = state.filtered.findIndex((x) => x.id === tid);
    if (hi >= 0) openLightbox(hi);
  }}
}})();
</script>
</body>
</html>
"""


def main() -> None:
    html_only = "--html-only" in sys.argv or (not (BASE_DIR / "_staging").exists() and (DATA_DIR / "figures.json").exists())
    if html_only:
        payload = json.loads((DATA_DIR / "figures.json").read_text(encoding="utf-8"))
        (BASE_DIR / "index.html").write_text(build_index_html(payload), encoding="utf-8")
        print(f"[HTML REBUILD OK] 已无损重编 AKR 顶会画廊 ({payload['total']} 篇)")
        return

    curated_path = SCRATCH_DIR / "curated_akr_174.json"
    raw_doc = json.loads(curated_path.read_text(encoding="utf-8"))
    records_in = raw_doc["records"]
    trans_map = load_translations()

    missing = [r["id"] for r in records_in if r["id"] not in trans_map or not trans_map[r["id"]]["abstract_zh"]]
    if missing:
        raise RuntimeError(f"缺少中文翻译 {len(missing)} 条，示例: {missing[:5]}")

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    THUMBS_DIR.mkdir(parents=True, exist_ok=True)
    for folder in (IMAGES_DIR, THUMBS_DIR):
        for f in folder.glob("*"):
            if f.is_file():
                f.unlink()

    final_records = []
    tot_img, tot_th = 0, 0
    for rank, rec in enumerate(records_in, 1):
        src = Path(rec["source_file"])
        vslug = rec["venue"].replace("/", "_").replace(" ", "")
        aid_slug = rec["arxiv_id"].replace(".", "_")
        fname = f"{rank:03d}_{vslug}{rec['venue_year']}_{aid_slug}_fig{rec['figure_num']}.png"
        tname = f"{rank:03d}_{vslug}{rec['venue_year']}_{aid_slug}.webp"
        dst_i = IMAGES_DIR / fname
        dst_t = THUMBS_DIR / tname
        shutil.copy2(src, dst_i)
        make_webp_thumb(dst_i, dst_t)

        isz = dst_i.stat().st_size
        tsz = dst_t.stat().st_size
        tot_img += isz
        tot_th += tsz

        tr = trans_map[rec["id"]]
        final_records.append({
            "rank": rank,
            "id": rec["id"],
            "arxiv_id": rec["arxiv_id"],
            "arxiv_url": rec["arxiv_url"],
            "pdf_url": rec["pdf_url"],
            "title": rec["title"],
            "title_zh": tr["title_zh"],
            "authors": rec["authors"],
            "published": rec["published"],
            "venue": rec["venue"],
            "venue_year": rec["venue_year"],
            "venue_tier": rec.get("venue_tier") or "",
            "citations": rec.get("citations", 0),
            "akr_dim": rec["akr_dim"],
            "pattern": rec["pattern"],
            "figure_num": rec["figure_num"],
            "figure_page": rec["figure_page"],
            "figure_caption": rec["figure_caption"],
            "figure_caption_zh": tr["figure_caption_zh"],
            "abstract_orig": rec["abstract_orig"],
            "abstract_zh": tr["abstract_zh"],
            "filename": fname,
            "image_rel": f"images/{fname}",
            "thumb_rel": f"thumbs/{tname}",
            "width": rec["width"],
            "height": rec["height"],
            "aspect_ratio": rec["aspect_ratio"],
            "size_kb": round(isz / 1024.0, 1),
        })

    payload = {
        "built_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "total": len(final_records),
        "top_conf_count": sum(1 for r in final_records if r["venue"] != "arXiv 前沿"),
        "records": final_records,
    }

    (DATA_DIR / "figures.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    csv_fields = [
        "rank", "venue", "venue_year", "venue_tier", "citations", "akr_dim", "pattern",
        "arxiv_id", "title", "title_zh", "figure_num", "figure_page", "width", "height",
        "filename", "arxiv_url", "pdf_url", "figure_caption", "figure_caption_zh",
        "abstract_orig", "abstract_zh",
    ]
    with (DATA_DIR / "manifest.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(final_records)

    (BASE_DIR / "index.html").write_text(build_index_html(payload), encoding="utf-8")
    (BASE_DIR / ".nojekyll").write_text("", encoding="utf-8")

    staging_dir = BASE_DIR / "_staging"
    if staging_dir.exists():
        shutil.rmtree(staging_dir, ignore_errors=True)

    print(f"[BUILD SUCCESS] 共编译 {len(final_records)} 张 AKR 顶会论文主架构图（顶会录用 {payload['top_conf_count']} 篇，占比 {payload['top_conf_count']*100/len(final_records):.1f}%）")
    print(f"  - 原图总大小: {tot_img/1048576:.1f} MB -> WebP 缩略图: {tot_th/1048576:.1f} MB (瘦身 {(1-tot_th/max(1,tot_img))*100:.1f}%)")
    print(f"  - 主画廊页面: {BASE_DIR / 'index.html'}")


if __name__ == "__main__":
    main()
