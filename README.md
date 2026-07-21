# AI Financial Risk Analysis Skill

一个面向“行业速研 + 财报风险识别 + 对公商机挖掘”的 AI Skill / Prompt Workflow 项目。

这个项目把公开行业资料、上市公司年报和财务报表数据，整理成可复用的分析流程，并提供一个 Streamlit + Plotly 的智能风控看板 Demo。项目案例使用 lululemon 2025 财年 10-K 年报的核心异动，输出脱敏财务风险数据集和可视化看板。

## 项目亮点

- 将行业研究报告拆解为“基本逻辑、评价指标、技术趋势、市场空间、政策监管、产业分布”等可复用结构
- 将财报分析落到银行/对公业务视角：潜在商机与风险预警
- 将财务异动转为标准化 CSV，方便 Pandas 读取和建模
- 使用 Streamlit + Plotly 构建单页智能风控 Dashboard
- 提供可复用的 Codex Skill，便于后续迁移到其他行业或公司

## 目录结构

```text
ai-financial-risk-analysis-skill/
├── skill/
│   └── SKILL.md
├── demo/
│   ├── app.py
│   └── financial_data.csv
├── data/
│   └── financial_data.csv
├── scripts/
│   ├── build_fintech_risk_doc.py
│   ├── build_lulu_report.py
│   └── build_lulu_workbook.mjs
├── examples/
│   ├── industry_analysis_prompt.md
│   └── financial_analysis_prompt.md
├── docs/
│   ├── resume_bullets.md
│   └── github_upload_guide.md
├── requirements.txt
├── .gitignore
└── README.md
```

## 快速运行 Demo

进入项目目录：

```bash
cd ai-financial-risk-analysis-skill
```

安装依赖：

```bash
pip install -r requirements.txt
```

运行看板：

```bash
streamlit run demo/app.py
```

如果 `streamlit` 没有加入 PATH，可使用：

```bash
python -m streamlit run demo/app.py
```

## Demo 功能

看板包含：

- 智能风控底层逻辑说明
- 2025 财年总营收、净利润、毛利率三张核心指标卡
- 总营收增速、净利润增速、存货增速 Plotly 柱状图
- 红灯/黄灯风险动态排雷
- 数据明细表
- 对公业务决策结论

## 数据样例

`data/financial_data.csv` 是一个可被 Pandas 直接读取的脱敏财务风险数据集：

```csv
metric,2024,2025,yoy_change,status,risk_msg
net_revenue,10588.1,11102.6,0.0486,正常,全球化仍在推进，中国大陆及海外增长强劲。
```

## 适合写进简历的关键词

- AI Agent Workflow
- Financial Statement Analysis
- Credit Risk Analytics
- Streamlit Dashboard
- Plotly Visualization
- Pandas Data Pipeline
- Public Filing Analysis
- Business Opportunity Mining

## 免责声明

本项目用于展示 AI 辅助行业研究、财报分析和风控看板构建能力，不构成投资建议、授信建议或审计意见。
