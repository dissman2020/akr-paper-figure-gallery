# -*- coding: utf-8 -*-
"""
面向 AKR（异构知识面跨面知识路由与协同取证 / Agentic Knowledge Routing）的顶会论文广覆盖检索与 OpenAlex 顶会/引用补标脚本。
严格过滤掉机器人、扩散生图、3D/视频/音频/医学影像、纯视觉以及 GitHub 工程工具类不相关内容，
精准聚焦 ICLR / NeurIPS / ICML / ACL / EMNLP / NAACL / SIGIR / KDD / WWW / AAAI / COLM / VLDB / SIGMOD / TACL 等顶会论文。
"""

from __future__ import annotations

import json
import re
import time
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from typing import Any

import requests

SCRIPTS_DIR = Path(__file__).resolve().parent
BASE_DIR = SCRIPTS_DIR.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
WORKSPACE_ROOT = BASE_DIR.parent.parent

HEADERS = {"User-Agent": "AKR-TopConf-Figure-Gallery/1.0 (mailto:research@example.org)"}
NS = {"a": "http://www.w3.org/2005/Atom", "ar": "http://arxiv.org/schemas/atom"}

# 必收 AKR 核心标杆顶会论文种子（路由 / 自适应 RAG / 异构表图文档 / Agentic Search / 知识边界 / 记忆路由）
CANON_AKR_SEEDS = [
    "2310.11511",  # Self-RAG (ICLR 2024 Oral)
    "2403.14403",  # Adaptive-RAG (NAACL 2024)
    "2401.15884",  # CRAG: Corrective RAG
    "2405.14831",  # HippoRAG (NeurIPS 2024)
    "2502.14802",  # HippoRAG 2 (ICML 2025)
    "2410.05779",  # LightRAG (EMNLP 2025)
    "2410.08815",  # StructRAG (ICLR 2025)
    "2410.04739",  # TableRAG (NeurIPS 2024)
    "2407.08223",  # Speculative RAG (ICLR 2025)
    "2410.07176",  # Astute RAG (ACL 2025)
    "2405.15556",  # RobustRAG (ICML 2024)
    "2407.02485",  # RankRAG (NeurIPS 2024)
    "2403.10131",  # RAFT (COLM 2024)
    "2311.09210",  # Chain-of-Note (EMNLP 2024)
    "2305.06983",  # FLARE (EMNLP 2023)
    "2403.10081",  # DRAGIN (ACL 2024)
    "2406.18665",  # RouteLLM (ICLR 2025)
    "2503.09516",  # Search-R1 (COLM 2025)
    "2503.05592",  # R1-Searcher
    "2504.03160",  # DeepResearcher
    "2502.12110",  # A-MEM (NeurIPS 2025)
    "2310.08560",  # MemGPT
    "2504.19413",  # Mem0
    "2411.06037",  # Sufficient Context (ICLR 2025)
    "2404.16130",  # GraphRAG (Microsoft)
    "2408.08921",  # HybridRAG / TAG
    "2409.14924",  # MemoRAG (WWW 2025)
    "2501.09136",  # Agentic RAG Survey
    "2501.14368",  # CoRAG (Chain-of-Retrieval)
    "2406.12775",  # InstructRAG (ICLR 2025)
    "2402.03367",  # ReadAgent
    "2406.04744",  # LongRAG
    "2407.16833",  # Long Context vs RAG (EMNLP 2024)
    "2402.19473",  # RouterBench
    "2404.14618",  # Hybrid LLM Routing (ICLR 2024)
    "2410.10813",  # LongMemEval (ICLR 2025)
    "2607.25765",  # WorkSurface-Bench (AKR 主线基准)
]

# 26 组顶会评论 × AKR 核心主题定向检索
ARXIV_QUERIES = [
    # --- ICLR ---
    ('co:ICLR AND (ti:RAG OR ti:retrieval OR ti:routing OR ti:router)', 65),
    ('co:ICLR AND (ti:memory OR ti:knowledge OR ti:search OR ti:agentic) AND (abs:retrieval OR abs:RAG OR abs:routing OR abs:memory OR abs:knowledge)', 65),
    ('co:ICLR AND (ti:table OR ti:SQL OR ti:graph OR ti:tool) AND (abs:retrieval OR abs:RAG OR abs:knowledge OR abs:agent)', 55),
    # --- NeurIPS ---
    ('co:NeurIPS AND (ti:RAG OR ti:retrieval OR ti:routing OR ti:router)', 65),
    ('co:NeurIPS AND (ti:memory OR ti:knowledge OR ti:search OR ti:agentic) AND (abs:retrieval OR abs:RAG OR abs:routing OR abs:memory OR abs:knowledge)', 65),
    ('co:NeurIPS AND (ti:table OR ti:SQL OR ti:graph OR ti:tool) AND (abs:retrieval OR abs:RAG OR abs:knowledge OR abs:agent)', 55),
    # --- ICML ---
    ('co:ICML AND (ti:RAG OR ti:retrieval OR ti:routing OR ti:router OR ti:memory OR ti:search)', 65),
    ('co:ICML AND (ti:knowledge OR ti:tool OR ti:agent OR ti:graph) AND (abs:retrieval OR abs:RAG OR abs:routing OR abs:memory)', 55),
    # --- ACL ---
    ('co:ACL AND (ti:RAG OR ti:retrieval OR ti:routing OR ti:router)', 65),
    ('co:ACL AND (ti:knowledge OR ti:memory OR ti:table OR ti:graph) AND (abs:retrieval OR abs:RAG OR abs:routing OR abs:agent)', 65),
    ('co:ACL AND (ti:search OR ti:agentic OR ti:boundary OR ti:abstain OR ti:verify OR ti:hallucination) AND (abs:retrieval OR abs:RAG OR abs:knowledge)', 55),
    # --- EMNLP ---
    ('co:EMNLP AND (ti:RAG OR ti:retrieval OR ti:routing OR ti:router)', 65),
    ('co:EMNLP AND (ti:knowledge OR ti:memory OR ti:table OR ti:graph OR ti:search) AND (abs:retrieval OR abs:RAG OR abs:routing OR abs:agent)', 65),
    # --- NAACL ---
    ('co:NAACL AND (ti:RAG OR ti:retrieval OR ti:routing OR ti:knowledge OR ti:memory OR ti:table OR ti:graph)', 60),
    # --- SIGIR ---
    ('co:SIGIR AND (ti:RAG OR ti:retrieval OR ti:routing OR ti:agent OR ti:knowledge OR ti:search OR ti:memory)', 65),
    # --- KDD ---
    ('co:KDD AND (ti:RAG OR ti:retrieval OR ti:routing OR ti:agent OR ti:knowledge OR ti:graph OR ti:table OR ti:memory)', 65),
    # --- WWW / WebConf ---
    ('(co:WWW OR co:WebConf) AND (ti:RAG OR ti:retrieval OR ti:routing OR ti:agent OR ti:knowledge OR ti:graph OR ti:memory)', 55),
    # --- AAAI ---
    ('co:AAAI AND (ti:RAG OR ti:retrieval OR ti:routing OR ti:knowledge OR ti:memory OR ti:agentic OR ti:table)', 60),
    # --- COLM / VLDB / SIGMOD / CIKM / WSDM / TACL ---
    ('(co:COLM OR co:VLDB OR co:SIGMOD OR co:CIKM OR co:WSDM OR co:TACL) AND (ti:RAG OR ti:retrieval OR ti:routing OR ti:agent OR ti:SQL OR ti:table OR ti:knowledge OR ti:memory)', 65),
    # --- 精准 AKR 核心问题高召回（补漏未在 comment 标顶会的经典与 2025-2026 前沿论文，再用 OpenAlex 补标顶会） ---
    ('ti:"adaptive retrieval" OR ti:"adaptive RAG" OR ti:"knowledge routing" OR ti:"query routing" OR ti:"retrieval routing"', 50),
    ('ti:"agentic RAG" OR ti:"agentic search" OR ti:"deep research" OR ti:"corrective retrieval" OR ti:"reflective retrieval"', 50),
    ('ti:"GraphRAG" OR ti:"HippoRAG" OR ti:"TableRAG" OR ti:"StructRAG" OR ti:"HybridRAG" OR ti:"LightRAG" OR ti:"MemoRAG"', 50),
    ('ti:"knowledge boundary" OR ti:"sufficient context" OR ti:"when to retrieve" OR ti:"selective retrieval" OR ti:"epistemic" AND abs:retrieval', 50),
    ('(ti:heterogeneous OR ti:"multi-source" OR ti:hybrid) AND (ti:retrieval OR ti:RAG OR ti:QA) AND (abs:table OR abs:graph OR abs:structured OR abs:SQL)', 55),
    ('(ti:"data agent" OR ti:"enterprise" OR ti:"workspace" OR ti:"database agent") AND (abs:SQL OR abs:table OR abs:RAG OR abs:knowledge OR abs:document)', 50),
    ('(ti:"agent memory" OR ti:"memory management" OR ti:"context routing" OR ti:"context engineering") AND (abs:LLM OR abs:agent OR abs:retrieval)', 50),
]

# 严格排除与 AKR 无关的领域（视觉/机器人/生图/生视频/3D/音频/医疗影像/纯硬件/纯分子生物/纯推荐广告等）
NEGATIVE_DOMAIN_RE = re.compile(
    r"\b(?:robot|robotics|robotic|embodied|manipulation|humanoid|locomotion|grasp|grasping|"
    r"autonomous driving|self-driving|lidar|point cloud|3d gaussian|gaussian splatting|nerf|"
    r"text-to-image|text-to-video|image generation|video generation|video editing|image editing|"
    r"diffusion model|latent diffusion|image super-resolution|inpainting|object detection|"
    r"semantic segmentation|instance segmentation|pose estimation|depth estimation|optical flow|"
    r"speech recognition|text-to-speech|audio generation|music generation|voice cloning|asr|tts|"
    r"medical imaging|radiology|mri|ct scan|pathology|x-ray|ultrasound|histopathology|ecg|eeg|"
    r"protein folding|molecule|molecular|drug discovery|crystal|materials science|weather forecast|"
    r"wireless|5g|6g|antenna|vlsi|fpga|chip design|photonic|quantum circuit|battery|"
    r"federated learning|differential privacy|backdoor attack|trojan|watermarking images|"
    r"click-through rate|ctr prediction|collaborative filtering|sequential recommendation|"
    r"visual grounding|referring expression|image captioning|video captioning|egocentric video|"
    r"multimodal retrieval|image-text retrieval|text-video retrieval|cross-modal retrieval|"
    r"person re-identification|face recognition|deepfake|spatial convolution|attention-routed expert)\b",
    re.IGNORECASE,
)

# AKR 强正相关核心信号词
AKR_CORE_PATTERNS = [
    # 1. 跨面与多源路由 / 自适应检索
    (r"\b(?:knowledge rout|query rout|retrieval rout|adaptive rag|adaptive retrieval|dynamic retrieval|"
     r"when to retrieve|selective retrieval|router|routing|route llm|model routing|source selection|"
     r"retriever selection|cost-aware|budget-aware|retrieval decision|hybrid routing|multi-source)\b", 4, "跨面与多源路由"),
    # 2. 表格 × 图 × 文档异构协同
    (r"\b(?:graphrag|graph rag|hipporag|lightrag|structrag|tablerag|hybridrag|table-text|table and text|"
     r"structured and unstructured|heterogeneous knowledge|heterogeneous data|knowledge graph.*rag|"
     r"rag.*knowledge graph|text-to-sql|nl2sql|sql.*rag|data agent|database agent|enterprise knowledge|"
     r"workspace|file graph|dependency graph|semi-structured|hybridqa|ott-qa|multitable|relational database)\b", 4, "表格×图×文档协同"),
    # 3. Agentic RAG 与多跳主动取证
    (r"\b(?:agentic rag|agentic search|search-r1|r1-searcher|deep research|deepresearch|deep search|"
     r"active retrieval|iterative retrieval|multi-hop retrieval|multi-hop qa|interleaved retrieval|"
     r"chain-of-retrieval|corag|flare|dragin|ircot|agentic information|search engine.*rl|"
     r"reinforcement learning.*search|evidence gathering|multi-step retrieval)\b", 4, "Agentic RAG 与多跳取证"),
    # 4. 认识边界、验证与防负迁移
    (r"\b(?:self-rag|self-reflective|corrective retrieval|crag|astute rag|robustrag|speculative rag|"
     r"sufficient context|sufficiency|knowledge boundary|epistemic|abstention|abstain|refusal|"
     r"counterfactual|negative transfer|retrieval noise|noisy retrieval|conflicting knowledge|"
     r"knowledge conflict|faithfulness|citation verification|attribution|hallucination.*rag|"
     r"rag.*hallucination|chain-of-note|evidence verification|fact verification|self-critique)\b", 4, "认识边界与验证抗噪"),
    # 5. 记忆路由与上下文压缩
    (r"\b(?:agent memory|episodic memory|working memory|memory routing|memory management|long-term memory|"
     r"memgpt|a-mem|mem0|memorag|readagent|longmemeval|context routing|context compression|"
     r"context engineering|long-context.*rag|rag.*long-context|longrag|memory-augmented|"
     r"hierarchical memory|graph memory|temporal memory)\b", 3, "记忆路由与上下文控制"),
    # 6. 多智能体协同与工具编排
    (r"\b(?:tool routing|tool selection|tool retrieval|tool learning|tool-augmented|multi-agent.*rag|"
     r"multi-agent.*retrieval|multi-agent.*knowledge|planner.*executor|verifier.*agent|"
     r"knowledge-intensive.*agent|mcp|workflow orchestration|tool orchestration|function calling.*retrieval)\b", 3, "多智能体与工具编排"),
]

# 顶会标准识别正则（严格排除 submitted / under review / rejected / workshop）
REJECT_COMMENT_RE = re.compile(
    r"\b(?:submitted\s+to|under\s+review|in\s+review|rejected|withdrawn|preprint\s+under|work\s+in\s+progress)\b",
    re.IGNORECASE,
)

TOP_VENUES_DEF = [
    ("ICLR", re.compile(r"\bICLR\b|International Conference on Learning Representations", re.I)),
    ("NeurIPS", re.compile(r"\bNeurIPS\b|\bNIPS\b|Neural Information Processing Systems", re.I)),
    ("ICML", re.compile(r"\bICML\b|International Conference on Machine Learning", re.I)),
    ("ACL", re.compile(r"(?<![A-Z])ACL(?![A-Z])|Annual Meeting of the Association for Computational Linguistics", re.I)),
    ("EMNLP", re.compile(r"\bEMNLP\b|Empirical Methods in Natural Language Processing", re.I)),
    ("NAACL", re.compile(r"\bNAACL\b|North American Chapter of the Association for Computational Linguistics", re.I)),
    ("SIGIR", re.compile(r"\bSIGIR\b|Research and Development in Information Retrieval", re.I)),
    ("KDD", re.compile(r"\bKDD\b|\bSIGKDD\b|Knowledge Discovery and Data Mining", re.I)),
    ("WWW", re.compile(r"\bWWW\b|\bTheWebConf\b|\bWebConf\b|ACM Web Conference", re.I)),
    ("AAAI", re.compile(r"\bAAAI\b|AAAI Conference on Artificial Intelligence", re.I)),
    ("COLM", re.compile(r"\bCOLM\b|Conference on Language Modeling", re.I)),
    ("VLDB/SIGMOD", re.compile(r"\bVLDB\b|\bPVLDB\b|\bSIGMOD\b|\bICDE\b", re.I)),
    ("CIKM/WSDM/TACL", re.compile(r"\bCIKM\b|\bWSDM\b|\bTACL\b|\bTPAMI\b|\bTKDE\b|\bTOIS\b|\bECIR\b|\bCOLING\b|\bIJCAI\b|\bEACL\b", re.I)),
]


def parse_venue_from_comment(comment: str, published_year: int) -> tuple[str, int, str]:
    """从 arXiv comment 中提取真实录用顶会、年份与等级标签（Oral/Spotlight/Main/Findings）。"""
    c = (comment or "").strip()
    if not c or REJECT_COMMENT_RE.search(c):
        return "", published_year, ""
    # 排除单纯的 workshop（除非同时有主会）
    is_workshop_only = bool(re.search(r"\bworkshop\b", c, re.I)) and not bool(
        re.search(r"\b(?:main|findings|oral|spotlight|poster|proceedings|accepted\s+(?:at|to|by)\s+(?:ICLR|NeurIPS|ICML|ACL|EMNLP|NAACL|SIGIR|KDD|WWW|AAAI|COLM|VLDB|SIGMOD))\b", c, re.I)
    )
    if is_workshop_only:
        return "", published_year, ""

    for vname, pat in TOP_VENUES_DEF:
        if pat.search(c):
            # 提取最接近的年份 2022–2026
            ym = re.search(r"\b(202[2-6])\b", c)
            yr = int(ym.group(1)) if ym else published_year
            tier = ""
            if re.search(r"\b(?:best\s+paper|outstanding\s+paper)\b", c, re.I):
                tier = "Best Paper"
            elif re.search(r"\boral\b", c, re.I):
                tier = "Oral"
            elif re.search(r"\bspotlight\b", c, re.I):
                tier = "Spotlight"
            elif re.search(r"\bfindings\b", c, re.I):
                tier = "Findings"
            elif re.search(r"\bmain\b", c, re.I):
                tier = "Main"
            return vname, yr, tier
    return "", published_year, ""


def parse_venue_from_openalex(work: dict[str, Any], fallback_year: int) -> tuple[str, int]:
    """从 OpenAlex locations 中识别已发表顶会（补足 arXiv comment 未填写的顶会录用）。"""
    sources = []
    pl = work.get("primary_location") or {}
    if (pl.get("source") or {}).get("display_name"):
        sources.append(pl["source"]["display_name"])
    for loc in work.get("locations") or []:
        dn = (loc.get("source") or {}).get("display_name")
        if dn and dn not in sources:
            sources.append(dn)

    for src in sources:
        if re.search(r"\bworkshop\b", src, re.I):
            continue
        for vname, pat in TOP_VENUES_DEF:
            if pat.search(src):
                yr = work.get("publication_year") or fallback_year
                if 2022 <= yr <= 2026:
                    return vname, int(yr)
                return vname, fallback_year
    return "", fallback_year


def classify_akr_paper(title: str, abstract: str) -> tuple[bool, int, str]:
    """判断论文是否强相关于 AKR 科研主线，返回 (是否保留, 相关分, 最佳 AKR 维度)。"""
    t_low = title.lower()
    full = f"{title} {abstract}".lower()

    # 1) 硬排除明确无关领域（标题命中直接排除；摘要密集命中且无强 RAG/Routing 词也排除）
    if NEGATIVE_DOMAIN_RE.search(t_low):
        return False, 0, ""
    neg_hits = len(NEGATIVE_DOMAIN_RE.findall(full))
    if neg_hits >= 3 and not re.search(r"\b(?:rag|retrieval-augmented|knowledge routing|agentic search|table-text|sql)\b", t_low):
        return False, 0, ""

    # 排除纯综述但毫无 RAG/Routing/Memory/Agent/Knowledge 关联的泛泛文章
    # 必须与 LLM / RAG / Retrieval / Knowledge / Agent / QA / Memory / SQL / Graph 有关
    if not re.search(r"\b(?:rag|retrieval|llm|language model|agent|knowledge|memory|qa|question answering|search|sql|table|routing|router)\b", full):
        return False, 0, ""

    # 2) 按 6 大 AKR 维度打分
    dim_scores: dict[str, int] = {}
    total_score = 0
    for pat_str, weight, dim_name in AKR_CORE_PATTERNS:
        t_hits = len(re.findall(pat_str, t_low, re.I))
        a_hits = len(re.findall(pat_str, abstract.lower(), re.I))
        sc = t_hits * (weight * 3) + min(a_hits, 4) * weight
        if sc > 0:
            dim_scores[dim_name] = dim_scores.get(dim_name, 0) + sc
            total_score += sc

    # 额外通用 RAG / Retrieval / QA 标题加权
    if re.search(r"\b(?:retrieval-augmented|\brag\b|knowledge graph|table qa|multi-hop|tool use|tool-use|query routing|knowledge routing)\b", t_low):
        total_score += 8

    if total_score < 8 or not dim_scores:
        return False, 0, ""

    # 选得分最高的 AKR 灵感维度
    best_dim = max(dim_scores.items(), key=lambda kv: kv[1])[0]
    return True, total_score, best_dim


def fetch_arxiv_entries(params: dict[str, Any]) -> list[dict[str, Any]]:
    url = "https://export.arxiv.org/api/query"
    for attempt in range(2):
        try:
            r = requests.get(url, params=params, headers=HEADERS, timeout=30)
            if r.status_code == 200:
                root = ET.fromstring(r.text)
                out = []
                for e in root.findall("a:entry", NS):
                    id_url = (e.findtext("a:id", "", NS) or "").strip()
                    m = re.search(r"(\d{4}\.\d{4,5})", id_url)
                    if not m:
                        continue
                    aid = m.group(1)
                    title = re.sub(r"\s+", " ", (e.findtext("a:title", "", NS) or "")).strip()
                    abstract = re.sub(r"\s+", " ", (e.findtext("a:summary", "", NS) or "")).strip()
                    comment = re.sub(r"\s+", " ", (e.findtext("ar:comment", "", NS) or "")).strip()
                    published = (e.findtext("a:published", "", NS) or "").strip()[:10]
                    authors = [
                        re.sub(r"\s+", " ", (au.findtext("a:name", "", NS) or "")).strip()
                        for au in e.findall("a:author", NS)
                    ]
                    cats = [c.attrib.get("term", "") for c in e.findall("a:category", NS)]
                    if title and abstract:
                        out.append({
                            "arxiv_id": aid,
                            "arxiv_url": f"https://arxiv.org/abs/{aid}",
                            "pdf_url": f"https://arxiv.org/pdf/{aid}.pdf",
                            "title": title,
                            "abstract": abstract,
                            "comment": comment,
                            "published": published,
                            "pub_year": int(published[:4]) if published[:4].isdigit() else 2025,
                            "authors": [a for a in authors if a],
                            "categories": cats,
                        })
                return out
        except Exception as ex:
            print(f"  WARN arxiv err: {ex}", flush=True)
        time.sleep(3)
    return []


def collect_local_akr_seeds() -> list[str]:
    ids = set(CANON_AKR_SEEDS)
    for p in [WORKSPACE_ROOT / "AGENTS.md", WORKSPACE_ROOT / "STATUS.md"] + \
             list((WORKSPACE_ROOT / "research_ledger").glob("*")) + \
             list((WORKSPACE_ROOT / "literature").glob("*")):
        if p.is_file():
            ids.update(re.findall(r"\b(2[3-6]\d{2}\.\d{4,5})\b", p.name))
            if p.suffix in (".md", ".json", ".txt"):
                try:
                    ids.update(re.findall(r"\b(2[3-6]\d{2}\.\d{4,5})\b", p.read_text(encoding="utf-8", errors="ignore")))
                except Exception:
                    pass
    return sorted(ids)


def enrich_with_openalex(papers: list[dict[str, Any]]) -> None:
    """批量用 OpenAlex 补齐真实顶会出处与学术引用量（cited_by_count）。"""
    print(f"[OpenAlex] 批量补标 {len(papers)} 篇候选论文的顶会录用与引用量...", flush=True)
    by_id = {p["arxiv_id"]: p for p in papers}
    aids = list(by_id.keys())
    batch_sz = 35
    hit_cnt = 0

    for i in range(0, len(aids), batch_sz):
        chunk = aids[i:i + batch_sz]
        doi_filter = "|".join(f"https://doi.org/10.48550/arXiv.{a}" for a in chunk)
        try:
            r = requests.get(
                "https://api.openalex.org/works",
                params={
                    "filter": f"doi:{doi_filter}",
                    "select": "doi,publication_year,cited_by_count,primary_location,locations",
                    "per-page": 50,
                },
                headers=HEADERS,
                timeout=20,
            )
            if r.status_code == 200:
                for w in r.json().get("results") or []:
                    doi = (w.get("doi") or "").lower()
                    m = re.search(r"arxiv\.(\d{4}\.\d{4,5})", doi)
                    if not m or m.group(1) not in by_id:
                        continue
                    p = by_id[m.group(1)]
                    p["citations"] = int(w.get("cited_by_count") or 0)
                    hit_cnt += 1
                    if not p["venue"]:
                        ov, oyr = parse_venue_from_openalex(w, p["pub_year"])
                        if ov:
                            p["venue"] = ov
                            p["venue_year"] = oyr
                            p["venue_source"] = "openalex"
        except Exception as ex:
            print(f"  WARN OpenAlex batch err: {ex}", flush=True)
        time.sleep(0.35)

    print(f"[OpenAlex Done] 命中引用信息 {hit_cnt}/{len(papers)} 篇，已确认顶会论文总数: {sum(1 for p in papers if p['venue'])}", flush=True)


def main() -> None:
    raw_by_id: dict[str, dict[str, Any]] = {}

    # 1) 抓取本地 AKR 种子 + 必收标杆论文
    seed_ids = collect_local_akr_seeds()
    print(f"[Seeds] 批量拉取 {len(seed_ids)} 篇 AKR 本地/标杆种子论文...", flush=True)
    for i in range(0, len(seed_ids), 35):
        chunk = seed_ids[i:i + 35]
        entries = fetch_arxiv_entries({"id_list": ",".join(chunk), "max_results": len(chunk)})
        for e in entries:
            e["is_seed"] = True
            raw_by_id[e["arxiv_id"]] = e
        time.sleep(2.2)
    print(f"  -> 种子成功拉取: {len(raw_by_id)} 篇", flush=True)

    # 2) 执行 26 组顶会 × AKR 主题检索
    for idx, (q, max_res) in enumerate(ARXIV_QUERIES, 1):
        entries = fetch_arxiv_entries({
            "search_query": q,
            "max_results": max_res,
            "sortBy": "relevance" if idx >= 20 else "submittedDate",
            "sortOrder": "descending",
        })
        new_cnt = 0
        for e in entries:
            aid = e["arxiv_id"]
            if aid not in raw_by_id:
                e["is_seed"] = False
                raw_by_id[aid] = e
                new_cnt += 1
        print(f"[arXiv {idx:02d}/{len(ARXIV_QUERIES)}] fetched={len(entries):2d}, new={new_cnt:2d}, pool={len(raw_by_id)} | {q[:56]}", flush=True)
        time.sleep(1.8)

    # 3) 严格 AKR 相关性过滤 + 顶会解析（仅保留 2023–2026）
    kept: list[dict[str, Any]] = []
    for p in raw_by_id.values():
        if p["pub_year"] < 2023:
            continue
        ok, rel_score, akr_dim = classify_akr_paper(p["title"], p["abstract"])
        if not ok and not p.get("is_seed"):
            continue
        if not ok and p.get("is_seed"):
            # 本地种子若明显偏题（如纯医疗/纯评测不相关）也排除
            if NEGATIVE_DOMAIN_RE.search(p["title"]):
                continue
            rel_score = 10
            akr_dim = "跨面与多源路由"

        venue, vyear, vtier = parse_venue_from_comment(p["comment"], p["pub_year"])
        p["akr_score"] = rel_score
        p["akr_dim"] = akr_dim
        p["venue"] = venue
        p["venue_year"] = vyear
        p["venue_tier"] = vtier
        p["venue_source"] = "arxiv_comment" if venue else ""
        p["citations"] = 0
        kept.append(p)

    print(f"[Filter] AKR 严格过滤后剩余高质量候选: {len(kept)} 篇（arXiv 评论已确认顶会: {sum(1 for x in kept if x['venue'])} 篇）", flush=True)

    # 4) 先按初排分数取前 420 篇做 OpenAlex 顶会与引用补标（避免浪费请求）
    kept.sort(key=lambda x: (-(1 if x["venue"] else 0), -(1 if x.get("is_seed") else 0), -x["akr_score"], -x["pub_year"]))
    top_for_oa = kept[:420]
    enrich_with_openalex(top_for_oa)

    # 5) 最终综合排序：明确顶会录用最高优先 + AKR 相关性 + 高引用/标杆种子 + 2024–2026 新近度
    def final_rank_score(p: dict[str, Any]) -> float:
        s = 0.0
        if p["venue"]:
            s += 120.0
            if p["venue"] in ("ICLR", "NeurIPS", "ICML", "ACL", "EMNLP", "NAACL", "SIGIR", "KDD", "WWW"):
                s += 25.0
            if p["venue_tier"] in ("Best Paper", "Oral", "Spotlight"):
                s += 18.0
        if p.get("is_seed"):
            s += 45.0
        s += min(p["akr_score"], 50) * 1.4
        cit = p.get("citations", 0)
        if cit >= 500:
            s += 45.0
        elif cit >= 150:
            s += 32.0
        elif cit >= 50:
            s += 20.0
        elif cit >= 15:
            s += 10.0
        if p["venue_year"] >= 2025:
            s += 12.0
        return s

    for p in top_for_oa:
        p["rank_score"] = round(final_rank_score(p), 2)
        if not p["venue"]:
            p["venue"] = "arXiv 前沿"

    top_for_oa.sort(key=lambda x: (-x["rank_score"], -x.get("citations", 0), -x["pub_year"]))

    # 仅保留：已确认顶会论文 OR 高影响/高相关 AKR 标杆前沿论文（如引>=15 或 种子 或 2025-2026 高AKR分）
    final_pool = [
        p for p in top_for_oa
        if p["venue"] != "arXiv 前沿" or p.get("is_seed") or p.get("citations", 0) >= 15 or (p["pub_year"] >= 2025 and p["akr_score"] >= 20)
    ][:320]

    (DATA_DIR / "akr_papers_pool.json").write_text(
        json.dumps({"count": len(final_pool), "papers": final_pool}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(f"\n=== AKR 顶会候选池完成: {len(final_pool)} 篇 ===")
    print("Venues:", dict(Counter(p["venue"] for p in final_pool)))
    print("Years:", dict(Counter(p["venue_year"] for p in final_pool)))
    print("AKR Dims:", dict(Counter(p["akr_dim"] for p in final_pool)))


if __name__ == "__main__":
    main()
