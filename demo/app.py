from pathlib import Path

import pandas as pd
import streamlit as st

try:
    import plotly.graph_objects as go
except ImportError:
    go = None


REQUIRED_COLUMNS = ["metric", "2024", "2025", "yoy_change", "status", "risk_msg"]

FALLBACK_DATA = [
    {
        "metric": "net_revenue",
        "2024": 10588.1,
        "2025": 11102.6,
        "yoy_change": 0.0486,
        "status": "正常",
        "risk_msg": "全球化仍在推进，中国大陆及海外增长强劲。",
    },
    {
        "metric": "gross_profit",
        "2024": 6270.8,
        "2025": 6284.1,
        "yoy_change": 0.0021,
        "status": "黄灯",
        "risk_msg": "毛利率从59.2%降至56.6%，折扣与关税承压。",
    },
    {
        "metric": "net_income",
        "2024": 1814.6,
        "2025": 1579.2,
        "yoy_change": -0.1297,
        "status": "红灯",
        "risk_msg": "增收不增利现象明显，净利润同比下降13%。",
    },
    {
        "metric": "operating_cash_flow",
        "2024": 2273.0,
        "2025": 1602.5,
        "yoy_change": -0.2949,
        "status": "黄灯",
        "risk_msg": "现金创造能力从高位回落，降幅达29.5%。",
    },
    {
        "metric": "inventories",
        "2024": 1442.1,
        "2025": 1700.8,
        "yoy_change": 0.1794,
        "status": "红灯",
        "risk_msg": "存货暴涨18%，增速远超收入，面临滞销与折扣风险。",
    },
]

METRIC_LABELS = {
    "net_revenue": "总营收",
    "gross_profit": "毛利额",
    "net_income": "净利润",
    "operating_cash_flow": "经营现金流",
    "inventories": "存货",
}

STATUS_STYLE = {
    "正常": {"badge": "正常", "color": "#12805c", "bg": "#e8f5ee", "score": 25},
    "黄灯": {"badge": "黄灯", "color": "#9a6700", "bg": "#fff5d6", "score": 65},
    "红灯": {"badge": "红灯", "color": "#b42318", "bg": "#fde8e7", "score": 90},
}


def load_financial_data() -> pd.DataFrame:
    candidates = [
        Path("financial_data.csv"),
        Path(__file__).resolve().parent / "financial_data.csv",
        Path(__file__).resolve().parent / "outputs" / "financial_data.csv",
    ]

    last_error = None
    for path in candidates:
        try:
            if path.exists():
                df = pd.read_csv(path, encoding="utf-8-sig")
                missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
                if missing:
                    raise ValueError(f"CSV缺少必要字段: {', '.join(missing)}")

                df = df[REQUIRED_COLUMNS].copy()
                df["yoy_change"] = pd.to_numeric(df["yoy_change"], errors="coerce").fillna(0)
                df["2024"] = pd.to_numeric(df["2024"], errors="coerce")
                df["2025"] = pd.to_numeric(df["2025"], errors="coerce")
                df["status"] = df["status"].astype(str).str.strip()
                df["risk_msg"] = df["risk_msg"].astype(str).fillna("")
                return enrich_data(df)
        except Exception as exc:
            last_error = exc

    if last_error:
        st.sidebar.warning(f"本地CSV读取异常，已启用内置兜底数据：{last_error}")
    else:
        st.sidebar.warning("未找到 financial_data.csv，已启用内置兜底数据。")
    return enrich_data(pd.DataFrame(FALLBACK_DATA, columns=REQUIRED_COLUMNS))


def enrich_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["metric_cn"] = df["metric"].map(METRIC_LABELS).fillna(df["metric"])
    df["yoy_pct"] = df["yoy_change"] * 100
    df["risk_score"] = df["status"].map(lambda x: STATUS_STYLE.get(x, {}).get("score", 45))
    df["status_rank"] = df["status"].map({"红灯": 0, "黄灯": 1, "正常": 2}).fillna(3)
    return df.sort_values(["status_rank", "risk_score"], ascending=[True, False])


def render_blockquote(text: str) -> None:
    if hasattr(st, "blockquote"):
        st.blockquote(text)
    else:
        st.markdown(f"> {text}")


def status_badge(status: str) -> str:
    style = STATUS_STYLE.get(status, {"color": "#344054", "bg": "#f2f4f7", "badge": status})
    return (
        f"<span class='risk-badge' style='background:{style['bg']};"
        f"color:{style['color']};border-color:{style['color']}33'>{style['badge']}</span>"
    )


def render_css() -> None:
    st.markdown(
        """
        <style>
        .main .block-container {
            padding-top: 1.5rem;
            padding-bottom: 2rem;
            max-width: 1180px;
        }
        .hero {
            border: 1px solid #d8dee9;
            background: linear-gradient(135deg, #f8fafc 0%, #eef6ff 52%, #f7f8fb 100%);
            border-radius: 10px;
            padding: 22px 24px;
            margin-bottom: 18px;
        }
        .hero h1 {
            margin: 0 0 8px 0;
            color: #0b2545;
            font-size: 30px;
            line-height: 1.25;
        }
        .hero p {
            margin: 0;
            color: #475467;
            font-size: 15px;
            line-height: 1.6;
        }
        .section-card {
            border: 1px solid #e4e7ec;
            border-radius: 8px;
            padding: 16px 18px;
            background: #ffffff;
            margin: 10px 0 18px 0;
        }
        .mini-title {
            color: #0b2545;
            font-weight: 700;
            font-size: 16px;
            margin-bottom: 4px;
        }
        .muted {
            color: #667085;
            font-size: 13px;
        }
        .risk-badge {
            display: inline-block;
            border: 1px solid;
            border-radius: 999px;
            padding: 2px 9px;
            font-size: 12px;
            font-weight: 700;
            margin-right: 8px;
        }
        div[data-testid="stMetric"] {
            background: #ffffff;
            border: 1px solid #e4e7ec;
            border-radius: 8px;
            padding: 15px 16px;
            box-shadow: 0 1px 2px rgba(16, 24, 40, 0.04);
        }
        div[data-testid="stMetricLabel"] {
            color: #475467;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


st.set_page_config(
    page_title="AI-Native 商业洞察与智能风控 Dashboard",
    page_icon="📊",
    layout="wide",
)
render_css()

st.sidebar.title("🛡️ 智能风控底层逻辑")
st.sidebar.info(
    "金融科技大数据风控，是用数据和模型充当传统金融机构的风险雷达："
    "把客户经营、财务、交易、库存、现金流等信号转化为风险识别、预警和决策辅助。"
)
st.sidebar.markdown("### 核心评价指标")
st.sidebar.write(
    "模型层面重点看 **KS / AUC / 召回率**；业务层面最终要落脚到"
    "**控制坏账率、减少误杀、提升审批效率**。"
)
st.sidebar.markdown("### 本页读法")
st.sidebar.caption("先看顶部三张卡片，再看异动柱状图，最后进入动态排雷清单。")

df = load_financial_data()
red_count = int((df["status"] == "红灯").sum())
yellow_count = int((df["status"] == "黄灯").sum())
avg_risk_score = int(round(df["risk_score"].mean()))

st.markdown(
    """
    <div class="hero">
      <h1>📊 AI-Native 商业洞察与智能风控 Dashboard</h1>
      <p>把 lululemon 2025 财年核心财务异动翻译成可行动的对公商机和风险信号。重点不在“好看数字”，而在识别哪些业务可以切入、哪些风险必须提前排雷。</p>
    </div>
    """,
    unsafe_allow_html=True,
)

col1, col2, col3 = st.columns(3)
col1.metric("2025 财年总营收", "$11,102.6M", "+4.86%")
col2.metric("净利润", "$1,579.2M", "-12.97%", delta_color="inverse")
col3.metric("毛利率", "56.6%", "-2.60%", delta_color="inverse")

st.markdown("### 风控状态总览")
status_col1, status_col2, status_col3 = st.columns(3)
status_col1.metric("红灯风险", f"{red_count}项")
status_col2.metric("黄灯关注", f"{yellow_count}项")
status_col3.metric("综合风险分", f"{avg_risk_score}/100")

left, right = st.columns([1.35, 1])

with left:
    st.markdown("### 核心异动对比")
    bar_labels = ["总营收增速", "净利润增速", "存货增速"]
    bar_values = [4.86, -12.97, 17.94]
    bar_colors = ["#12805c", "#d0a000", "#b42318"]

    if go is not None:
        fig = go.Figure(
            data=[
                go.Bar(
                    x=bar_labels,
                    y=bar_values,
                    marker_color=bar_colors,
                    text=[f"{value:.2f}%" for value in bar_values],
                    textposition="outside",
                    hovertemplate="%{x}<br>同比增速：%{y:.2f}%<extra></extra>",
                )
            ]
        )
        fig.update_layout(
            height=390,
            margin=dict(l=20, r=20, t=30, b=20),
            yaxis_title="同比增速（%）",
            xaxis_title="关键指标",
            template="plotly_white",
            showlegend=False,
            font=dict(family="Microsoft YaHei, Arial"),
        )
        fig.add_hline(y=0, line_width=1, line_dash="dash", line_color="#667085")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.error("Plotly 未安装，无法绘制交互式 go.Bar 图表。请运行：pip install plotly")
        st.bar_chart(pd.DataFrame({"同比增速（%）": bar_values}, index=bar_labels))

with right:
    st.markdown("### 商机切入口")
    st.markdown(
        """
        <div class="section-card">
          <div class="mini-title">优先级 1：外汇与现金管理</div>
          <div class="muted">全球业务仍在推进，账上现金充足，适合从资金归集、汇率套保和流动性管理切入。</div>
        </div>
        <div class="section-card">
          <div class="mini-title">优先级 2：供应链金融</div>
          <div class="muted">存货高增和亚洲供应链集中，适合做供应商付款、信用证、保函和库存周转监控。</div>
        </div>
        <div class="section-card">
          <div class="mini-title">优先级 3：支付收单</div>
          <div class="muted">电商和会员体系仍是重要阵地，可关注收单费率、对账自动化和跨境支付。</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("### 动态排雷")
risk_rows = df[df["status"].isin(["红灯", "黄灯"])].copy()
if risk_rows.empty:
    st.success("当前数据集中未识别到红灯或黄灯风险。")
else:
    for _, row in risk_rows.iterrows():
        yoy_pct = row["yoy_change"] * 100
        readable_name = row["metric_cn"]
        message = f"{readable_name}（{row['metric']}）｜同比增速 {yoy_pct:.2f}%｜{row['risk_msg']}"
        if row["status"] == "红灯":
            st.error(f"严重风险警报：{message}")
        elif row["status"] == "黄灯":
            st.warning(f"关注风险提示：{message}")

st.markdown("### 数据明细")
display_df = df[["metric_cn", "metric", "2024", "2025", "yoy_pct", "status", "risk_msg"]].rename(
    columns={
        "metric_cn": "指标名称",
        "metric": "字段名",
        "yoy_pct": "同比增速（%）",
        "status": "状态",
        "risk_msg": "诊断意见",
    }
)
st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True,
    column_config={
        "2024": st.column_config.NumberColumn("2024", format="%.1f"),
        "2025": st.column_config.NumberColumn("2025", format="%.1f"),
        "同比增速（%）": st.column_config.NumberColumn("同比增速（%）", format="%.2f"),
    },
)

render_blockquote(
    "lululemon 是优质客户，但不是‘无风险客户’。它的商机不在传统贷款，"
    "而在外汇、现金管理、供应链金融、支付收单；它的风险重点是北美增长放缓、"
    "毛利率下滑和存货偏高。"
)
