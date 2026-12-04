# rice-cas1-dev-omics

**水稻生长发育与生殖发育（中科院大类 1 区）高通量测序文章与数据集 Agent Skill 知识库**

共收录 **64 项**水稻发育组学研究：
- **56 项**严格对标 **2025 年升级版中科院大类 1 区**的核心测序研究（涵盖全生育期单细胞/空间转录组、营养生长器官、花序/花药发育、雌蕊/单细胞配子/合子基因组激活 ZGA、胚胎/胚乳分化/基因组印记/种子萌发、跨组织表观/翻译/三维基因组）
- **8 项**分区变动 / 中科院 2 区 / 前测序芯片经典参考备忘

---

## 一键安装给任意 AI Agent 使用

### 1. 使用 `npx skills` 安装（支持 Claude Code / Cursor / Codex / Gemini CLI / Cline）
```bash
npx skills add Bard1314/rice-cas1-dev-omics
```

### 2. 手动安装到全局或项目目录
```bash
git clone https://github.com/Bard1314/rice-cas1-dev-omics.git

# Claude Code
cp -r rice-cas1-dev-omics/skills/rice-cas1-dev-omics ~/.claude/skills/

# Gemini CLI / Antigravity 本地
cp -r rice-cas1-dev-omics/skills/rice-cas1-dev-omics ~/.gemini/skills/

# Codex CLI
cp -r rice-cas1-dev-omics/skills/rice-cas1-dev-omics ~/.codex/skills/

# 任意项目级挂载（Antigravity / Cursor / Gemini / Codex 通用）
mkdir -p <your-project>/.agents/skills
cp -r rice-cas1-dev-omics/skills/rice-cas1-dev-omics <your-project>/.agents/skills/
```

---

## 命令行快速筛选（零第三方依赖）

```bash
python3 skills/rice-cas1-dev-omics/scripts/query_rice_atlas.py --organ endosperm --cas1-only
python3 skills/rice-cas1-dev-omics/scripts/query_rice_atlas.py --cultivar ZH11 --modality Stereo-seq
python3 skills/rice-cas1-dev-omics/scripts/query_rice_atlas.py --module M4 --format json
```

## 仓库目录结构

- `skills/rice-cas1-dev-omics/`：标准可分发 Agent Skill 包（含 `SKILL.md`、`references/*.json|csv|md`、`scripts/query_rice_atlas.py`）
- `.agents/skills/rice-cas1-dev-omics/`：克隆或连接本仓库时供 AI Agent 自动挂载的工作区技能目录
- `CATALOG.md`：按六大发育模块排版的完整中文登记总表
- `data/rice_cas1_dev_omics_atlas.xlsx`：带筛选与链接的多工作表 Excel 工作簿
