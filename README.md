# AKR 顶会论文主架构图灵感画廊

面向 **AKR（异构企业知识面的跨面知识路由与协同取证 / Agentic Knowledge Routing）** 研究与论文绘图的 216-DPI 顶会论文主架构图精选画廊。

- **在线画廊**：部署 GitHub Pages 后直接打开根路径 `index.html`（亦支持本地双击离线浏览）
- **收录规模**：`174` 张 100% 人工视觉巡检通过的论文主架构图（Figure 1 / 2），其中 **`158` 篇（90.8%）为明确录用顶会**（`ACL 43 / ICLR 30 / EMNLP 28 / NeurIPS 16 / ICML 11 / WWW 9 / SIGIR 8 / KDD 4 / NAACL 3 / COLM 3 / AAAI 2 / TACL 1`）
- **核心特性**：
  - 5 维彩色胶囊筛选（**科研 Taste 分级 S/A/B/C** / 重点借鉴 / 顶会 / 年份 / 6 大 AKR 维度 / 5 类图型）+ 全文中英文检索 + URL 状态同步
  - **全量 174 篇三维科研 Taste 图文量化评分**（动机破框 M / 逻辑直觉 L / 主图审美 A，各 1–5 分、满分 15 分，附大白话类比与三维精准评语，支持按总分/单维/避坑排序）
  - JS 最短列有序无裁切瀑布流 + 840px WebP 缩略图秒开
  - 灯箱支持 **50%–400% 滚轮缩放与拖拽平移**、三维 Taste 量化评估卡、主图 Caption 与官方英文摘要对照、**一键「切换中文摘要 / 查看英文原文」**、下载原图、复制 BibTeX、本地收藏与 CSV/Markdown 导出

## 目录结构

```text
├── index.html                  # 主画廊单页应用（离线双击 + GitHub Pages 双兼容）
├── TASTE_EVALUATION_REPORT.md  # 174 篇论文三维科研 Taste 量化评估完整报告与全量总表
├── .nojekyll                   # GitHub Pages 静态资源配置
├── images/                     # 174 张 216-DPI 论文主架构图原图 (PNG)
├── thumbs/                     # 174 张 840px WebP 轻量化缩略图
├── data/
│   ├── figures.json            # 全量元数据（含三维 Taste 评分、评语、顶会、引用、中英文翻译）
│   └── manifest.csv            # Excel 友好汇总表（含 Taste 评分列）
└── scripts/                    # 顶会论文检索、PDF 216-DPI 提取与画廊构建脚本
```
