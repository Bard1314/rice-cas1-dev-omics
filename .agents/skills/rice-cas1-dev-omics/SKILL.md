---
name: rice-cas1-dev-omics
description: 水稻生长发育与生殖发育中科院大类1区高通量测序文章与数据集知识库（共64项：56项2025升级版中科院大类1区核心研究 + 8项分区变动/2区/经典芯片补充备忘）。涵盖全生育期跨器官图谱、营养生长（根/冠根与侧根原基/分蘖/根状茎/叶片梯度/叶枕）、生殖发育（花序与幼穗分生组织/花药减数分裂/雌蕊/精卵中央细胞单细胞/合子激活ZGA/胚乳与胚胎分化/基因组印记/种子萌发）及跨组织表观/翻译/三维基因组。当任务涉及调用水稻发育测序资料库、查找水稻某器官/时期参考图谱（如ZH11、Nipponbare、93-11、MH63、ZS97）、设计跨数据集整合管线或核对文献数据时调用。
---

# 水稻生长发育与生殖发育（中科院1区）测序资料库 (`rice-cas1-dev-omics`)

本技能是一个**完全自包含（Self-contained）、跨 Agent 平台通用**的水稻（*Oryza sativa* 及关键野生稻对照）生长发育与生殖发育高通量测序知识库，完整收录 **64 项**研究（**56 项 2025 年升级版中科院大类 1 区主表 + 8 项分区调整/2区/经典芯片补充备忘**）。

## 1. 目录结构与内置数据资产

本技能包包含以下相对路径文件（无需联网即可本地读取与检索）：

```text
rice-cas1-dev-omics/
├── SKILL.md                                           # 技能说明与字段规范
├── references/
│   ├── rice_cas1_dev_omics_atlas.json                 # 全量64条结构化JSON数据库（推荐程序化筛选）
│   ├── rice_cas1_dev_omics_atlas.csv                  # UTF-8 CSV平铺表（适合 pandas / R / awk 读取）
│   └── rice_cas1_developmental_omics_catalog.md       # 按六大发育模块排版的完整中文Markdown登记总表
└── scripts/
    └── query_rice_atlas.py                            # 零第三方依赖的 Python 3 命令行检索工具
```

### JSON 核心字段说明（`references/rice_cas1_dev_omics_atlas.json`）
- `id`：`RICE-CAS1-01` 至 `RICE-CAS1-56`（严格中科院大类1区主表），`RICE-SUPP-01` 至 `RICE-SUPP-08`（补充备忘）
- `is_cas_tier1_2025`：布尔值（`true` = 2025升级版中科院大类1区；`false` = 补充备忘）
- `role_tag`：`核心·WT图谱` / `核心+辅助` / `辅助·调控/对比`
- `tech_tier`：`Tier 1`（单细胞/空间/单细胞配子合子）、`Tier 2`（LCM/TRAP-seq/多时期转录组与小RNA）、`Tier 3`（ATAC/ChIP/BS-seq/m6A/Ribo-seq/Hi-C/ChIA-PET）
- `module_code`：`M1_PanOrgan`、`M2_Vegetative`、`M3_Inflorescence_Male`、`M4_Pistil_Gamete_Zygote`、`M5_Seed_Endosperm_Embryo`、`M6_MultiTissue_Reference`、`SUPP_Memo`
- `authors`, `year`, `title`, `journal`, `doi`, `pmid`
- `cultivar`：品种遗传背景（如 `ZH11`、`Nipponbare`、`93-11`、`Kitaake`、`MH63`、`ZS97`）
- `organ_tags`：标准化器官检索标签数组（如 `endosperm`, `embryo`, `zygote`, `egg_cell`, `sperm_cell`, `pistil`, `anther`, `panicle`, `root`, `leaf`, `pan-organ`）
- `dev_stages`：精确发育分期（如 `2, 5, 8, 12 DAP`、`2.5, 5, 9 HAP`、`6, 24, 36, 48 HAI`、`10大器官×61时期`）
- `modalities`：测序技术数组（如 `Stereo-seq`, `snRNA-seq`, `10x Multiome`, `scATAC-seq`, `LCM-RNA-seq`, `BS-seq`, `Ribo-seq`, `scHi-C`, `ChIA-PET`）
- `scale_resolution`, `data_summary`, `known_portals_accessions`

---

## 2. 不同 Agent 环境下的调用方式

### 方式 A：本地/CLI 类 Agent（Claude Code、Codex、Gemini CLI、Cursor、Cline 等）
直接基于当前 `SKILL.md` 所在目录（记为 `<SKILL_DIR>`）运行内置零依赖检索脚本（脚本会自动定位 `../references/rice_cas1_dev_omics_atlas.json`），避免一次性读取全部文本占用过多上下文：

```bash
# 1. 按器官筛选严格中科院1区研究（例如胚乳 endosperm、合子 zygote、根 root、幼穗 panicle）
python3 "<SKILL_DIR>/scripts/query_rice_atlas.py" --organ endosperm --cas1-only

# 2. 按品种背景 + 测序模态联合筛选（例如 ZH11 背景的空间转录组 Stereo-seq）
python3 "<SKILL_DIR>/scripts/query_rice_atlas.py" --cultivar ZH11 --modality Stereo-seq

# 3. 导出匹配子集为结构化 JSON 或 TSV 供下游分析管线读取
python3 "<SKILL_DIR>/scripts/query_rice_atlas.py" --module M4 --format json
python3 "<SKILL_DIR>/scripts/query_rice_atlas.py" --core-only --cas1-only --format tsv
```
也可直接读取 `<SKILL_DIR>/references/rice_cas1_dev_omics_atlas.json` 或 `<SKILL_DIR>/references/rice_cas1_developmental_omics_catalog.md`。

### 方式 B：Antigravity 云端环境（具备 `get_skill_resources` 工具时）
先调用 `get_skill_resources`（`name: "rice-cas1-dev-omics"`）按需拉取资源文件：
- 仅查数据：`filenames: ["references/rice_cas1_dev_omics_atlas.json"]`（或 `"references/rice_cas1_developmental_omics_catalog.md"`）
- 需命令行过滤：拉取 `["references/rice_cas1_dev_omics_atlas.json", "scripts/query_rice_atlas.py"]` 写入临时目录后运行 `python3 query_rice_atlas.py --db rice_cas1_dev_omics_atlas.json ...`。
