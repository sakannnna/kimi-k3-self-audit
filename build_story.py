#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_story.py — 「Kimi K3 能力证据地图」叙事化前端重构的数据层再加工

输入（同目录）：
  - evidence.json         定稿结构化数据（207 条证据）

输出：
  - evidence.json         写回：每条 evidence 新增
                          original_source_id / source_cluster /
                          independent_from_official / is_reproduction / scores{...}；
                          meta 新增 clusterStats（meta.counts 不变）
  - story_data.js         window.STORY_DATA = {...}（六幕叙事页数据）

规则文档：methodology.md「来源聚类与置信度评分规则」章节（本脚本为该章节的机械实现）。
纪律：所有数值只来自 evidence.json / research_notes 已有内容；聚类与打分是机械
启发规则，不"优化"任何结论；冲突全部保留。评分是结构化启发评分，不是真值。

复跑：python build_story.py
"""

import json
import re
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EVIDENCE_JSON = ROOT / "evidence.json"
OUT_JS = ROOT / "story_data.js"

# =============================================================================
# 1. 来源聚类
# =============================================================================
# 规则（与 methodology.md 一致）：
#   R1 同一发布者/机构/作者归一簇；同一媒体的不同文章归一簇。
#   R2 转载/镜像不单独成簇，归入原始出处簇（条目 limitations 中的既有说明保留）。
#   R3 多来源复合条目按首个署名来源（原始出处）归簇。
#   R4 官方渠道细分为五个簇：官方博客 / 官方文档 / 官方 GitHub / 官方 X 账号 / 署名论文。
#
# independent_from_official 判定：
#   - 官方五簇 = false；
#   - 第三方条目内容整体转述官方材料/官方发布信息、无独立增量 = false
#     （USR-12：21世纪经济报道转述月之暗面官方材料；API-16：多媒体转官方发布说明）；
#   - 第三方榜单/媒体条目仅以转引官方自报数字为内容 = false（本库中此类条目的
#     主要出处均已并入官方簇，无额外命中）；
#   - 其余第三方（与月之暗面无隶属/无官方供稿关系）= true。

CLUSTERS = {
    # —— 官方（independent_from_official = false）——
    "official_blog":    {"name": "Kimi 官方博客",            "official": True},
    "official_docs":    {"name": "Kimi 官方文档",            "official": True},
    "official_github":  {"name": "Moonshot AI 官方 GitHub",  "official": True},
    "official_x":       {"name": "Kimi 官方 X 账号",         "official": True},
    "official_paper":   {"name": "Kimi 团队署名论文",        "official": True},
    # —— 独立评测机构与公开榜单 ——
    "artificial_analysis": {"name": "Artificial Analysis",        "official": False},
    "vals_ai":             {"name": "Vals AI",                    "official": False},
    "benchlm":             {"name": "BenchLM",                    "official": False},
    "lmarena":             {"name": "LMArena / Arena.ai",         "official": False},
    "deepswe":             {"name": "DeepSWE（Datacurve）",       "official": False},
    "frontierswe":         {"name": "FrontierSWE（Proximal）",    "official": False},
    "swe_marathon":        {"name": "SWE-Marathon（Abundant AI）", "official": False},
    "programbench":        {"name": "ProgramBench 团队（vals.ai 镜像）", "official": False},
    "mathvision":          {"name": "MATH-Vision 团队",           "official": False},
    "livebench":           {"name": "LiveBench",                  "official": False},
    "matharena":           {"name": "MathArena（ETH Zurich）",    "official": False},
    "llm_stats":           {"name": "llm-stats.com",              "official": False},
    "opendatalab":         {"name": "OpenDataLab / OmniDocBench", "official": False},
    "mcpmark":             {"name": "MCPMark（eval-sys）",        "official": False},
    "github_platform":     {"name": "GitHub 平台状态（研究员核查）", "official": False},
    # —— 媒体与个人实测/分析 ——
    "nxcode":            {"name": "NxCode",                  "official": False},
    "kingy_ai":          {"name": "kingy.ai",                "official": False},
    "rohitai":           {"name": "Rohit Ramachandran（rohitai.com）", "official": False},
    "simon_willison":    {"name": "Simon Willison",          "official": False},
    "terry_lurie":       {"name": "Terry Lurie",             "official": False},
    "ethan_mollick":     {"name": "Ethan Mollick",           "official": False},
    "latent_space":      {"name": "Latent Space（AINews）",  "official": False},
    "buildfastwithai":   {"name": "Build Fast with AI",      "official": False},
    "aireiter":          {"name": "AIReiter",                "official": False},
    "huxiu":             {"name": "虎嗅",                    "official": False},
    "venturebeat":       {"name": "VentureBeat",             "official": False},
    "ifanr":             {"name": "爱范儿",                  "official": False},
    "sina_tech":         {"name": "新浪财经/新浪科技",       "official": False},
    "guixingren":        {"name": "硅星人",                  "official": False},
    "aitntnews":         {"name": "aitntnews",               "official": False},
    "geekpark":          {"name": "极客公园",                "official": False},
    "segmentfault":      {"name": "SegmentFault 思否",       "official": False},
    "netease_junwei":    {"name": "网易号「君伟说」",        "official": False},
    "cnblogs_htai":      {"name": "博客园 htai（转载）",     "official": False},
    "mydrivers":         {"name": "快科技",                  "official": False},
    "officechai":        {"name": "OfficeChai",              "official": False},
    "modemguides":       {"name": "Modem Guides",            "official": False},
    "felloai":           {"name": "FelloAI",                 "official": False},
    "linkloot":          {"name": "LinkLoot",                "official": False},
    "vettedconsumer":    {"name": "Vetted Consumer",         "official": False},
    "chuangyebang":      {"name": "创业邦",                  "official": False},
    "webreactiva":       {"name": "Web Reactiva",            "official": False},
    "mindstudio":        {"name": "MindStudio",              "official": False},
    "tencent_cloud_dev": {"name": "腾讯云开发者社区专栏",    "official": False},
    "vramcalculator":    {"name": "VRAMCalculator.com",      "official": False},
    "tokenmixai":        {"name": "tokenmixai（dev.to）",    "official": False},
    "therouter":         {"name": "TheRouter.ai",            "official": False},
    "datalearner":       {"name": "DataLearner",             "official": False},
    "wanflow":           {"name": "wanflow / kie.ai",        "official": False},
    "h89cn":             {"name": "h89.cn 博客",             "official": False},
    "portal_syndication": {"name": "门户同稿（新浪科技等，原始作者未署名）", "official": False},
    # —— 社媒与社区 ——
    "hacker_news":       {"name": "Hacker News 用户",        "official": False},
    "v2ex":              {"name": "V2EX 用户",               "official": False},
    "reddit_rkimi":      {"name": "Reddit r/kimi 用户（GMI Cloud 转述）", "official": False},
    "anon_social":       {"name": "匿名社媒用户（X/V2EX，经聚合转述）", "official": False},
    "astrbot_github":    {"name": "AstrBot 社区（GitHub Issue）", "official": False},
    # —— 转述官方材料（independent_from_official = false，见上方判定规则）——
    "media_roundup":     {"name": "多家媒体综合报道（转官方发布说明）", "official": False,
                          "independent_override": False},
    "jingji21":          {"name": "21世纪经济报道（转述官方材料）", "official": False,
                          "independent_override": False},
}

# 证据 ID → 簇（按 R1–R4 机械判定后的显式清单，可审计）
ID_TO_CLUSTER = {
    # OFF：官方博客为主；OFF-14/20 文档与博客复合按首个署名渠道细分；OFF-19 aireiter 实测
    "OFF-01": "official_blog", "OFF-02": "official_blog", "OFF-03": "official_blog",
    "OFF-04": "official_blog", "OFF-05": "official_blog", "OFF-06": "official_blog",
    "OFF-07": "official_blog", "OFF-08": "official_blog", "OFF-09": "official_blog",
    "OFF-10": "official_blog", "OFF-11": "official_blog", "OFF-12": "official_blog",
    "OFF-13": "official_x", "OFF-14": "official_docs", "OFF-15": "official_blog",
    "OFF-16": "official_blog", "OFF-17": "official_blog", "OFF-18": "official_blog",
    "OFF-19": "aireiter", "OFF-20": "official_blog",
    # API
    "API-01": "official_blog", "API-02": "official_docs", "API-03": "official_docs",
    "API-04": "official_docs", "API-05": "official_docs", "API-06": "official_docs",
    "API-07": "official_docs", "API-08": "official_docs", "API-09": "official_docs",
    "API-10": "official_docs", "API-11": "official_docs", "API-12": "official_github",
    "API-13": "official_github", "API-14": "github_platform", "API-15": "v2ex",
    "API-16": "media_roundup", "API-17": "aireiter", "API-18": "tokenmixai",
    # EVO
    "EVO-01": "official_github", "EVO-02": "official_github", "EVO-03": "official_blog",
    "EVO-04": "official_blog", "EVO-05": "official_blog", "EVO-06": "therouter",
    "EVO-07": "official_blog", "EVO-08": "official_blog", "EVO-09": "official_blog",
    "EVO-10": "official_blog", "EVO-11": "official_blog", "EVO-12": "wanflow",
    "EVO-13": "official_github",
    # CODE
    "CODE-01": "official_blog", "CODE-02": "deepswe", "CODE-03": "deepswe",
    "CODE-04": "artificial_analysis", "CODE-05": "programbench", "CODE-06": "frontierswe",
    "CODE-07": "swe_marathon", "CODE-08": "official_blog", "CODE-09": "official_blog",
    "CODE-10": "official_blog", "CODE-11": "artificial_analysis", "CODE-12": "nxcode",
    "CODE-13": "official_blog", "CODE-14": "official_blog", "CODE-15": "aireiter",
    "CODE-16": "ifanr",
    # AGT
    "AGT-01": "official_blog", "AGT-02": "benchlm", "AGT-03": "official_blog",
    "AGT-04": "official_blog", "AGT-05": "official_blog", "AGT-06": "official_blog",
    "AGT-07": "official_blog", "AGT-08": "benchlm", "AGT-09": "mcpmark",
    "AGT-10": "official_blog", "AGT-11": "official_blog", "AGT-12": "official_blog",
    "AGT-13": "official_blog", "AGT-14": "official_blog", "AGT-15": "official_blog",
    "AGT-16": "official_blog", "AGT-17": "astrbot_github", "AGT-18": "aireiter",
    "AGT-19": "artificial_analysis", "AGT-20": "official_blog",
    # VIS
    "VIS-01": "official_blog", "VIS-02": "official_blog", "VIS-03": "official_docs",
    "VIS-04": "official_blog", "VIS-05": "official_blog", "VIS-06": "official_github",
    "VIS-07": "mathvision", "VIS-08": "artificial_analysis", "VIS-09": "artificial_analysis",
    "VIS-10": "kingy_ai", "VIS-11": "guixingren", "VIS-12": "sina_tech",
    "VIS-13": "aitntnews", "VIS-14": "aireiter", "VIS-15": "opendatalab",
    # RES
    "RES-01": "official_blog", "RES-02": "official_blog", "RES-03": "llm_stats",
    "RES-04": "official_blog", "RES-05": "officechai", "RES-06": "official_blog",
    "RES-07": "benchlm", "RES-08": "official_blog", "RES-09": "official_blog",
    "RES-10": "official_blog", "RES-11": "official_blog", "RES-12": "official_blog",
    "RES-13": "nxcode", "RES-14": "nxcode", "RES-15": "official_blog",
    "RES-16": "official_blog", "RES-17": "official_docs", "RES-18": "tencent_cloud_dev",
    "RES-19": "mindstudio",
    # CTX
    "CTX-01": "official_blog", "CTX-02": "official_docs", "CTX-03": "official_docs",
    "CTX-04": "official_x", "CTX-05": "official_paper", "CTX-06": "official_paper",
    "CTX-07": "official_blog", "CTX-08": "official_docs", "CTX-09": "official_docs",
    "CTX-10": "official_blog", "CTX-11": "artificial_analysis", "CTX-12": "artificial_analysis",
    "CTX-13": "buildfastwithai", "CTX-14": "aireiter", "CTX-15": "vramcalculator",
    "CTX-16": "latent_space", "CTX-17": "official_docs",
    # REA
    "REA-01": "official_blog", "REA-02": "official_blog", "REA-03": "official_blog",
    "REA-04": "official_blog", "REA-05": "official_blog", "REA-06": "official_blog",
    "REA-07": "official_blog", "REA-08": "official_blog", "REA-09": "artificial_analysis",
    "REA-10": "benchlm", "REA-11": "lmarena", "REA-12": "livebench",
    "REA-13": "matharena", "REA-14": "datalearner", "REA-15": "netease_junwei",
    "REA-16": "official_blog",
    # IND
    "IND-01": "artificial_analysis", "IND-02": "portal_syndication", "IND-03": "artificial_analysis",
    "IND-04": "artificial_analysis", "IND-05": "artificial_analysis", "IND-06": "artificial_analysis",
    "IND-07": "rohitai", "IND-08": "vals_ai", "IND-09": "vals_ai",
    "IND-10": "lmarena", "IND-11": "lmarena", "IND-12": "benchlm",
    "IND-13": "benchlm", "IND-14": "llm_stats", "IND-15": "livebench",
    "IND-16": "artificial_analysis",
    # MED
    "MED-01": "nxcode", "MED-02": "huxiu", "MED-03": "simon_willison",
    "MED-04": "latent_space", "MED-05": "latent_space", "MED-06": "buildfastwithai",
    "MED-07": "ethan_mollick", "MED-08": "mydrivers", "MED-09": "venturebeat",
    "MED-10": "benchlm", "MED-11": "segmentfault", "MED-12": "netease_junwei",
    "MED-13": "geekpark", "MED-14": "cnblogs_htai", "MED-15": "modemguides",
    "MED-16": "felloai", "MED-17": "linkloot",
    # USR
    "USR-01": "simon_willison", "USR-02": "hacker_news", "USR-03": "hacker_news",
    "USR-04": "hacker_news", "USR-05": "hacker_news", "USR-06": "reddit_rkimi",
    "USR-07": "anon_social", "USR-08": "ethan_mollick", "USR-09": "v2ex",
    "USR-10": "v2ex", "USR-11": "official_docs", "USR-12": "jingji21",
    "USR-13": "vettedconsumer", "USR-14": "chuangyebang", "USR-15": "h89cn",
    "USR-16": "webreactiva", "USR-17": "hacker_news", "USR-18": "hacker_news",
    "USR-19": "terry_lurie", "USR-20": "anon_social",
}

# =============================================================================
# 2. is_reproduction（独立复现 / hands-on 实测）
# =============================================================================
# true = 有完整提示词/过程/可检查结果的独立复现或 hands-on 实测；
# false = 纯转述、只有结论截图、纯社媒感叹、榜单未收录核查、方法评论、推算。
REPRODUCTION_TRUE = {
    # AA / Vals 独立跑分（机构实跑模型、榜单公开）
    "VIS-08", "VIS-09", "AGT-19", "REA-09", "IND-01", "IND-03", "IND-04", "IND-05",
    "IND-06", "IND-16", "CODE-04", "CODE-11", "CTX-11", "CTX-12", "IND-08", "IND-09",
    # LMArena 众包盲投（公开榜单、可核查结果）
    "IND-10", "IND-11", "REA-11",
    # Simon Willison 实测（提示词公开、token 账单可核）
    "MED-03", "USR-01",
    # buildfastwithai 四任务 + 65 万 token 仓库实测（任务设定公开）
    "MED-06", "CTX-13",
    # Terry Lurie 3D 测试（起始提示词全文公开、结果在线可交互）
    "USR-19",
    # 虎嗅 ASCII《小蜜蜂》复现（任务可复现）
    "MED-02",
    # Ethan Mollick 固定 shader 探针（提示词固定、结果在线可查看）
    "MED-07",
    # AIReiter hands-on（过程记录公开）
    "OFF-19", "CODE-15", "AGT-18", "VIS-14", "CTX-14",
    # 腾讯云专栏深度研究一手实测（含 BrowseComp 真题对比）
    "RES-18",
    # AstrBot GitHub issue（完整日志与根因分析，可检查）
    "AGT-17",
}

# =============================================================================
# 3. 置信度评分（1–5 整数 + 加权综合，启发式，非真值）
# =============================================================================

OFFICIAL_QUOTE_THIRD_PARTY = {"RES-02", "RES-04"}  # 官方大表转引 AA 数据 → independence=2

SOCIAL_CLUSTERS = {"hacker_news", "v2ex", "reddit_rkimi", "anon_social", "latent_space"}

BENCH_ORG_CLUSTERS = {  # 独立评测机构/公开榜单（grade B 簇 + 研究员公开核查）
    "artificial_analysis", "vals_ai", "benchlm", "lmarena", "deepswe", "frontierswe",
    "swe_marathon", "programbench", "mathvision", "livebench", "matharena",
    "llm_stats", "opendatalab", "mcpmark", "github_platform",
}

# 内部 benchmark（reproducibility=1）：仅当条目主述对象本身就是官方内部评测
# （Knowledge Work Bench / Kimi Code Bench 2.0 / DECK-Bench / PerceptionBench）；
# 大表条目（OFF-02 等）只是"含"内部行，不适用本条。
INTERNAL_BENCH_EVIDENCE = {"CODE-09", "RES-12", "VIS-04"}

# transparency 条件披露关键词（命中 1 类=4 分，≥2 类=5 分）
TRANSPARENCY_FACETS = [
    re.compile(r"harness|KimiCode|Terminus|Codex|Claude Code|SWE-agent|沙箱|Stirrup", re.I),
    re.compile(r"思考|thinking|reasoning|max 档|effort|xhigh|温度|temperature|top-p|top_p", re.I),
    re.compile(r"上下文管理|压缩|300K|1M 窗口|缓存", re.I),
    re.compile(r"avg@|pass@|\d+ 次平均|\d+ 次运行|重复|样本|任务数|\d+ 题|\d+ 个任务|置信|CI|±", re.I),
    re.compile(r"程序化|盲评|裁判|评委|终态评分|人工设计|投票", re.I),          # 评分方法披露
    re.compile(r"提示词|prompt|one-shot|工作负载|录屏|完整日志", re.I),          # 提示词/过程披露
]

CONFLICT_RE = re.compile(r"冲突|矛盾|不一致|对不上|不符|双口径|两个口径|两口径|回填|漂移|未仲裁|口径差")

# relevance 覆写（默认规则之外的显式判定）
RELEVANCE_OVERRIDE = {
    "USR-09": 2,   # 营销讨论，无能力信息 → 间接行业评论
    "EVO-13": 4,   # 官方页面综合（含 K3 定位）
    "CODE-03": 3,  # DeepSWE 测量方法背景
    "VIS-11": 4,   # Kivine=K3 为社区推断，按 K3 相邻信息计
}

# reproducibility=5 的提示词/结果全公开实测
REPRO_PUBLIC5 = {"MED-03", "USR-01", "USR-19", "MED-07"}


def score_independence(e, cid):
    c = CLUSTERS[cid]
    if c["official"]:
        return 2 if e["id"] in OFFICIAL_QUOTE_THIRD_PARTY else 1
    if c.get("independent_override") is False:
        return 2  # 转述官方材料，无独立增量
    if cid in SOCIAL_CLUSTERS or e["grade"] == "D":
        return 2  # 社媒未验证
    if cid in BENCH_ORG_CLUSTERS:
        return 5  # 独立机构
    if e["grade"] == "C" and e["id"] in REPRODUCTION_TRUE:
        return 4  # 媒体/个人实测
    return 3      # 媒体/个人报道、分析、推算


def score_transparency(e):
    text = f"{e.get('conditions', '')}；{e.get('benchmark', '')}"
    hits = sum(1 for fx in TRANSPARENCY_FACETS if fx.search(text))
    if hits >= 2:
        return 5
    if hits == 1:
        return 4
    if re.search(r"未披露|无任何脚注|无方法", text):
        return 2 if e["grade"] != "D" else 1
    if e["grade"] == "D":
        return 1  # 无方法
    return 2      # 只报分数/结论


def score_reproducibility(e, cid):
    c = CLUSTERS[cid]
    if e["id"] in INTERNAL_BENCH_EVIDENCE:
        return 1  # 官方内部 benchmark（KCB 2.0 / DECK-Bench / PerceptionBench / Knowledge Work Bench）
    if cid in {"artificial_analysis", "vals_ai", "lmarena", "deepswe", "frontierswe",
               "swe_marathon", "programbench", "mathvision", "livebench", "matharena",
               "opendatalab", "mcpmark"}:
        return 5  # 公开榜单/机构实跑，可复核可重跑
    if e["id"] in REPRO_PUBLIC5:
        return 5  # 提示词全文公开 + 结果在线可检查
    if e["id"] in REPRODUCTION_TRUE:
        return 4  # 过程/任务设定公开的 hands-on
    if cid == "github_platform":
        return 4  # 公开页面状态，任何人可复核
    if c["official"]:
        if e["id"] in {"OFF-10", "RES-15"}:
            return 4  # 官方案例含公开产出物（asic42cn.ok.kimi.link）
        if e["id"] in {"OFF-06", "OFF-07", "OFF-08", "OFF-09", "OFF-11", "OFF-13",
                       "CODE-10", "AGT-12", "AGT-13", "VIS-02"}:
            return 2  # 官方单次演示/自述案例，无公开轨迹
        if cid in {"official_docs", "official_github", "official_paper", "official_x"}:
            return 4  # 公开文档/仓库/论文/原帖，可核
        return 3      # 官方博客公开 benchmark 自测：benchmark 公开可重跑，但条件为厂商设定
    if cid in {"benchlm", "llm_stats", "kingy_ai", "rohitai", "h89cn", "datalearner"}:
        return 3  # 转引/镜像，可回溯原始榜单
    if e["grade"] == "D":
        return 2  # 未验证信息：有链接但无法独立核实
    if e["grade"] == "C":
        return 3  # 媒体报道/分析，附来源但无开放过程
    return 2


def score_relevance(e):
    if e["id"] in RELEVANCE_OVERRIDE:
        return RELEVANCE_OVERRIDE[e["id"]]
    if e["dimension"] == "演进史":
        return 4 if "K3" in e.get("models", "") else 3  # K3 节点=相邻定位信息；前代=背景
    if e["dimension"] == "产品能力":
        return 4  # 价格/规格/产品形态等 K3 相邻信息
    return 5      # 直接测 K3 且对应当前维度


def compute_scores(e, cid):
    ind = score_independence(e, cid)
    tra = score_transparency(e)
    rep = score_reproducibility(e, cid)
    rel = score_relevance(e)
    comp = round(0.3 * ind + 0.25 * tra + 0.25 * rep + 0.2 * rel, 1)
    return {"independence": ind, "transparency": tra, "reproducibility": rep,
            "relevance": rel, "composite": comp}


# =============================================================================
# 4. matrix（6 维 × 6 列）
# =============================================================================

MATRIX_DIMS = [  # (dimension 字段值, 维度名)
    ("长程编程", "长程编程"),
    ("Agent工具调用", "Agent 工具调用"),
    ("视觉理解", "视觉理解"),
    ("深度研究与知识工作", "深度研究与知识工作"),
    ("长上下文", "长上下文"),
    ("推理与指令遵循", "推理与指令遵循"),
]
MATRIX_COLS = ["官方规格", "官方Benchmark", "独立评测", "独立复现", "用户案例", "失败反例"]

# 有 benchmark 结果的判定：benchmark 字段不是"不适用/无/未公布"类
NO_BENCH_RE = re.compile(r"^(不适用|无|未公布|未验证|不在|未在|未收录)")


def matrix_column(e):
    if e["stance"] == "counter":
        return "失败反例"
    if e["grade"] == "A":
        return "官方规格" if NO_BENCH_RE.match(e.get("benchmark", "").strip()) else "官方Benchmark"
    if e["grade"] == "B":
        return "独立评测"
    if e["grade"] == "C":
        return "独立复现" if e["id"] in REPRODUCTION_TRUE else "用户案例"
    return "用户案例"  # grade D：单元格内单独标"未验证"计数


def coverage_of(n_items, n_clusters):
    if n_items == 0:
        return 0
    if n_clusters >= 3 and n_items >= 3:
        return 3
    if n_clusters >= 2 or n_items >= 3:
        return 2
    return 1


def build_matrix(evidence):
    by_dim = {}
    for dim_key, _ in MATRIX_DIMS:
        by_dim[dim_key] = [e for e in evidence if e["dimension"] == dim_key]
    rows = []
    for dim_key, dim_name in MATRIX_DIMS:
        entries = by_dim[dim_key]
        counters = [e for e in entries if e["stance"] == "counter"]
        dim_top_counter = None
        if counters:
            dim_top_counter = max(counters, key=lambda x: (x["scores"]["composite"], x["id"]))["id"]
        cells = {}
        for col in MATRIX_COLS:
            cell_entries = [e for e in entries if matrix_column(e) == col]
            clusters = {e["source_cluster"] for e in cell_entries}
            unverified = sum(1 for e in cell_entries if e["grade"] == "D")
            has_conflict = any(
                CONFLICT_RE.search(f"{e.get('suspiciousDiff', '')} {e.get('limitations', '')} {e.get('doesNotProve', '')}")
                for e in cell_entries
            )
            supporters = sorted(
                [e for e in cell_entries if e["stance"] in ("support", "neutral")],
                key=lambda x: (-x["scores"]["composite"], x["id"]),
            )
            cell_counters = [e for e in cell_entries if e["stance"] == "counter"]
            if not cell_entries:
                cannot_prove = "本维度暂无此类证据"
            elif cell_counters:
                cannot_prove = cell_counters[0]["doesNotProve"].split("；")[0].split("。")[0]
            else:
                cannot_prove = supporters[0]["doesNotProve"].split("；")[0].split("。")[0] \
                    if supporters and supporters[0]["doesNotProve"] else "见各条目 doesNotProve 字段"
            cells[col] = {
                "itemCount": len(cell_entries),
                "clusterCount": len(clusters),
                "unverifiedCount": unverified,  # 用户案例列内的 D 级「未验证」计数
                "coverage": coverage_of(len(cell_entries), len(clusters)),
                "hasConflict": has_conflict,
                "hasCounter": len(counters) > 0,  # 行级：该维度是否存在反例证据
                "topSupport": [e["id"] for e in supporters[:2]],
                "topCounter": (max(cell_counters, key=lambda x: (x["scores"]["composite"], x["id"]))["id"]
                               if cell_counters else dim_top_counter),
                "cannotProve": cannot_prove,
            }
        rows.append({"dimension": dim_key, "dimensionName": dim_name, "cells": cells})
    return rows


# =============================================================================
# 5. 叙事数据集其余部分（数值均来自 evidence.json / research_notes 既有内容）
# =============================================================================

CAPABILITY_CHAIN = [
    {"layer": "长文本", "earliestModel": "早期 Kimi / K2",
     "note": "长文本处理是 Kimi 的立身之本：K2（2025-07）为 128K 上下文，K2-0905 起 256K，K3 才扩到 100 万 token。",
     "evidenceIds": ["EVO-01", "EVO-03", "EVO-13", "CTX-09"]},
    {"layer": "多模态", "earliestModel": "K2.5",
     "note": "K2.5（2026-01）是系列首个原生多模态模型（图像输入、视觉编程），多模态不是 K3 首创。",
     "evidenceIds": ["EVO-05", "VIS-05", "VIS-03"]},
    {"layer": "工具调用", "earliestModel": "K2（定位确立）/ K2.5–K2.6（Agent Swarm）",
     "note": "agentic/工具调用定位在 K2（2025-07）即确立；Agent Swarm 首发于 K2.5（100 子代理/1,500 次调用），K2.6 扩至约 300 子代理。",
     "evidenceIds": ["EVO-01", "EVO-13", "EVO-05", "AGT-15", "EVO-07"]},
    {"layer": "长程执行", "earliestModel": "K2.6（代码专项化=K2.7 Code）",
     "note": "K2.6（2026-04）已有 12–13 小时连续执行、4,000+ 工具调用与 5 天自主运维案例；K2.7 Code（2026-06）完成代码专项化。",
     "evidenceIds": ["EVO-07", "AGT-14", "EVO-09"]},
    {"layer": "视觉反馈闭环", "earliestModel": "K3",
     "note": "「代码↔截图迭代」的 vision in the loop 工作流到 K3 才完整成产品叙事；目前仅官方演示与个别 hands-on 提及，无第三方完整复现。",
     "evidenceIds": ["OFF-11", "VIS-02", "VIS-14"]},
    {"layer": "知识工作交付", "earliestModel": "K3",
     "note": "交互式行研网站、咨询级报告、科学可视化等知识工作交付物（Kimi Work Widgets/Dashboard）为 K3 代产品化；官方内部评测图无方法披露。",
     "evidenceIds": ["OFF-10", "RES-15", "RES-17", "RES-13"]},
]

EVOLUTION = [
    {"version": "K2", "date": "2025-07",
     "trulyNew": [{"text": "1T/32B MoE 开放权重（Modified MIT）", "evidenceIds": ["EVO-01"]},
                  {"text": "agentic/工具调用定位确立", "evidenceIds": ["EVO-01", "EVO-13"]},
                  {"text": "128K 上下文", "evidenceIds": ["EVO-01"]}],
     "inherited": [],
     "strengthened": [],
     "mistakenAsK3First": [{"text": "agentic/工具调用定位", "actualOrigin": "K2（2025-07）",
                            "evidenceIds": ["EVO-13"]}]},
    {"version": "K2.5", "date": "2026-01",
     "trulyNew": [{"text": "首个原生多模态（图像输入、视觉编程）", "evidenceIds": ["EVO-05", "VIS-05"]},
                  {"text": "Agent Swarm 首发（最多 100 子代理 / 1,500 次工具调用 / 提速 4.5×）", "evidenceIds": ["EVO-05", "AGT-15"]}],
     "inherited": [{"text": "agentic/工具调用定位（自 K2）", "evidenceIds": ["EVO-13"]},
                   {"text": "256K 上下文（自 K2-0905）", "evidenceIds": ["EVO-03"]}],
     "strengthened": [{"text": "长上下文官方评测惯例（LongBench v2 61.0、AA-LCR 70.0）", "evidenceIds": ["CTX-10"]}],
     "mistakenAsK3First": [{"text": "原生视觉/多模态输入", "actualOrigin": "K2.5（2026-01）",
                            "evidenceIds": ["EVO-05", "VIS-03"]},
                           {"text": "Agent Swarm", "actualOrigin": "K2.5（2026-01）",
                            "evidenceIds": ["EVO-05", "AGT-15"]}]},
    {"version": "K2.6", "date": "2026-04",
     "trulyNew": [{"text": "长程代码执行显著加强（12–13 小时连续任务、4,000+ 工具调用）", "evidenceIds": ["EVO-07"]},
                  {"text": "多天自主运维（5 天 RL infra agent 案例）", "evidenceIds": ["AGT-14"]}],
     "inherited": [{"text": "原生多模态（自 K2.5）", "evidenceIds": ["VIS-06"]},
                   {"text": "Agent Swarm（扩至约 300 子代理）", "evidenceIds": ["EVO-07", "AGT-15"]}],
     "strengthened": [{"text": "Agent Swarm 规模（100→约 300 子代理）", "evidenceIds": ["AGT-15"]},
                      {"text": "K2 系首次达到 HLE 带工具 54.0", "evidenceIds": ["EVO-07"]}],
     "mistakenAsK3First": [{"text": "长程编程/多小时连续执行", "actualOrigin": "K2.6（2026-04）",
                            "evidenceIds": ["EVO-07", "AGT-14"]}]},
    {"version": "K2.7 Code", "date": "2026-06",
     "trulyNew": [{"text": "K2 系首个代码专项模型", "evidenceIds": ["EVO-09"]},
                  {"text": "仅思考模式（thinking-only）", "evidenceIds": ["EVO-09"]},
                  {"text": "思考 token 消耗较 K2.6 平均减少约 30%", "evidenceIds": ["EVO-09"]},
                  {"text": "低价 coding SKU（$0.95/$4.00）", "evidenceIds": ["EVO-09"]}],
     "inherited": [{"text": "多模态输入（1T/32B + MoonViT 保留）", "evidenceIds": ["EVO-09"]}],
     "strengthened": [{"text": "Kimi Code Bench v2 62.0 vs K2.6 50.9（+21.8%）", "evidenceIds": ["EVO-09"]}],
     "mistakenAsK3First": [{"text": "代码专项化", "actualOrigin": "K2.7 Code（2026-06）",
                            "evidenceIds": ["EVO-09"]}]},
    {"version": "K3", "date": "2026-07",
     "trulyNew": [{"text": "2.8T 规模与 KDA + AttnRes + Stable LatentMoE 新架构（896 专家激活 16）", "evidenceIds": ["EVO-10", "OFF-12", "OFF-01"]},
                  {"text": "100 万 token 上下文（K2 系的 4 倍）", "evidenceIds": ["EVO-13", "OFF-14"]},
                  {"text": "默认且仅 max 思考档", "evidenceIds": ["EVO-10", "OFF-14"]},
                  {"text": "视觉闭环（vision in the loop）与知识工作产品化（Kimi Work）", "evidenceIds": ["OFF-11", "OFF-10"]},
                  {"text": "K3 Max / K3 Swarm Max 产品变体", "evidenceIds": ["OFF-19", "EVO-10"]},
                  {"text": "开放 3T 级权重承诺（2026-07-27 前）", "evidenceIds": ["OFF-16", "OFF-01"]}],
     "inherited": [{"text": "原生视觉（自 K2.5）", "evidenceIds": ["EVO-05", "VIS-03"]},
                   {"text": "Agent Swarm（自 K2.5/K2.6）", "evidenceIds": ["EVO-05", "EVO-07"]},
                   {"text": "长程编程执行（自 K2.6）", "evidenceIds": ["EVO-07", "AGT-14"]},
                   {"text": "代码专项化（自 K2.7 Code）", "evidenceIds": ["EVO-09"]}],
     "strengthened": [{"text": "官方编程分数绝对值大幅上移（DeepSWE 榜 K2.6=24%→K2.7 Code=31%→K3 自称 67.3；伴随整套 benchmark 换血，跨代幅度无法同榜验证）", "evidenceIds": ["CODE-13", "MED-01"]},
                      {"text": "BrowseComp 91.2（300K 压缩口径；K2.6 单 agent 83.2）", "evidenceIds": ["RES-11", "AGT-15"]}],
     "mistakenAsK3First": []},
]

BENCHMARKS6 = [
    {"id": "terminal-bench-2.1", "name": "Terminal-Bench 2.1（三口径）",
     "k3": 88.3, "k3Label": "官方自报（KimiCode）",
     "k3Alt": [{"label": "AA 独立（Terminus 2 + e2b，pass@1 avg@3）", "value": 85.0},
               {"label": "Vals 托管（Terminus 2 + daytona）", "value": 80.9}],
     "unit": "分",
     "k26": None, "k27code": None,
     "k26Note": "K2.6 仅有 Terminal-Bench 2.0=66.7（版本不同，不可比）；K2.7 Code 无该榜数据",
     "gpt56sol": 89.5, "gpt56solLabel": "AA 口径 Sol (xhigh)；官方表引用 88.8（Codex）；Vals 口径 85.77",
     "fable5": 84.6, "fable5Label": "官方表引 AA（Terminus 2）；Vals 口径 80.52",
     "source": "Kimi 官方博客大表；Artificial Analysis；Vals AI（后两者经 BenchLM 镜像转引）",
     "officialSelfTest": True, "harness": "KimiCode（官方）/ Terminus 2 + e2b（AA）/ Terminus 2 + daytona（Vals）",
     "thinking": "max",
     "comparable": False,
     "comparableReason": "三口径 harness 与沙箱不同（KimiCode vs Terminus 2 两种托管），官方自报与独立值差 3.3–7.4 分，三者不可混用",
     "k3Gap": {"value": 4.5, "direction": "落后", "close": False,
               "note": "AA 口径落后领先者 GPT-5.6 Sol (xhigh) 89.5 共 4.5 分"},
     "evidenceIds": ["OFF-02", "CODE-01", "CODE-04", "CODE-11", "IND-09", "MED-10"]},
    {"id": "automationbench", "name": "AutomationBench（官方 30.8 vs AA 52.7 双口径）",
     "k3": 30.8, "k3Label": "官方自建 Automation Bench（600 题公开子集）",
     "k3Alt": [{"label": "AutomationBench-AA（657 题，独立）", "value": 52.7}],
     "unit": "分",
     "k26": None, "k27code": None, "k26Note": "evidence.json / research_notes 无 K2.6/K2.7 Code 该榜数据",
     "gpt56sol": 29.7, "gpt56solLabel": "官方口径；AA 口径 Sol (max) 51.2",
     "fable5": 29.1, "fable5Label": "官方口径",
     "source": "Kimi 官方博客大表；Artificial Analysis（AA 页面原文）",
     "officialSelfTest": True, "harness": "官方 GitHub 设置（官方口径）/ AA 自有实现、程序化终态评分违规清零（AA 口径）",
     "thinking": "max",
     "comparable": False,
     "comparableReason": "任务集与指标口径不同（官方 600 题公开子集 vs AA 657 题），官方自述不可互换",
     "k3Gap": {"value": 1.3, "direction": "领先", "close": True,
               "note": "AA 口径 K3 列第 1，但领先第二名 Grok 4.5 仅 1.3 分（<2，标「接近」，单次运行噪声可改名次）"},
     "evidenceIds": ["OFF-03", "AGT-05", "IND-04"]},
    {"id": "browsecomp", "name": "BrowseComp（91.2 压缩 vs 90.4 无压缩）",
     "k3": 91.2, "k3Label": "300K 触发上下文压缩策略",
     "k3Alt": [{"label": "1M 窗口、不做任何上下文管理", "value": 90.4}],
     "unit": "分",
     "k26": 83.2, "k27code": None,
     "k26Note": "K2.6 官方博客：单 agent 83.2（agent swarm 86.3）；K2.7 Code 无该榜数据",
     "gpt56sol": 90.4, "gpt56solLabel": "官方引用口径；BenchLM 快照显示 Sol 92.2 更高",
     "fable5": 88.0, "fable5Label": "官方引用口径",
     "source": "Kimi 官方博客大表（footnote 13）及脚注；BenchLM 快照",
     "officialSelfTest": True, "harness": "单 agent + Claude 模型卡同款 300K 触发上下文压缩 / 1M 无上下文管理",
     "thinking": "max",
     "comparable": False,
     "comparableReason": "91.2 使用 300K 压缩策略而对手上下文管理策略未知（且 Quickstart 称「无压缩」，官方两页面口径冲突）；BenchLM 快照 Sol 92.2 与官方引用 90.4 不一致——「K3 第一」只在官方选用的快照下成立",
     "k3Gap": {"value": 0.0, "direction": "持平", "close": True,
               "note": "无压缩口径 90.4 与 Sol 官方引用值持平（<2，标「接近」）；压缩口径 91.2 也仅 +0.8"},
     "evidenceIds": ["OFF-03", "AGT-01", "RES-11", "CTX-08", "OFF-18"]},
    {"id": "gdpval-aa", "name": "GDPval-AA v2（Elo）",
     "k3": 1668, "k3Label": "AA 榜单（官方博客脚注 14 同值转引）",
     "k3Alt": [],
     "unit": "Elo",
     "k26": 1190, "k27code": None,
     "k26Note": "K2.6 = 1190 Elo（BenchLM 汇总 AA 数据）；K2.7 Code 无该榜数据",
     "gpt56sol": 1743, "gpt56solLabel": "Sol (max)；Sol (xhigh) 1702",
     "fable5": 1760, "fable5Label": "Fable 5 (max)；Elo 随模型池漂移（officechai 1750 / llm-stats 1815 另两口径）",
     "source": "Artificial Analysis（GDPval-AA v2 榜单；经 llm-stats 与官方脚注互证）",
     "officialSelfTest": False, "harness": "AA Stirrup agentic loop（shell+web，Gemini 3 Pro Preview 盲评，Bradley-Terry Elo）",
     "thinking": "max（K3 仅 max 档）",
     "comparable": True,
     "comparableReason": None,
     "comparableNote": "同一 AA 榜单同口径可比；但 Elo 随模型池漂移，K3 CI ±31，与 Sol (xhigh) 差距约 1σ 边缘；AA 私有实现不可逐题复核",
     "k3Gap": {"value": 92, "direction": "落后", "close": False,
               "note": "落后领先者 Fable 5 (max) 1760 共 92 Elo；与 Sol (xhigh) 1702 差 34，约 1σ 边缘"},
     "evidenceIds": ["RES-02", "RES-03", "IND-03", "AGT-07", "MED-10"]},
    {"id": "mmmu-pro", "name": "MMMU-Pro（官方 81.6 vs AA 80.5）",
     "k3": 81.6, "k3Label": "官方自测（官方协议、avg@3）",
     "k3Alt": [{"label": "AA 独立复测", "value": 80.5}],
     "unit": "分",
     "k26": 79.4, "k27code": None,
     "k26Note": "K2.6 官方模型卡 MMMU-Pro 79.4（w/ python 80.1）；K2.7 Code 无该榜数据",
     "gpt56sol": 83.0, "gpt56solLabel": "官方表与 AA 口径同为 83.0",
     "fable5": 81.2, "fable5Label": "官方表口径",
     "source": "Kimi 官方博客大表；Artificial Analysis（经 kingy.ai 与 BenchLM 两处独立转引互证）",
     "officialSelfTest": True, "harness": "官方协议（保持输入顺序、图前置），3 次平均（官方）/ AA 自有评测管线（独立）",
     "thinking": "max",
     "comparable": False,
     "comparableReason": "官方自测管线与 AA 自有管线不同，两口径差 1.1 分仅方向一致、幅度不可互换（同一 AA 口径内的排名可比）",
     "k3Gap": {"value": 1.4, "direction": "落后", "close": True,
               "note": "官方口径落后 Sol 83.0 共 1.4 分（<2，标「接近」）；AA 口径落后 2.5"},
     "evidenceIds": ["OFF-05", "VIS-01", "VIS-08", "IND-16", "VIS-06"]},
    {"id": "hle-full", "name": "HLE-Full（无工具 43.5 / 带工具 56.0）",
     "k3": 43.5, "k3Label": "官方自测（无工具）",
     "k3Alt": [{"label": "官方自测（带工具）", "value": 56.0}],
     "unit": "分",
     "k26": 54.0, "k27code": None,
     "k26Note": "K2.6 = 54.0（带工具口径，出自已被回填的 K2.6 博客页，EVO-08 提示口径存疑）；K2.7 Code 无该榜数据",
     "gpt56sol": 44.5, "gpt56solLabel": "无工具；带工具 58.0",
     "fable5": 53.3, "fable5Label": "无工具；带工具 63.0",
     "source": "Kimi 官方博客大表",
     "officialSelfTest": True, "harness": "未披露运行次数与方差；带工具版工具集、上下文管理、最大生成长度均未披露",
     "thinking": "max",
     "comparable": False,
     "comparableReason": "运行次数/方差/工具集均未披露；K2.6 页面回填表另载 K3 HLE=58.7，与发布表 43.5/56.0 两口径都对不上；历史教训：K2 官方 HLE 自报与独立复测曾差 21 分",
     "k3Gap": {"value": 9.8, "direction": "落后", "close": False,
               "note": "无工具口径落后 Fable 5 共 9.8 分（官方自认的最大短板）；带工具口径落后 7.0"},
     "evidenceIds": ["OFF-04", "REA-02", "RES-10", "EVO-08"]},
]

AUTONOMY_SPECTRUM = [
    {"scene": "搜集资料",
     "benefit": "BrowseComp 官方 91.2 列表内第一（300K 压缩口径），DeepSearchQA f1 95.0；第三方四负载实测中价格史研究 12 个数据点对 11 个。",
     "risk": "91.2 为压缩口径、与对手无压缩口径不可直接比；实测中出现 1 处把传闻当实锤；BenchLM 快照 Sol 92.2 与官方引用值冲突。",
     "promptAdvice": "要求附一手来源引用并对每条事实标注置信；关键数字要求双源核对。",
     "evidenceIds": ["RES-11", "CTX-08", "MED-06", "RES-08"]},
    {"scene": "修改代码",
     "benefit": "独立侧 AA Terminal-Bench 2.1 85.0 / Vals 80.90 支持第一梯队判断；异步竞态 bug 一次定位根因（K2.7 Code 需 3 次提示）。",
     "risk": "harness 敏感（thinking 历史未完整回传会退化）；SWE-Marathon 42.0 自报与官方榜冲突未仲裁；虎嗅真实任务翻车与偏好榜第一并存。",
     "promptAdvice": "使用官方已验证兼容的 harness（如 Kimi Code）；不要会话中途切换模型；多轮与工具调用完整回传 thinking 内容。",
     "evidenceIds": ["CODE-04", "OFF-17", "MED-02", "CODE-07", "MED-06"]},
    {"scene": "自动调用工具",
     "benefit": "AutomationBench-AA 52.7% 列 36 个模型第 1（AA 页面原文可核）；官方 Automation Bench 30.8 对比集第一（厂商自测口径）。",
     "risk": "前三名差距仅 1.3–1.5 分，噪声可改名次；Toolathlon-Verified、APEX-Agents 落后 Fable 5 甚至 Opus 4.8；MCPMark/Claw/OSWorld 三项 K3 全部缺席；第三方框架有 tool_calls 协议兼容前科（k2.5）。",
     "promptAdvice": "在系统提示中显式列出可用工具、调用预算与终止条件；接入第三方 agent 框架前先做协议兼容测试。",
     "evidenceIds": ["IND-04", "AGT-05", "AGT-03", "AGT-09", "AGT-17"]},
    {"scene": "多小时持续运行",
     "benefit": "K2.6 已有 12–13 小时连续执行、4,000+ 工具调用的官方记录；K3 官方演示 24h 内核优化、48h 芯片设计；第三方上手 4 小时重度使用约耗 15% 配额。",
     "risk": "24h/48h 官方案例均无公开轨迹可核；输出速度 62 tok/s（AA 实测）、每次主要交互 10–15 分钟（Terry Lurie 测试）；配额耐用说法样本量不足。",
     "promptAdvice": "为长任务设定检查点、时间与 token 预算上限；关键节点要求模型自报进度与剩余计划。",
     "evidenceIds": ["AGT-14", "OFF-06", "OFF-08", "AGT-18", "USR-19", "IND-06"]},
    {"scene": "自动改变方案",
     "benefit": "官方知识工作案例显示长时程自主推进能力（ASIC 行研网站 120+ 轮递归自我改进、2,800+ 次搜索抓取）。",
     "risk": "官方自认「过度主动」——偏重长时程困难任务的训练使其在小问题或意图模糊时可能替用户做意外决定；该案例为官方精选最佳。",
     "promptAdvice": "按官方建议在 system prompt 或 AGENTS.md 中显式约束决策边界：哪些改动可自主、哪些必须先问。",
     "evidenceIds": ["OFF-17", "AGT-16", "OFF-10", "USR-12"]},
    {"scene": "未经确认采取行动",
     "benefit": "减少人工干预是其名义收益，但证据库中没有支持「可放心不确认」的正面证据。",
     "risk": "官方自认过度主动与 UX 差距；幻觉率疑从 K2.6 的 39% 升至 51%（AA 转引口径待核）；简单提示也会消耗上万推理 token。",
     "promptAdvice": "对不可逆/对外可见动作（发消息、改生产配置、下单）设置人工确认门；低风险探索类动作可放权但留日志。",
     "evidenceIds": ["OFF-17", "REA-08", "USR-15", "USR-01", "IND-06"]},
]

CONCLUSION_BRANCHES = [
    {"branch": "daily", "label": "日常任务",
     "text": "K3 已经足够强，模型差距通常小于使用方式带来的差距。",
     "evidenceIds": ["IND-01", "IND-04", "MED-06", "IND-06", "USR-01"]},
    {"branch": "complex", "label": "复杂任务",
     "text": "K3 值得作为主力候选，但应检查稳定性、成本和工具兼容性。",
     "evidenceIds": ["CODE-04", "IND-09", "OFF-17", "IND-06", "AGT-17", "CTX-13"]},
    {"branch": "extreme", "label": "极限任务",
     "text": "最强闭源模型的最后一段优势依然重要，不能仅凭官方跑分替代。",
     "evidenceIds": ["REA-02", "OFF-04", "USR-15", "CODE-07", "RES-19"]},
]

BRANCH_FOOTER = {
    "fixedLine": "证据截至 2026-07-17（Kimi K3 发布第 1 天）；本页每一个数字都可以回到证据条目逐条复核。",
    "finePrint": "本页为结构化证据地图的叙事化呈现：来源聚类与置信度评分是机械启发规则（见 methodology.md），不是真值，也不构成购买建议；官方分数均为厂商自测，冲突口径全部保留、未做裁决。",
}

HERO_JUDGMENTS = [
    "K3 在开放权重口径下进入综合智能第一梯队（AA 智能指数第 4）；编程、Agent 自动化与知识工作任务有官方与独立来源双向证据支撑。",
    "视觉、深度研究、推理三个维度证据中等：MMMU-Pro 等个别指标官方与独立互证一致，但多数对比项落后 GPT-5.6 Sol 或 Claude Fable 5，HLE 是官方自认的最大短板。",
    "长上下文实际检索质量、幻觉率是否退化、低思考档表现等关键问题暂无足够证据；研究截止 2026-07-17（K3 发布第 1 天），多数分数为厂商自测。",
]


# =============================================================================
# main
# =============================================================================

def main():
    data = json.loads(EVIDENCE_JSON.read_text(encoding="utf-8"))
    evidence = data["evidence"]
    assert len(evidence) == 207, f"evidence 条数异常: {len(evidence)}"

    # ---- 1+2+3：聚类、独立性、复现性、评分，写回每条 evidence ----
    unassigned = [e["id"] for e in evidence if e["id"] not in ID_TO_CLUSTER]
    assert not unassigned, f"以下条目未分配簇: {unassigned}"
    unknown_clusters = {ID_TO_CLUSTER[e["id"]] for e in evidence} - set(CLUSTERS)
    assert not unknown_clusters, f"簇定义缺失: {unknown_clusters}"

    for e in evidence:
        cid = ID_TO_CLUSTER[e["id"]]
        c = CLUSTERS[cid]
        e["original_source_id"] = cid
        e["source_cluster"] = c["name"]
        if c["official"]:
            e["independent_from_official"] = False
        elif c.get("independent_override") is False:
            e["independent_from_official"] = False
        else:
            e["independent_from_official"] = True
        e["is_reproduction"] = e["id"] in REPRODUCTION_TRUE
        e["scores"] = compute_scores(e, cid)

    # ---- meta.clusterStats（meta.counts 不动）----
    used = {}
    for e in evidence:
        used.setdefault(e["original_source_id"], []).append(e)
    total_clusters = len(used)
    official_clusters = sum(1 for cid in used if CLUSTERS[cid]["official"])
    independent_clusters = sum(
        1 for cid, items in used.items()
        if all(e["independent_from_official"] for e in items)
    )
    conflict_ids = [
        e["id"] for e in evidence
        if CONFLICT_RE.search(f"{e.get('suspiciousDiff', '')} {e.get('limitations', '')}")
    ]
    data["meta"]["clusterStats"] = {
        "totalClusters": total_clusters,
        "officialClusters": official_clusters,
        "independentClusters": independent_clusters,
        "note": "独立簇 = 簇内全部条目 independent_from_official=true；规则见 methodology.md「来源聚类与置信度评分规则」",
    }

    # ---- 4：matrix ----
    matrix = build_matrix(evidence)

    # ---- 校验：matrix 引用的证据 ID 全部存在 ----
    ev_ids = {e["id"] for e in evidence}
    matrix_refs = []
    for row in matrix:
        for col, cell in row["cells"].items():
            matrix_refs += cell["topSupport"]
            if cell["topCounter"]:
                matrix_refs.append(cell["topCounter"])
    missing = [i for i in matrix_refs if i not in ev_ids]
    assert not missing, f"matrix 引用不存在的证据 ID: {missing}"

    # ---- story 其他部分引用的 ID 校验 ----
    story_id_refs = []
    for item in CAPABILITY_CHAIN:
        story_id_refs += item["evidenceIds"]
    for gen in EVOLUTION:
        for k in ("trulyNew", "inherited", "strengthened", "mistakenAsK3First"):
            for it in gen[k]:
                story_id_refs += it["evidenceIds"]
    for b in BENCHMARKS6:
        story_id_refs += b["evidenceIds"]
    for s in AUTONOMY_SPECTRUM:
        story_id_refs += s["evidenceIds"]
    for br in CONCLUSION_BRANCHES:
        story_id_refs += br["evidenceIds"]
    missing_story = sorted({i for i in story_id_refs if i not in ev_ids})
    assert not missing_story, f"story 数据集引用不存在的证据 ID: {missing_story}"

    # ---- 5：story_data.js ----
    story = {
        "generatedAt": datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%d %H:%M:%S UTC+8"),
        "source": "evidence.json（207 条）+ conclusions_final.md；规则见 methodology.md",
        "capabilityChain": CAPABILITY_CHAIN,
        "evolution": EVOLUTION,
        "matrix": {"columns": MATRIX_COLS, "rows": matrix},
        "benchmarks6": BENCHMARKS6,
        "autonomySpectrum": AUTONOMY_SPECTRUM,
        "conclusionBranches": {"branches": CONCLUSION_BRANCHES, "footer": BRANCH_FOOTER},
        "stats": {
            "totalClusters": total_clusters,
            "officialClusters": official_clusters,
            "independentClusters": independent_clusters,
            "conflictPoints": len(conflict_ids),
        },
        "heroJudgments": HERO_JUDGMENTS,
    }
    js = (
        "// story_data.js — 由 build_story.py 自动生成，请勿手工编辑。\n"
        "// 数据源: evidence.json ｜ 规则: methodology.md「来源聚类与置信度评分规则」\n"
        "window.STORY_DATA = "
        + json.dumps(story, ensure_ascii=False, indent=1)
        + ";\n"
    )
    OUT_JS.write_text(js, encoding="utf-8")

    # ---- 写回 evidence.json ----
    EVIDENCE_JSON.write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # ---- 汇总输出 ----
    print(f"OK  evidence.json 已写回（207 条，每条 +5 个新字段）")
    print(f"OK  story_data.js 已生成（{OUT_JS.stat().st_size/1024:.0f} KB）")
    print(f"簇统计: 总簇数={total_clusters} 官方簇={official_clusters} 独立簇={independent_clusters}")
    print(f"冲突口径条目数: {len(conflict_ids)}")
    print("matrix hasConflict=true 单元格:")
    for row in matrix:
        for col, cell in row["cells"].items():
            if cell["hasConflict"]:
                print(f"  - {row['dimension']} × {col}（{cell['itemCount']} 条）")
    comp = [b["comparable"] for b in BENCHMARKS6]
    print(f"benchmarks6 comparable: true={comp.count(True)} false={comp.count(False)}")


if __name__ == "__main__":
    main()
