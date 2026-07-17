// story_data.js — 由 build_story.py 自动生成，请勿手工编辑。
// 数据源: evidence.json ｜ 规则: methodology.md「来源聚类与置信度评分规则」
window.STORY_DATA = {
 "generatedAt": "2026-07-17 19:12:20 UTC+8",
 "source": "evidence.json（207 条）+ conclusions_final.md；规则见 methodology.md",
 "capabilityChain": [
  {
   "layer": "长文本",
   "earliestModel": "早期 Kimi / K2",
   "note": "长文本处理是 Kimi 的立身之本：K2（2025-07）为 128K 上下文，K2-0905 起 256K，K3 才扩到 100 万 token。",
   "evidenceIds": [
    "EVO-01",
    "EVO-03",
    "EVO-13",
    "CTX-09"
   ]
  },
  {
   "layer": "多模态",
   "earliestModel": "K2.5",
   "note": "K2.5（2026-01）是系列首个原生多模态模型（图像输入、视觉编程），多模态不是 K3 首创。",
   "evidenceIds": [
    "EVO-05",
    "VIS-05",
    "VIS-03"
   ]
  },
  {
   "layer": "工具调用",
   "earliestModel": "K2（定位确立）/ K2.5–K2.6（Agent Swarm）",
   "note": "agentic/工具调用定位在 K2（2025-07）即确立；Agent Swarm 首发于 K2.5（100 子代理/1,500 次调用），K2.6 扩至约 300 子代理。",
   "evidenceIds": [
    "EVO-01",
    "EVO-13",
    "EVO-05",
    "AGT-15",
    "EVO-07"
   ]
  },
  {
   "layer": "长程执行",
   "earliestModel": "K2.6（代码专项化=K2.7 Code）",
   "note": "K2.6（2026-04）已有 12–13 小时连续执行、4,000+ 工具调用与 5 天自主运维案例；K2.7 Code（2026-06）完成代码专项化。",
   "evidenceIds": [
    "EVO-07",
    "AGT-14",
    "EVO-09"
   ]
  },
  {
   "layer": "视觉反馈闭环",
   "earliestModel": "K3",
   "note": "「代码↔截图迭代」的 vision in the loop 工作流到 K3 才完整成产品叙事；目前仅官方演示与个别 hands-on 提及，无第三方完整复现。",
   "evidenceIds": [
    "OFF-11",
    "VIS-02",
    "VIS-14"
   ]
  },
  {
   "layer": "知识工作交付",
   "earliestModel": "K3",
   "note": "交互式行研网站、咨询级报告、科学可视化等知识工作交付物（Kimi Work Widgets/Dashboard）为 K3 代产品化；官方内部评测图无方法披露。",
   "evidenceIds": [
    "OFF-10",
    "RES-15",
    "RES-17",
    "RES-13"
   ]
  }
 ],
 "evolution": [
  {
   "version": "K2",
   "date": "2025-07",
   "trulyNew": [
    {
     "text": "1T/32B MoE 开放权重（Modified MIT）",
     "evidenceIds": [
      "EVO-01"
     ]
    },
    {
     "text": "agentic/工具调用定位确立",
     "evidenceIds": [
      "EVO-01",
      "EVO-13"
     ]
    },
    {
     "text": "128K 上下文",
     "evidenceIds": [
      "EVO-01"
     ]
    }
   ],
   "inherited": [],
   "strengthened": [],
   "mistakenAsK3First": [
    {
     "text": "agentic/工具调用定位",
     "actualOrigin": "K2（2025-07）",
     "evidenceIds": [
      "EVO-13"
     ]
    }
   ]
  },
  {
   "version": "K2.5",
   "date": "2026-01",
   "trulyNew": [
    {
     "text": "首个原生多模态（图像输入、视觉编程）",
     "evidenceIds": [
      "EVO-05",
      "VIS-05"
     ]
    },
    {
     "text": "Agent Swarm 首发（最多 100 子代理 / 1,500 次工具调用 / 提速 4.5×）",
     "evidenceIds": [
      "EVO-05",
      "AGT-15"
     ]
    }
   ],
   "inherited": [
    {
     "text": "agentic/工具调用定位（自 K2）",
     "evidenceIds": [
      "EVO-13"
     ]
    },
    {
     "text": "256K 上下文（自 K2-0905）",
     "evidenceIds": [
      "EVO-03"
     ]
    }
   ],
   "strengthened": [
    {
     "text": "长上下文官方评测惯例（LongBench v2 61.0、AA-LCR 70.0）",
     "evidenceIds": [
      "CTX-10"
     ]
    }
   ],
   "mistakenAsK3First": [
    {
     "text": "原生视觉/多模态输入",
     "actualOrigin": "K2.5（2026-01）",
     "evidenceIds": [
      "EVO-05",
      "VIS-03"
     ]
    },
    {
     "text": "Agent Swarm",
     "actualOrigin": "K2.5（2026-01）",
     "evidenceIds": [
      "EVO-05",
      "AGT-15"
     ]
    }
   ]
  },
  {
   "version": "K2.6",
   "date": "2026-04",
   "trulyNew": [
    {
     "text": "长程代码执行显著加强（12–13 小时连续任务、4,000+ 工具调用）",
     "evidenceIds": [
      "EVO-07"
     ]
    },
    {
     "text": "多天自主运维（5 天 RL infra agent 案例）",
     "evidenceIds": [
      "AGT-14"
     ]
    }
   ],
   "inherited": [
    {
     "text": "原生多模态（自 K2.5）",
     "evidenceIds": [
      "VIS-06"
     ]
    },
    {
     "text": "Agent Swarm（扩至约 300 子代理）",
     "evidenceIds": [
      "EVO-07",
      "AGT-15"
     ]
    }
   ],
   "strengthened": [
    {
     "text": "Agent Swarm 规模（100→约 300 子代理）",
     "evidenceIds": [
      "AGT-15"
     ]
    },
    {
     "text": "K2 系首次达到 HLE 带工具 54.0",
     "evidenceIds": [
      "EVO-07"
     ]
    }
   ],
   "mistakenAsK3First": [
    {
     "text": "长程编程/多小时连续执行",
     "actualOrigin": "K2.6（2026-04）",
     "evidenceIds": [
      "EVO-07",
      "AGT-14"
     ]
    }
   ]
  },
  {
   "version": "K2.7 Code",
   "date": "2026-06",
   "trulyNew": [
    {
     "text": "K2 系首个代码专项模型",
     "evidenceIds": [
      "EVO-09"
     ]
    },
    {
     "text": "仅思考模式（thinking-only）",
     "evidenceIds": [
      "EVO-09"
     ]
    },
    {
     "text": "思考 token 消耗较 K2.6 平均减少约 30%",
     "evidenceIds": [
      "EVO-09"
     ]
    },
    {
     "text": "低价 coding SKU（$0.95/$4.00）",
     "evidenceIds": [
      "EVO-09"
     ]
    }
   ],
   "inherited": [
    {
     "text": "多模态输入（1T/32B + MoonViT 保留）",
     "evidenceIds": [
      "EVO-09"
     ]
    }
   ],
   "strengthened": [
    {
     "text": "Kimi Code Bench v2 62.0 vs K2.6 50.9（+21.8%）",
     "evidenceIds": [
      "EVO-09"
     ]
    }
   ],
   "mistakenAsK3First": [
    {
     "text": "代码专项化",
     "actualOrigin": "K2.7 Code（2026-06）",
     "evidenceIds": [
      "EVO-09"
     ]
    }
   ]
  },
  {
   "version": "K3",
   "date": "2026-07",
   "trulyNew": [
    {
     "text": "2.8T 规模与 KDA + AttnRes + Stable LatentMoE 新架构（896 专家激活 16）",
     "evidenceIds": [
      "EVO-10",
      "OFF-12",
      "OFF-01"
     ]
    },
    {
     "text": "100 万 token 上下文（K2 系的 4 倍）",
     "evidenceIds": [
      "EVO-13",
      "OFF-14"
     ]
    },
    {
     "text": "默认且仅 max 思考档",
     "evidenceIds": [
      "EVO-10",
      "OFF-14"
     ]
    },
    {
     "text": "视觉闭环（vision in the loop）与知识工作产品化（Kimi Work）",
     "evidenceIds": [
      "OFF-11",
      "OFF-10"
     ]
    },
    {
     "text": "K3 Max / K3 Swarm Max 产品变体",
     "evidenceIds": [
      "OFF-19",
      "EVO-10"
     ]
    },
    {
     "text": "开放 3T 级权重承诺（2026-07-27 前）",
     "evidenceIds": [
      "OFF-16",
      "OFF-01"
     ]
    }
   ],
   "inherited": [
    {
     "text": "原生视觉（自 K2.5）",
     "evidenceIds": [
      "EVO-05",
      "VIS-03"
     ]
    },
    {
     "text": "Agent Swarm（自 K2.5/K2.6）",
     "evidenceIds": [
      "EVO-05",
      "EVO-07"
     ]
    },
    {
     "text": "长程编程执行（自 K2.6）",
     "evidenceIds": [
      "EVO-07",
      "AGT-14"
     ]
    },
    {
     "text": "代码专项化（自 K2.7 Code）",
     "evidenceIds": [
      "EVO-09"
     ]
    }
   ],
   "strengthened": [
    {
     "text": "官方编程分数绝对值大幅上移（DeepSWE 榜 K2.6=24%→K2.7 Code=31%→K3 自称 67.3；伴随整套 benchmark 换血，跨代幅度无法同榜验证）",
     "evidenceIds": [
      "CODE-13",
      "MED-01"
     ]
    },
    {
     "text": "BrowseComp 91.2（300K 压缩口径；K2.6 单 agent 83.2）",
     "evidenceIds": [
      "RES-11",
      "AGT-15"
     ]
    }
   ],
   "mistakenAsK3First": []
  }
 ],
 "matrix": {
  "columns": [
   "官方规格",
   "官方Benchmark",
   "独立评测",
   "独立复现",
   "用户案例",
   "失败反例"
  ],
  "rows": [
   {
    "dimension": "长程编程",
    "dimensionName": "长程编程",
    "cells": {
     "官方规格": {
      "itemCount": 0,
      "clusterCount": 0,
      "unverifiedCount": 0,
      "coverage": 0,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [],
      "topCounter": "IND-09",
      "cannotProve": "本维度暂无此类证据"
     },
     "官方Benchmark": {
      "itemCount": 6,
      "clusterCount": 1,
      "unverifiedCount": 0,
      "coverage": 2,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [
       "CODE-01",
       "OFF-02"
      ],
      "topCounter": "IND-09",
      "cannotProve": "不能证明 K3 在统一 harness 下领先"
     },
     "独立评测": {
      "itemCount": 4,
      "clusterCount": 4,
      "unverifiedCount": 0,
      "coverage": 3,
      "hasConflict": true,
      "hasCounter": true,
      "topSupport": [
       "CODE-11",
       "IND-10"
      ],
      "topCounter": "IND-09",
      "cannotProve": "AA 各分项的具体测试轨迹本次未能直接读取（页面 JS 渲染），85.0 等值来自镜像转引"
     },
     "独立复现": {
      "itemCount": 1,
      "clusterCount": 1,
      "unverifiedCount": 0,
      "coverage": 1,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [
       "USR-19"
      ],
      "topCounter": "IND-09",
      "cannotProve": "不能据此断言 K3 优于或劣于 Fable（条件不对等）"
     },
     "用户案例": {
      "itemCount": 0,
      "clusterCount": 0,
      "unverifiedCount": 0,
      "coverage": 0,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [],
      "topCounter": "IND-09",
      "cannotProve": "本维度暂无此类证据"
     },
     "失败反例": {
      "itemCount": 10,
      "clusterCount": 9,
      "unverifiedCount": 0,
      "coverage": 3,
      "hasConflict": true,
      "hasCounter": true,
      "topSupport": [],
      "topCounter": "IND-09",
      "cannotProve": "不能证明 K3 真实 DeepSWE 水平"
     }
    }
   },
   {
    "dimension": "Agent工具调用",
    "dimensionName": "Agent 工具调用",
    "cells": {
     "官方规格": {
      "itemCount": 0,
      "clusterCount": 0,
      "unverifiedCount": 0,
      "coverage": 0,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [],
      "topCounter": "AGT-09",
      "cannotProve": "本维度暂无此类证据"
     },
     "官方Benchmark": {
      "itemCount": 8,
      "clusterCount": 1,
      "unverifiedCount": 0,
      "coverage": 2,
      "hasConflict": true,
      "hasCounter": true,
      "topSupport": [
       "OFF-03",
       "AGT-01"
      ],
      "topCounter": "AGT-09",
      "cannotProve": "不能证明真实生产环境中的 Agent 成功率"
     },
     "独立评测": {
      "itemCount": 5,
      "clusterCount": 2,
      "unverifiedCount": 0,
      "coverage": 2,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [
       "AGT-19",
       "IND-04"
      ],
      "topCounter": "AGT-09",
      "cannotProve": "AA 页面动态图表中的逐 benchmark 分数（如 tau3-banking 33.4）未能从正文直接核到，相关数字见 AGT-08 转引"
     },
     "独立复现": {
      "itemCount": 1,
      "clusterCount": 1,
      "unverifiedCount": 0,
      "coverage": 1,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [
       "AGT-18"
      ],
      "topCounter": "AGT-09",
      "cannotProve": "不能证明稳定性/失败率的统计结论"
     },
     "用户案例": {
      "itemCount": 0,
      "clusterCount": 0,
      "unverifiedCount": 0,
      "coverage": 0,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [],
      "topCounter": "AGT-09",
      "cannotProve": "本维度暂无此类证据"
     },
     "失败反例": {
      "itemCount": 7,
      "clusterCount": 4,
      "unverifiedCount": 0,
      "coverage": 3,
      "hasConflict": true,
      "hasCounter": true,
      "topSupport": [],
      "topCounter": "AGT-09",
      "cannotProve": "不能证明 BenchLM 的 92.2 与官方 90.4 哪个条件更严格"
     }
    }
   },
   {
    "dimension": "视觉理解",
    "dimensionName": "视觉理解",
    "cells": {
     "官方规格": {
      "itemCount": 0,
      "clusterCount": 0,
      "unverifiedCount": 0,
      "coverage": 0,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [],
      "topCounter": "VIS-07",
      "cannotProve": "本维度暂无此类证据"
     },
     "官方Benchmark": {
      "itemCount": 3,
      "clusterCount": 1,
      "unverifiedCount": 0,
      "coverage": 2,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [
       "VIS-01",
       "OFF-05"
      ],
      "topCounter": "VIS-07",
      "cannotProve": "不能证明「K3 视觉全面领先」——12 个视觉指标中 K3 只在 OmniDocBench 明确第一（ZeroBench_main 为并列）"
     },
     "独立评测": {
      "itemCount": 1,
      "clusterCount": 1,
      "unverifiedCount": 0,
      "coverage": 1,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [
       "VIS-08"
      ],
      "topCounter": "VIS-07",
      "cannotProve": "不能解决 1.1 分差异的确切成因"
     },
     "独立复现": {
      "itemCount": 1,
      "clusterCount": 1,
      "unverifiedCount": 0,
      "coverage": 1,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [
       "MED-07"
      ],
      "topCounter": "VIS-07",
      "cannotProve": "单探针成功不能外推整体前端/图形能力排序"
     },
     "用户案例": {
      "itemCount": 2,
      "clusterCount": 2,
      "unverifiedCount": 1,
      "coverage": 2,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [
       "VIS-12",
       "VIS-11"
      ],
      "topCounter": "VIS-07",
      "cannotProve": "不构成独立复现"
     },
     "失败反例": {
      "itemCount": 5,
      "clusterCount": 5,
      "unverifiedCount": 1,
      "coverage": 3,
      "hasConflict": true,
      "hasCounter": true,
      "topSupport": [],
      "topCounter": "VIS-07",
      "cannotProve": "不能作为跨厂商公平对比依据（基准未开源验证、无第三方复现）"
     }
    }
   },
   {
    "dimension": "深度研究与知识工作",
    "dimensionName": "深度研究与知识工作",
    "cells": {
     "官方规格": {
      "itemCount": 0,
      "clusterCount": 0,
      "unverifiedCount": 0,
      "coverage": 0,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [],
      "topCounter": "RES-07",
      "cannotProve": "本维度暂无此类证据"
     },
     "官方Benchmark": {
      "itemCount": 8,
      "clusterCount": 1,
      "unverifiedCount": 0,
      "coverage": 2,
      "hasConflict": true,
      "hasCounter": true,
      "topSupport": [
       "RES-02",
       "RES-04"
      ],
      "topCounter": "RES-07",
      "cannotProve": "不能证明 K3 优于 Fable 5 / GPT 5.6 Sol"
     },
     "独立评测": {
      "itemCount": 3,
      "clusterCount": 3,
      "unverifiedCount": 0,
      "coverage": 3,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [
       "IND-03",
       "IND-08"
      ],
      "topCounter": "RES-07",
      "cannotProve": "K3 超过 Sol 最高档位"
     },
     "独立复现": {
      "itemCount": 2,
      "clusterCount": 2,
      "unverifiedCount": 0,
      "coverage": 2,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [
       "MED-06",
       "RES-18"
      ],
      "topCounter": "RES-07",
      "cannotProve": "四任务不能代表统计显著的能力排序"
     },
     "用户案例": {
      "itemCount": 1,
      "clusterCount": 1,
      "unverifiedCount": 0,
      "coverage": 1,
      "hasConflict": true,
      "hasCounter": true,
      "topSupport": [
       "RES-05"
      ],
      "topCounter": "RES-07",
      "cannotProve": "第 3 与第 4 的口径分歧无法在当前快照下仲裁"
     },
     "失败反例": {
      "itemCount": 5,
      "clusterCount": 3,
      "unverifiedCount": 0,
      "coverage": 3,
      "hasConflict": true,
      "hasCounter": true,
      "topSupport": [],
      "topCounter": "RES-07",
      "cannotProve": "第三方未独立验证该分数"
     }
    }
   },
   {
    "dimension": "长上下文",
    "dimensionName": "长上下文",
    "cells": {
     "官方规格": {
      "itemCount": 3,
      "clusterCount": 3,
      "unverifiedCount": 0,
      "coverage": 3,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [
       "CTX-02",
       "CTX-04"
      ],
      "topCounter": "CTX-08",
      "cannotProve": "不能证明任何第三方渠道（如 OpenRouter 标注 1.05M）与此一致"
     },
     "官方Benchmark": {
      "itemCount": 3,
      "clusterCount": 2,
      "unverifiedCount": 0,
      "coverage": 2,
      "hasConflict": true,
      "hasCounter": true,
      "topSupport": [
       "CTX-05",
       "CTX-06"
      ],
      "topCounter": "CTX-08",
      "cannotProve": "不能证明 2.8T 的 K3 在 1M 下获得相同倍数"
     },
     "独立评测": {
      "itemCount": 2,
      "clusterCount": 1,
      "unverifiedCount": 0,
      "coverage": 1,
      "hasConflict": true,
      "hasCounter": true,
      "topSupport": [
       "CTX-11",
       "CTX-12"
      ],
      "topCounter": "CTX-08",
      "cannotProve": "不能证明 K3 在 >100K–1M 区间的表现"
     },
     "独立复现": {
      "itemCount": 1,
      "clusterCount": 1,
      "unverifiedCount": 0,
      "coverage": 1,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [
       "CTX-13"
      ],
      "topCounter": "CTX-08",
      "cannotProve": "不能证明 650K–1M 区间表现"
     },
     "用户案例": {
      "itemCount": 1,
      "clusterCount": 1,
      "unverifiedCount": 1,
      "coverage": 1,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [
       "CTX-16"
      ],
      "topCounter": "CTX-08",
      "cannotProve": "不能证明任何关于 1M 质量、成本优势的结论"
     },
     "失败反例": {
      "itemCount": 2,
      "clusterCount": 2,
      "unverifiedCount": 0,
      "coverage": 2,
      "hasConflict": true,
      "hasCounter": true,
      "topSupport": [],
      "topCounter": "CTX-08",
      "cannotProve": "不能证明 K3 长上下文能力差"
     }
    }
   },
   {
    "dimension": "推理与指令遵循",
    "dimensionName": "推理与指令遵循",
    "cells": {
     "官方规格": {
      "itemCount": 0,
      "clusterCount": 0,
      "unverifiedCount": 0,
      "coverage": 0,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [],
      "topCounter": "IND-11",
      "cannotProve": "本维度暂无此类证据"
     },
     "官方Benchmark": {
      "itemCount": 3,
      "clusterCount": 1,
      "unverifiedCount": 0,
      "coverage": 2,
      "hasConflict": true,
      "hasCounter": true,
      "topSupport": [
       "REA-01",
       "REA-04"
      ],
      "topCounter": "IND-11",
      "cannotProve": "不能证明独立复现下仍为此值"
     },
     "独立评测": {
      "itemCount": 3,
      "clusterCount": 2,
      "unverifiedCount": 0,
      "coverage": 2,
      "hasConflict": true,
      "hasCounter": true,
      "topSupport": [
       "IND-01",
       "REA-09"
      ],
      "topCounter": "IND-11",
      "cannotProve": "「K3 全球第三」"
     },
     "独立复现": {
      "itemCount": 0,
      "clusterCount": 0,
      "unverifiedCount": 0,
      "coverage": 0,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [],
      "topCounter": "IND-11",
      "cannotProve": "本维度暂无此类证据"
     },
     "用户案例": {
      "itemCount": 3,
      "clusterCount": 3,
      "unverifiedCount": 1,
      "coverage": 3,
      "hasConflict": false,
      "hasCounter": true,
      "topSupport": [
       "REA-10",
       "REA-14"
      ],
      "topCounter": "IND-11",
      "cannotProve": "BenchLM 为二手转述，精确到小数点的数字以 AA 原页为准"
     },
     "失败反例": {
      "itemCount": 13,
      "clusterCount": 8,
      "unverifiedCount": 2,
      "coverage": 3,
      "hasConflict": true,
      "hasCounter": true,
      "topSupport": [],
      "topCounter": "IND-11",
      "cannotProve": "不能证明非官方条件下的推理排名"
     }
    }
   }
  ]
 },
 "benchmarks6": [
  {
   "id": "terminal-bench-2.1",
   "name": "Terminal-Bench 2.1（三口径）",
   "k3": 88.3,
   "k3Label": "官方自报（KimiCode）",
   "k3Alt": [
    {
     "label": "AA 独立（Terminus 2 + e2b，pass@1 avg@3）",
     "value": 85.0
    },
    {
     "label": "Vals 托管（Terminus 2 + daytona）",
     "value": 80.9
    }
   ],
   "unit": "分",
   "k26": null,
   "k27code": null,
   "k26Note": "K2.6 仅有 Terminal-Bench 2.0=66.7（版本不同，不可比）；K2.7 Code 无该榜数据",
   "gpt56sol": 89.5,
   "gpt56solLabel": "AA 口径 Sol (xhigh)；官方表引用 88.8（Codex）；Vals 口径 85.77",
   "fable5": 84.6,
   "fable5Label": "官方表引 AA（Terminus 2）；Vals 口径 80.52",
   "source": "Kimi 官方博客大表；Artificial Analysis；Vals AI（后两者经 BenchLM 镜像转引）",
   "officialSelfTest": true,
   "harness": "KimiCode（官方）/ Terminus 2 + e2b（AA）/ Terminus 2 + daytona（Vals）",
   "thinking": "max",
   "comparable": false,
   "comparableReason": "三口径 harness 与沙箱不同（KimiCode vs Terminus 2 两种托管），官方自报与独立值差 3.3–7.4 分，三者不可混用",
   "k3Gap": {
    "value": 4.5,
    "direction": "落后",
    "close": false,
    "note": "AA 口径落后领先者 GPT-5.6 Sol (xhigh) 89.5 共 4.5 分"
   },
   "evidenceIds": [
    "OFF-02",
    "CODE-01",
    "CODE-04",
    "CODE-11",
    "IND-09",
    "MED-10"
   ]
  },
  {
   "id": "automationbench",
   "name": "AutomationBench（官方 30.8 vs AA 52.7 双口径）",
   "k3": 30.8,
   "k3Label": "官方自建 Automation Bench（600 题公开子集）",
   "k3Alt": [
    {
     "label": "AutomationBench-AA（657 题，独立）",
     "value": 52.7
    }
   ],
   "unit": "分",
   "k26": null,
   "k27code": null,
   "k26Note": "evidence.json / research_notes 无 K2.6/K2.7 Code 该榜数据",
   "gpt56sol": 29.7,
   "gpt56solLabel": "官方口径；AA 口径 Sol (max) 51.2",
   "fable5": 29.1,
   "fable5Label": "官方口径",
   "source": "Kimi 官方博客大表；Artificial Analysis（AA 页面原文）",
   "officialSelfTest": true,
   "harness": "官方 GitHub 设置（官方口径）/ AA 自有实现、程序化终态评分违规清零（AA 口径）",
   "thinking": "max",
   "comparable": false,
   "comparableReason": "任务集与指标口径不同（官方 600 题公开子集 vs AA 657 题），官方自述不可互换",
   "k3Gap": {
    "value": 1.3,
    "direction": "领先",
    "close": true,
    "note": "AA 口径 K3 列第 1，但领先第二名 Grok 4.5 仅 1.3 分（<2，标「接近」，单次运行噪声可改名次）"
   },
   "evidenceIds": [
    "OFF-03",
    "AGT-05",
    "IND-04"
   ]
  },
  {
   "id": "browsecomp",
   "name": "BrowseComp（91.2 压缩 vs 90.4 无压缩）",
   "k3": 91.2,
   "k3Label": "300K 触发上下文压缩策略",
   "k3Alt": [
    {
     "label": "1M 窗口、不做任何上下文管理",
     "value": 90.4
    }
   ],
   "unit": "分",
   "k26": 83.2,
   "k27code": null,
   "k26Note": "K2.6 官方博客：单 agent 83.2（agent swarm 86.3）；K2.7 Code 无该榜数据",
   "gpt56sol": 90.4,
   "gpt56solLabel": "官方引用口径；BenchLM 快照显示 Sol 92.2 更高",
   "fable5": 88.0,
   "fable5Label": "官方引用口径",
   "source": "Kimi 官方博客大表（footnote 13）及脚注；BenchLM 快照",
   "officialSelfTest": true,
   "harness": "单 agent + Claude 模型卡同款 300K 触发上下文压缩 / 1M 无上下文管理",
   "thinking": "max",
   "comparable": false,
   "comparableReason": "91.2 使用 300K 压缩策略而对手上下文管理策略未知（且 Quickstart 称「无压缩」，官方两页面口径冲突）；BenchLM 快照 Sol 92.2 与官方引用 90.4 不一致——「K3 第一」只在官方选用的快照下成立",
   "k3Gap": {
    "value": 0.0,
    "direction": "持平",
    "close": true,
    "note": "无压缩口径 90.4 与 Sol 官方引用值持平（<2，标「接近」）；压缩口径 91.2 也仅 +0.8"
   },
   "evidenceIds": [
    "OFF-03",
    "AGT-01",
    "RES-11",
    "CTX-08",
    "OFF-18"
   ]
  },
  {
   "id": "gdpval-aa",
   "name": "GDPval-AA v2（Elo）",
   "k3": 1668,
   "k3Label": "AA 榜单（官方博客脚注 14 同值转引）",
   "k3Alt": [],
   "unit": "Elo",
   "k26": 1190,
   "k27code": null,
   "k26Note": "K2.6 = 1190 Elo（BenchLM 汇总 AA 数据）；K2.7 Code 无该榜数据",
   "gpt56sol": 1743,
   "gpt56solLabel": "Sol (max)；Sol (xhigh) 1702",
   "fable5": 1760,
   "fable5Label": "Fable 5 (max)；Elo 随模型池漂移（officechai 1750 / llm-stats 1815 另两口径）",
   "source": "Artificial Analysis（GDPval-AA v2 榜单；经 llm-stats 与官方脚注互证）",
   "officialSelfTest": false,
   "harness": "AA Stirrup agentic loop（shell+web，Gemini 3 Pro Preview 盲评，Bradley-Terry Elo）",
   "thinking": "max（K3 仅 max 档）",
   "comparable": true,
   "comparableReason": null,
   "comparableNote": "同一 AA 榜单同口径可比；但 Elo 随模型池漂移，K3 CI ±31，与 Sol (xhigh) 差距约 1σ 边缘；AA 私有实现不可逐题复核",
   "k3Gap": {
    "value": 92,
    "direction": "落后",
    "close": false,
    "note": "落后领先者 Fable 5 (max) 1760 共 92 Elo；与 Sol (xhigh) 1702 差 34，约 1σ 边缘"
   },
   "evidenceIds": [
    "RES-02",
    "RES-03",
    "IND-03",
    "AGT-07",
    "MED-10"
   ]
  },
  {
   "id": "mmmu-pro",
   "name": "MMMU-Pro（官方 81.6 vs AA 80.5）",
   "k3": 81.6,
   "k3Label": "官方自测（官方协议、avg@3）",
   "k3Alt": [
    {
     "label": "AA 独立复测",
     "value": 80.5
    }
   ],
   "unit": "分",
   "k26": 79.4,
   "k27code": null,
   "k26Note": "K2.6 官方模型卡 MMMU-Pro 79.4（w/ python 80.1）；K2.7 Code 无该榜数据",
   "gpt56sol": 83.0,
   "gpt56solLabel": "官方表与 AA 口径同为 83.0",
   "fable5": 81.2,
   "fable5Label": "官方表口径",
   "source": "Kimi 官方博客大表；Artificial Analysis（经 kingy.ai 与 BenchLM 两处独立转引互证）",
   "officialSelfTest": true,
   "harness": "官方协议（保持输入顺序、图前置），3 次平均（官方）/ AA 自有评测管线（独立）",
   "thinking": "max",
   "comparable": false,
   "comparableReason": "官方自测管线与 AA 自有管线不同，两口径差 1.1 分仅方向一致、幅度不可互换（同一 AA 口径内的排名可比）",
   "k3Gap": {
    "value": 1.4,
    "direction": "落后",
    "close": true,
    "note": "官方口径落后 Sol 83.0 共 1.4 分（<2，标「接近」）；AA 口径落后 2.5"
   },
   "evidenceIds": [
    "OFF-05",
    "VIS-01",
    "VIS-08",
    "IND-16",
    "VIS-06"
   ]
  },
  {
   "id": "hle-full",
   "name": "HLE-Full（无工具 43.5 / 带工具 56.0）",
   "k3": 43.5,
   "k3Label": "官方自测（无工具）",
   "k3Alt": [
    {
     "label": "官方自测（带工具）",
     "value": 56.0
    }
   ],
   "unit": "分",
   "k26": 54.0,
   "k27code": null,
   "k26Note": "K2.6 = 54.0（带工具口径，出自已被回填的 K2.6 博客页，EVO-08 提示口径存疑）；K2.7 Code 无该榜数据",
   "gpt56sol": 44.5,
   "gpt56solLabel": "无工具；带工具 58.0",
   "fable5": 53.3,
   "fable5Label": "无工具；带工具 63.0",
   "source": "Kimi 官方博客大表",
   "officialSelfTest": true,
   "harness": "未披露运行次数与方差；带工具版工具集、上下文管理、最大生成长度均未披露",
   "thinking": "max",
   "comparable": false,
   "comparableReason": "运行次数/方差/工具集均未披露；K2.6 页面回填表另载 K3 HLE=58.7，与发布表 43.5/56.0 两口径都对不上；历史教训：K2 官方 HLE 自报与独立复测曾差 21 分",
   "k3Gap": {
    "value": 9.8,
    "direction": "落后",
    "close": false,
    "note": "无工具口径落后 Fable 5 共 9.8 分（官方自认的最大短板）；带工具口径落后 7.0"
   },
   "evidenceIds": [
    "OFF-04",
    "REA-02",
    "RES-10",
    "EVO-08"
   ]
  }
 ],
 "autonomySpectrum": [
  {
   "scene": "搜集资料",
   "benefit": "BrowseComp 官方 91.2 列表内第一（300K 压缩口径），DeepSearchQA f1 95.0；第三方四负载实测中价格史研究 12 个数据点对 11 个。",
   "risk": "91.2 为压缩口径、与对手无压缩口径不可直接比；实测中出现 1 处把传闻当实锤；BenchLM 快照 Sol 92.2 与官方引用值冲突。",
   "promptAdvice": "要求附一手来源引用并对每条事实标注置信；关键数字要求双源核对。",
   "evidenceIds": [
    "RES-11",
    "CTX-08",
    "MED-06",
    "RES-08"
   ]
  },
  {
   "scene": "修改代码",
   "benefit": "独立侧 AA Terminal-Bench 2.1 85.0 / Vals 80.90 支持第一梯队判断；异步竞态 bug 一次定位根因（K2.7 Code 需 3 次提示）。",
   "risk": "harness 敏感（thinking 历史未完整回传会退化）；SWE-Marathon 42.0 自报与官方榜冲突未仲裁；虎嗅真实任务翻车与偏好榜第一并存。",
   "promptAdvice": "使用官方已验证兼容的 harness（如 Kimi Code）；不要会话中途切换模型；多轮与工具调用完整回传 thinking 内容。",
   "evidenceIds": [
    "CODE-04",
    "OFF-17",
    "MED-02",
    "CODE-07",
    "MED-06"
   ]
  },
  {
   "scene": "自动调用工具",
   "benefit": "AutomationBench-AA 52.7% 列 36 个模型第 1（AA 页面原文可核）；官方 Automation Bench 30.8 对比集第一（厂商自测口径）。",
   "risk": "前三名差距仅 1.3–1.5 分，噪声可改名次；Toolathlon-Verified、APEX-Agents 落后 Fable 5 甚至 Opus 4.8；MCPMark/Claw/OSWorld 三项 K3 全部缺席；第三方框架有 tool_calls 协议兼容前科（k2.5）。",
   "promptAdvice": "在系统提示中显式列出可用工具、调用预算与终止条件；接入第三方 agent 框架前先做协议兼容测试。",
   "evidenceIds": [
    "IND-04",
    "AGT-05",
    "AGT-03",
    "AGT-09",
    "AGT-17"
   ]
  },
  {
   "scene": "多小时持续运行",
   "benefit": "K2.6 已有 12–13 小时连续执行、4,000+ 工具调用的官方记录；K3 官方演示 24h 内核优化、48h 芯片设计；第三方上手 4 小时重度使用约耗 15% 配额。",
   "risk": "24h/48h 官方案例均无公开轨迹可核；输出速度 62 tok/s（AA 实测）、每次主要交互 10–15 分钟（Terry Lurie 测试）；配额耐用说法样本量不足。",
   "promptAdvice": "为长任务设定检查点、时间与 token 预算上限；关键节点要求模型自报进度与剩余计划。",
   "evidenceIds": [
    "AGT-14",
    "OFF-06",
    "OFF-08",
    "AGT-18",
    "USR-19",
    "IND-06"
   ]
  },
  {
   "scene": "自动改变方案",
   "benefit": "官方知识工作案例显示长时程自主推进能力（ASIC 行研网站 120+ 轮递归自我改进、2,800+ 次搜索抓取）。",
   "risk": "官方自认「过度主动」——偏重长时程困难任务的训练使其在小问题或意图模糊时可能替用户做意外决定；该案例为官方精选最佳。",
   "promptAdvice": "按官方建议在 system prompt 或 AGENTS.md 中显式约束决策边界：哪些改动可自主、哪些必须先问。",
   "evidenceIds": [
    "OFF-17",
    "AGT-16",
    "OFF-10",
    "USR-12"
   ]
  },
  {
   "scene": "未经确认采取行动",
   "benefit": "减少人工干预是其名义收益，但证据库中没有支持「可放心不确认」的正面证据。",
   "risk": "官方自认过度主动与 UX 差距；幻觉率疑从 K2.6 的 39% 升至 51%（AA 转引口径待核）；简单提示也会消耗上万推理 token。",
   "promptAdvice": "对不可逆/对外可见动作（发消息、改生产配置、下单）设置人工确认门；低风险探索类动作可放权但留日志。",
   "evidenceIds": [
    "OFF-17",
    "REA-08",
    "USR-15",
    "USR-01",
    "IND-06"
   ]
  }
 ],
 "conclusionBranches": {
  "branches": [
   {
    "branch": "daily",
    "label": "日常任务",
    "text": "K3 已经足够强，模型差距通常小于使用方式带来的差距。",
    "evidenceIds": [
     "IND-01",
     "IND-04",
     "MED-06",
     "IND-06",
     "USR-01"
    ]
   },
   {
    "branch": "complex",
    "label": "复杂任务",
    "text": "K3 值得作为主力候选，但应检查稳定性、成本和工具兼容性。",
    "evidenceIds": [
     "CODE-04",
     "IND-09",
     "OFF-17",
     "IND-06",
     "AGT-17",
     "CTX-13"
    ]
   },
   {
    "branch": "extreme",
    "label": "极限任务",
    "text": "最强闭源模型的最后一段优势依然重要，不能仅凭官方跑分替代。",
    "evidenceIds": [
     "REA-02",
     "OFF-04",
     "USR-15",
     "CODE-07",
     "RES-19"
    ]
   }
  ],
  "footer": {
   "fixedLine": "证据截至 2026-07-17（Kimi K3 发布第 1 天）；本页每一个数字都可以回到证据条目逐条复核。",
   "finePrint": "本页为结构化证据地图的叙事化呈现：来源聚类与置信度评分是机械启发规则（见 methodology.md），不是真值，也不构成购买建议；官方分数均为厂商自测，冲突口径全部保留、未做裁决。"
  }
 },
 "stats": {
  "totalClusters": 63,
  "officialClusters": 5,
  "independentClusters": 56,
  "conflictPoints": 36
 },
 "heroJudgments": [
  "K3 在开放权重口径下进入综合智能第一梯队（AA 智能指数第 4）；编程、Agent 自动化与知识工作任务有官方与独立来源双向证据支撑。",
  "视觉、深度研究、推理三个维度证据中等：MMMU-Pro 等个别指标官方与独立互证一致，但多数对比项落后 GPT-5.6 Sol 或 Claude Fable 5，HLE 是官方自认的最大短板。",
  "长上下文实际检索质量、幻觉率是否退化、低思考档表现等关键问题暂无足够证据；研究截止 2026-07-17（K3 发布第 1 天），多数分数为厂商自测。"
 ]
};
