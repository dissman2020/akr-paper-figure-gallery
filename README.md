# AKR 顶会论文主架构图灵感画廊

面向 **AKR（异构企业知识面的跨面知识路由与协同取证 / Agentic Knowledge Routing）** 研究与论文绘图的 216-DPI 顶会论文主架构图精选画廊。

- **在线画廊**：部署 GitHub Pages 后直接打开根路径 `index.html`（亦支持本地双击离线浏览）
- **收录规模**：`174` 张 100% 人工视觉巡检通过的论文主架构图（Figure 1 / 2），其中 **`158` 篇（90.8%）为明确录用顶会**（`ACL 43 / ICLR 30 / EMNLP 28 / NeurIPS 16 / ICML 11 / WWW 9 / SIGIR 8 / KDD 4 / NAACL 3 / COLM 3 / AAAI 2 / TACL 1`）
- **核心特性**：
  - 4 维彩色胶囊筛选（顶会 / 年份 / 6 大 AKR 灵感维度 / 5 类架构图型）+ 全文中英文检索 + URL 状态同步
  - JS 最短列有序无裁切瀑布流 + 840px WebP 缩略图秒开
  - 灯箱支持 **50%–400% 滚轮缩放与拖拽平移**、主图 Caption 与官方英文摘要对照、**一键「切换中文摘要 / 查看英文原文」**、下载原图、复制 BibTeX、本地收藏与 CSV/Markdown 导出

## 目录结构

```text
├── index.html          # 主画廊单页应用（离线双击 + GitHub Pages 双兼容）
├── .nojekyll           # GitHub Pages 静态资源配置
├── images/             # 174 张 216-DPI 论文主架构图原图 (PNG)
├── thumbs/             # 174 张 840px WebP 轻量化缩略图
├── data/
│   ├── figures.json    # 全量元数据（顶会、引用、中英文标题/图注/摘要）
│   └── manifest.csv    # Excel 友好汇总表
└── scripts/            # 顶会论文检索、PDF 216-DPI 提取与画廊构建脚本
```
