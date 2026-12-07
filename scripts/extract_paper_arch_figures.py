# -*- coding: utf-8 -*-
"""
从 AKR 顶会论文候选池批量下载论文 PDF（仅内存解析前 6 页，不落盘大 PDF），
精准定位主方法架构图 / 框架总览图（Figure 1 / 2 / 3），
以 216 DPI 矢量渲染裁剪保存高清主图并提取完整 Figure Caption，供视觉巡检精选 150-200 张顶会架构图。
"""

from __future__ import annotations

import hashlib
import io
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

import fitz
import requests
from PIL import Image, ImageChops, ImageStat

SCRIPTS_DIR = Path(__file__).resolve().parent
BASE_DIR = SCRIPTS_DIR.parent
DATA_DIR = BASE_DIR / "data"
STAGING_DIR = BASE_DIR / "_staging"
STAGING_IMAGES_DIR = STAGING_DIR / "images"

TARGET_STAGING = 235
MAX_PAGES_SCAN = 6

HEADERS = {"User-Agent": "AKR-TopConf-Figure-Gallery/1.0 (Academic Research)"}

CAP_RE = re.compile(r"^(?:Figure|Fig\.?)\s*([1234])\s*[:.]\s*(.+)", re.I | re.S)
ANY_CAP_RE = re.compile(r"^(?:Figure|Fig\.?|Table|Algorithm)\s*\d+\s*[:.]", re.I)

ARCH_POS_RE = re.compile(
    r"\b(?:overview|framework|architecture|pipeline|workflow|routing|router|system|"
    r"method|methodology|proposed|illustration|approach|paradigm|mechanism|structure|"
    r"taxonomy|overall|schematic|diagram|design|execution|stages|components|agent|"
    r"memory|retrieval|comparison|how\s+\w+\s+works|process|flow|unified|end-to-end|"
    r"collaborative|multi-agent|orchestrat|verify|verification|adaptive|hybrid)\b",
    re.I,
)

PLOT_NEG_RE = re.compile(
    r"\b(?:ablation|hyperparameter|sensitivity|scaling\s+law|loss\s+curve|training\s+curve|"
    r"accuracy\s+vs|performance\s+vs|latency\s+vs|cost\s+vs|f1\s+vs|recall\s+vs|"
    r"distribution\s+of|histogram|t-sne|tsne|umap|confusion\s+matrix|prompt\s+template|"
    r"system\s+prompt|heatmap|correlation\s+matrix|error\s+breakdown|error\s+analysis|"
    r"token\s+count|runtime\s+comparison|win\s+rate|bar\s+chart|box\s+plot|radar\s+chart|"
    r"per-category|breakdown\s+across|effect\s+of\s+k|impact\s+of\s+top-k|parameter\s+study|"
    r"qualitative\s+example|case\s+study\s+of\s+an\s+error)\b",
    re.I,
)

SEC_HEAD_RE = re.compile(
    r"^(?:\d+(?:\.\d+)*\s+[A-Z][A-Za-z0-9\s\-:,/]{2,65}|Abstract|Introduction|Related\s+Work|"
    r"Preliminaries|Background|Method|Methodology|Approach|Experiments?|Evaluation|Results?|"
    r"Conclusion|References|Appendix)$"
)


def is_body_or_boundary_block(blk: tuple, page_w: float, page_h: float) -> bool:
    """判断文本块是否属于正文段落、章节标题、或上一张图/表的 Caption（不可越过的上边界）。"""
    txt = " ".join(blk[4].split())
    if not txt:
        return False
    x0, y0, x1, y1 = blk[:4]
    w = x1 - x0
    lines = [l.strip() for l in blk[4].splitlines() if l.strip()]

    # 上一张图/表/算法的 Caption 绝对是硬边界
    if ANY_CAP_RE.match(txt):
        return True
    # 章节标题
    if SEC_HEAD_RE.match(txt) and len(txt) < 75:
        return True
    # 页眉区（如 "Published as a conference paper at ICLR 2025"）
    if y1 < page_h * 0.085 and (w > page_w * 0.35 or re.search(r"conference|proceedings|preprint|iclr|neurips|icml|acl|emnlp|arxiv", txt, re.I)):
        return True
    # 标准多行正文段落
    if len(txt) > 165 and len(lines) >= 3 and w > page_w * 0.35:
        return True
    # 论文首页标题/作者/摘要区通常位于大字号或长段落
    if len(txt) > 260 and len(lines) >= 4:
        return True
    return False


def score_caption(fnum: int, cap_text: str, is_full_width: bool, pno: int) -> float:
    """给候选 Figure Caption 打分：强偏好主架构/框架/路由/管线图，排斥纯实验曲线/消融图。"""
    if PLOT_NEG_RE.search(cap_text):
        return -100.0
    score = 0.0
    if fnum == 1:
        score += 36.0
    elif fnum == 2:
        score += 30.0
    elif fnum == 3:
        score += 14.0
    else:
        score += 4.0

    pos_hits = len(ARCH_POS_RE.findall(cap_text))
    score += min(pos_hits, 5) * 14.0
    if re.search(r"\b(?:overview|framework|architecture|pipeline|workflow|routing|system|paradigm|taxonomy)\b", cap_text, re.I):
        score += 22.0
    if is_full_width:
        score += 18.0
    if pno <= 3:
        score += 8.0
    return score


def crop_figure_above_caption(page: fitz.Page, cap_blk: tuple, all_blocks: list[tuple]) -> tuple[Image.Image | None, int, int]:
    """根据 Caption 位置精确定位其上方主图区域，以 216 DPI (3x) 渲染并自动裁剪白边。"""
    pw, ph = page.rect.width, page.rect.height
    cap_rect = fitz.Rect(cap_blk[:4])

    # 判断通栏图 vs 单栏图
    is_full_width = (cap_rect.width > pw * 0.50) or (cap_rect.x0 < pw * 0.43 and cap_rect.x1 > pw * 0.57)
    if is_full_width:
        col_x0, col_x1 = pw * 0.03, pw * 0.97
    else:
        if (cap_rect.x0 + cap_rect.x1) * 0.5 < pw * 0.5:
            col_x0, col_x1 = pw * 0.02, pw * 0.515
        else:
            col_x0, col_x1 = pw * 0.485, pw * 0.98

    # 寻找 Caption 上方最近的正文/标题/上一个图注边界 y_top
    y_top = ph * 0.055
    for ob in all_blocks:
        if ob is cap_blk:
            continue
        ox0, oy0, ox1, oy1 = ob[:4]
        if oy1 >= cap_rect.y0 - 2:
            continue
        # 水平需与目标图栏存在有效重叠
        overlap = min(ox1, col_x1) - max(ox0, col_x0)
        if overlap < 18:
            continue
        if is_body_or_boundary_block(ob, pw, ph):
            if oy1 > y_top:
                y_top = oy1 + 3.5

    if cap_rect.y0 - y_top < 75:
        return None, 0, 0

    # 收集该区域内的所有矢量绘制与位图对象
    draw_boxes: list[fitz.Rect] = []
    img_boxes: list[fitz.Rect] = []
    text_boxes: list[fitz.Rect] = []

    for d in page.get_drawings():
        dr = d["rect"]
        if dr.is_empty or (dr.width < 1.5 and dr.height < 1.5):
            continue
        if dr.y1 <= cap_rect.y0 + 3 and dr.y0 >= y_top - 4 and dr.x0 >= col_x0 - 10 and dr.x1 <= col_x1 + 10:
            # 过滤页眉细长横线与极细表格横线
            if dr.height < 2.2 and dr.width > pw * 0.65 and dr.y0 < ph * 0.10:
                continue
            # 过滤覆盖整页的异常背景框
            if dr.width > pw * 0.95 and dr.height > ph * 0.85:
                continue
            draw_boxes.append(dr)

    for im in page.get_image_info(xrefs=True):
        ir = fitz.Rect(im["bbox"])
        if ir.is_empty or ir.width < 10 or ir.height < 10:
            continue
        if ir.y1 <= cap_rect.y0 + 3 and ir.y0 >= y_top - 4 and ir.x0 >= col_x0 - 10 and ir.x1 <= col_x1 + 10:
            img_boxes.append(ir)

    # 必须是真正含图形元素的图（至少 6 个矢量元素或 1 张内嵌位图），拒绝纯文字 Prompt 框/伪代码
    n_non_trivial_draws = sum(1 for r in draw_boxes if r.width >= 6 or r.height >= 6)
    if n_non_trivial_draws < 6 and len(img_boxes) < 1:
        return None, 0, 0

    for ob in all_blocks:
        if ob is cap_blk:
            continue
        orct = fitz.Rect(ob[:4])
        if orct.y1 <= cap_rect.y0 - 2 and orct.y0 >= y_top - 2 and orct.x0 >= col_x0 - 6 and orct.x1 <= col_x1 + 6:
            if not is_body_or_boundary_block(ob, pw, ph):
                text_boxes.append(orct)

    all_boxes = draw_boxes + img_boxes + text_boxes
    if not all_boxes:
        return None, 0, 0

    union = all_boxes[0]
    for bx in all_boxes[1:]:
        union = union | bx

    crop = fitz.Rect(
        max(0, union.x0 - 6),
        max(y_top, union.y0 - 6),
        min(pw, union.x1 + 6),
        min(cap_rect.y0 - 2, union.y1 + 6),
    )
    if crop.width < 200 or crop.height < 85:
        return None, 0, 0

    # 216 DPI (72 * 3.0) 高清矢量渲染
    pix = page.get_pixmap(matrix=fitz.Matrix(3.0, 3.0), clip=crop, alpha=False)
    im_pil = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")

    # 精准裁掉多余纯白边并加 16px 统一洁净白边
    bg = Image.new("RGB", im_pil.size, (255, 255, 255))
    diff = ImageChops.difference(im_pil, bg)
    bbox = diff.getbbox()
    if not bbox:
        return None, 0, 0
    im_pil = im_pil.crop(bbox)

    w, h = im_pil.size
    if w < 620 or h < 230:
        return None, 0, 0
    ratio = w / float(h)
    if ratio > 3.8 or ratio < 0.48:
        return None, 0, 0

    stat = ImageStat.Stat(im_pil)
    if max(stat.stddev) < 7.0:
        return None, 0, 0

    padded = Image.new("RGB", (w + 32, h + 32), (255, 255, 255))
    padded.paste(im_pil, (16, 16))
    return padded, n_non_trivial_draws, len(img_boxes)


def infer_fig_pattern(caption: str, title: str) -> str:
    """根据论文标题与图注精准归类 5 种学术主架构图类型。"""
    c = f"{caption} {title}".lower()
    if any(k in c for k in ("taxonomy", "survey", "categoriz", "landscape", "classification", "paradigm", "overview of existing")):
        return "系统综述与分类图"
    if any(k in c for k in ("rout", "router", "decision", "adaptive", "when to retrieve", "selective", "gate", "switch", "budget", "cost-aware")):
        return "路由与决策流"
    if any(k in c for k in ("pipeline", "workflow", "iterative", "multi-hop", "multi-step", "rollout", "execution", "stage")):
        return "协同取证管线"
    if any(k in c for k in ("comparison", "compared with", "vs.", "versus", "motivation", "limitation", "contrast", "traditional rag")):
        return "动机与范式对比"
    return "主架构与框架图"


def process_paper(paper: dict[str, Any]) -> dict[str, Any]:
    aid = paper["arxiv_id"]
    pdf_url = paper["pdf_url"]
    try:
        r = requests.get(pdf_url, headers=HEADERS, timeout=28)
        if r.status_code != 200 or len(r.content) < 20_000 or not r.content[:5].startswith(b"%PDF"):
            return {"paper": paper, "status": f"http_{r.status_code}"}
        doc = fitz.open(stream=r.content, filetype="pdf")
    except Exception as e:
        return {"paper": paper, "status": f"pdf_err:{e}"}

    candidates = []
    try:
        for pno in range(min(MAX_PAGES_SCAN, len(doc))):
            page = doc[pno]
            pw = page.rect.width
            blocks = page.get_text("blocks")
            for b in blocks:
                txt = " ".join(b[4].split())
                m = CAP_RE.match(txt)
                if not m:
                    continue
                fnum = int(m.group(1))
                cap_rect = fitz.Rect(b[:4])
                is_fw = (cap_rect.width > pw * 0.50) or (cap_rect.x0 < pw * 0.43 and cap_rect.x1 > pw * 0.57)
                sc = score_caption(fnum, txt, is_fw, pno)
                if sc < 15.0:
                    continue
                candidates.append((sc, pno, fnum, txt, b, blocks))

        candidates.sort(key=lambda x: (-x[0], x[2], x[1]))
        for sc, pno, fnum, cap_txt, cap_blk, blocks in candidates[:3]:
            im_pil, n_draws, n_imgs = crop_figure_above_caption(doc[pno], cap_blk, blocks)
            if im_pil is not None:
                buf = io.BytesIO()
                im_pil.save(buf, format="PNG", optimize=True)
                png_bytes = buf.getvalue()
                return {
                    "paper": paper,
                    "status": "ok",
                    "figure_num": fnum,
                    "figure_page": pno + 1,
                    "figure_caption": cap_txt[:700],
                    "caption_score": round(sc, 1),
                    "pattern": infer_fig_pattern(cap_txt, paper["title"]),
                    "width": im_pil.width,
                    "height": im_pil.height,
                    "aspect_ratio": round(im_pil.width / float(im_pil.height), 3),
                    "size_bytes": len(png_bytes),
                    "sha256": hashlib.sha256(png_bytes).hexdigest()[:16],
                    "png_bytes": png_bytes,
                }
        return {"paper": paper, "status": "no_valid_arch_fig"}
    except Exception as e:
        return {"paper": paper, "status": f"parse_err:{e}"}
    finally:
        doc.close()


def main() -> None:
    pool_path = DATA_DIR / "akr_papers_pool.json"
    pool = json.loads(pool_path.read_text(encoding="utf-8"))["papers"]

    STAGING_IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    for old in STAGING_IMAGES_DIR.glob("*"):
        if old.is_file():
            old.unlink()

    print(f"[Extract] 开始从 {len(pool)} 篇 AKR 顶会候选论文 PDF 中提取 216-DPI 主架构图（目标暂存 {TARGET_STAGING} 张）...", flush=True)

    extracted: list[dict[str, Any]] = []
    seen_hashes: set[str] = set()
    fail_counts: dict[str, int] = {}

    batch_sz = 18
    for start in range(0, len(pool), batch_sz):
        if len(extracted) >= TARGET_STAGING:
            break
        batch = pool[start:start + batch_sz]
        batch_res: dict[int, dict[str, Any]] = {}
        with ThreadPoolExecutor(max_workers=6) as ex:
            fmap = {ex.submit(process_paper, p): i for i, p in enumerate(batch)}
            for fut in as_completed(fmap):
                i = fmap[fut]
                try:
                    batch_res[i] = fut.result()
                except Exception as e:
                    batch_res[i] = {"paper": batch[i], "status": f"exc:{e}"}

        for i in range(len(batch)):
            res = batch_res[i]
            if res.get("status") == "ok":
                if res["sha256"] in seen_hashes:
                    continue
                seen_hashes.add(res["sha256"])
                p = res["paper"]
                sid = len(extracted) + 1
                aid_slug = p["arxiv_id"].replace(".", "_")
                fname = f"A{sid:03d}_{aid_slug}_fig{res['figure_num']}.png"
                (STAGING_IMAGES_DIR / fname).write_bytes(res["png_bytes"])
                rec = {
                    "staging_id": sid,
                    "id": f"arxiv_{aid_slug}",
                    "arxiv_id": p["arxiv_id"],
                    "arxiv_url": p["arxiv_url"],
                    "pdf_url": p["pdf_url"],
                    "title": p["title"],
                    "title_zh": "",
                    "authors": p["authors"],
                    "published": p["published"],
                    "venue": p["venue"],
                    "venue_year": p["venue_year"],
                    "venue_tier": p.get("venue_tier") or "",
                    "citations": p.get("citations", 0),
                    "akr_dim": p["akr_dim"],
                    "akr_score": p["akr_score"],
                    "rank_score": p["rank_score"],
                    "pattern": res["pattern"],
                    "figure_num": res["figure_num"],
                    "figure_page": res["figure_page"],
                    "figure_caption": res["figure_caption"],
                    "figure_caption_zh": "",
                    "abstract_orig": p["abstract"],
                    "abstract_zh": "",
                    "staging_filename": fname,
                    "width": res["width"],
                    "height": res["height"],
                    "aspect_ratio": res["aspect_ratio"],
                    "size_kb": round(res["size_bytes"] / 1024.0, 1),
                    "sha256": res["sha256"],
                }
                extracted.append(rec)
                print(
                    f"  [OK {sid:03d}/{TARGET_STAGING}] [{p['venue']} {p['venue_year']}] "
                    f"{p['arxiv_id']} Fig.{res['figure_num']}(p.{res['figure_page']}) "
                    f"{res['width']}x{res['height']} ({rec['size_kb']}KB) | {p['title'][:52]}",
                    flush=True,
                )
                if len(extracted) >= TARGET_STAGING:
                    break
            else:
                st = res.get("status", "unknown").split(":")[0]
                fail_counts[st] = fail_counts.get(st, 0) + 1
        time.sleep(0.5)

    (STAGING_DIR / "staging_manifest.json").write_text(
        json.dumps({"total": len(extracted), "fail_stats": fail_counts, "records": extracted}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"\n[Extract Done] 成功提取 {len(extracted)} 张 AKR 论文主架构图，跳过统计: {fail_counts}", flush=True)


if __name__ == "__main__":
    main()
