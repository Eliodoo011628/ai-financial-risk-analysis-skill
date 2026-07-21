from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUT = r"C:\Users\33813\Documents\Codex\2026-07-18\xxxx\outputs\lululemon_财报分析_商机与风险.docx"


def set_run_font(run, east_asia="Microsoft YaHei", latin="Calibri", size=None, bold=None, color=None):
    run.font.name = latin
    run._element.rPr.rFonts.set(qn("w:eastAsia"), east_asia)
    if size:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if color:
        run.font.color.rgb = RGBColor.from_string(color)


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=90, start=130, bottom=90, end=130):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for name, val in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{name}"))
        if node is None:
            node = OxmlElement(f"w:{name}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")


def set_table_geometry(table, widths_dxa):
    tbl = table._tbl
    tbl_pr = tbl.tblPr
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), str(sum(widths_dxa)))
    tbl_w.set(qn("w:type"), "dxa")
    tbl_ind = tbl_pr.find(qn("w:tblInd"))
    if tbl_ind is None:
        tbl_ind = OxmlElement("w:tblInd")
        tbl_pr.append(tbl_ind)
    tbl_ind.set(qn("w:w"), "120")
    tbl_ind.set(qn("w:type"), "dxa")
    layout = tbl_pr.find(qn("w:tblLayout"))
    if layout is None:
        layout = OxmlElement("w:tblLayout")
        tbl_pr.append(layout)
    layout.set(qn("w:type"), "fixed")
    grid = tbl.tblGrid
    for child in list(grid):
        grid.remove(child)
    for width in widths_dxa:
        col = OxmlElement("w:gridCol")
        col.set(qn("w:w"), str(width))
        grid.append(col)
    for row in table.rows:
        for idx, cell in enumerate(row.cells):
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_w = tc_pr.find(qn("w:tcW"))
            if tc_w is None:
                tc_w = OxmlElement("w:tcW")
                tc_pr.append(tc_w)
            tc_w.set(qn("w:w"), str(widths_dxa[idx]))
            tc_w.set(qn("w:type"), "dxa")
            set_cell_margins(cell)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def add_p(doc, text, style=None, color=None, bold=False):
    p = doc.add_paragraph(style=style)
    r = p.add_run(text)
    set_run_font(r, color=color, bold=bold)
    return p


def add_table(doc, headers, rows, widths):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.style = "Table Grid"
    for i, header in enumerate(headers):
        cell = table.rows[0].cells[i]
        set_cell_shading(cell, "F2F4F7")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(header)
        set_run_font(r, bold=True, color="0B2545")
    for row_data in rows:
        row = table.add_row()
        for i, value in enumerate(row_data):
            p = row.cells[i].paragraphs[0]
            r = p.add_run(value)
            set_run_font(r)
    set_table_geometry(table, widths)
    return table


doc = Document()
section = doc.sections[0]
section.page_width = Inches(8.5)
section.page_height = Inches(11)
section.top_margin = Inches(0.85)
section.bottom_margin = Inches(0.85)
section.left_margin = Inches(0.85)
section.right_margin = Inches(0.85)

styles = doc.styles
normal = styles["Normal"]
normal.font.name = "Calibri"
normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
normal.font.size = Pt(10.5)
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.12
for name, size, color, before, after in [
    ("Heading 1", 15, "2E74B5", 14, 7),
    ("Heading 2", 12.5, "2E74B5", 10, 5),
]:
    st = styles[name]
    st.font.name = "Calibri"
    st._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    st.font.size = Pt(size)
    st.font.color.rgb = RGBColor.from_string(color)
    st.font.bold = True
    st.paragraph_format.space_before = Pt(before)
    st.paragraph_format.space_after = Pt(after)

title = doc.add_paragraph()
title.paragraph_format.space_after = Pt(3)
r = title.add_run("lululemon 财报分析：潜在商机与风险")
set_run_font(r, size=21, bold=True, color="0B2545")
sub = doc.add_paragraph()
sub.paragraph_format.space_after = Pt(10)
r = sub.add_run("基于 lululemon 2025 Annual Report / Form 10-K；金额单位为百万美元，EPS 除外")
set_run_font(r, size=9.5, color="555555")

add_p(
    doc,
    "核心判断：lululemon 不是资金链紧张型客户，而是“高现金、高毛利、全球扩张、但北美增长放缓和成本承压”的优质零售品牌客户。落脚点不应先放贷款，而应优先看外汇、现金管理、供应链金融、支付收单、全球账户体系和资本开支配套。",
    bold=True,
)

doc.add_heading("一、先看三张表给出的总信号", level=1)
add_table(
    doc,
    ["财务报表", "关键数据", "商机落脚点", "风险信号"],
    [
        [
            "利润表",
            "2025 财年收入 11,103；同比增长 5%。净利润 1,579；同比下降 13%。毛利率 56.6%，经营利润率 19.9%。",
            "收入仍增长，全球化仍推进；适合切入支付、外汇、会员支付、供应链结算。",
            "毛利率和经营利润率双降，说明折扣、关税、费用压力已经在利润端显现。",
        ],
        [
            "资产负债表",
            "现金 1,807；存货 1,701；存货同比增长约 18%，高于收入增速。",
            "现金管理、资金归集、短期理财、库存周转监控、供应链融资都有空间。",
            "存货增速明显快于收入，若北美需求恢复慢，后续可能继续折扣促销。",
        ],
        [
            "现金流量表",
            "经营现金流 1,602，低于上年 2,273；投资现金流净流出 662；筹资现金流净流出 1,209。",
            "资本开支、门店扩张、物流和 IT 系统建设带来付款、结算、租赁融资机会。",
            "现金创造能力从高位回落，同时仍有大额回购，现金缓冲被消耗。",
        ],
    ],
    [1500, 3000, 2600, 2760],
)

doc.add_heading("二、重点商机", level=1)
add_table(
    doc,
    ["商机方向", "财报依据", "建议切入口"],
    [
        [
            "外汇管理",
            "全球业务扩张，中国大陆增长 29%，Rest of World 增长 16%；公司使用远期外汇合约。",
            "远期结售汇、外汇期权、跨币种资金池、净投资套保、汇率风险看板。",
        ],
        [
            "现金管理",
            "账上现金 1,807，且无重大有息借款；循环信贷额度仍有备用空间。",
            "全球资金归集、短期流动性管理、账户体系、利率管理、现金预测。",
        ],
        [
            "供应链金融",
            "公司不自建工厂，越南生产占比较高，前五大生产商和面料供应商集中度较高。",
            "供应商付款、信用证、保函、应付账款优化、核心供应商融资。",
        ],
        [
            "支付与电商收单",
            "电商收入规模大，信用卡项目和交易费用对毛利有影响。",
            "收单费率优化、跨境支付、银行卡合作、会员支付、对账自动化。",
        ],
        [
            "资本开支配套",
            "公司仍在开店、投入物流和技术系统，2026 年预计资本开支继续保持高位。",
            "门店装修付款、设备租赁、工程付款管理、供应商账期安排。",
        ],
    ],
    [1900, 3650, 3810],
)

doc.add_heading("三、重点风险", level=1)
add_table(
    doc,
    ["风险", "财报表现", "关注动作"],
    [
        [
            "北美增长放缓",
            "美洲仍贡献主要收入，但 2025 年收入下降 1%，可比销售下降 3%。",
            "不要只看总收入增长，应单独跟踪美洲同店销售、折扣率和库存周转。",
        ],
        [
            "毛利率下滑",
            "毛利率从 59.2% 降至 56.6%，主要受关税、折扣和信用卡项目影响。",
            "关注 2026 年关税、促销强度、产品组合变化是否继续压缩利润。",
        ],
        [
            "存货偏高",
            "存货增长约 18%，收入增长 5%。",
            "重点看库存周转、跌价准备、季末折扣和新产品动销。",
        ],
        [
            "现金流回落",
            "经营现金流由 2,273 降至 1,602。",
            "若继续大额回购和资本开支，需要评估现金缓冲和备用授信使用情况。",
        ],
        [
            "供应链集中",
            "生产商和面料供应商集中，且亚洲供应链占比高。",
            "关注关税、物流、地缘政治、供应商中断风险。",
        ],
    ],
    [1900, 3650, 3810],
)

doc.add_heading("四、一句话判断", level=1)
add_p(
    doc,
    "lululemon 是优质客户，但不是“无风险客户”。它的商机不在传统贷款，而在外汇、现金管理、供应链金融、支付收单、全球账户体系和资本开支配套；它的风险重点是北美增长放缓、毛利率下滑、存货偏高、关税和供应链集中。",
)

doc.add_heading("五、资料来源", level=1)
for ref in [
    "lululemon 2025 Annual Report / Form 10-K, fiscal year ended February 1, 2026.",
    "用户提供的《财报分析训练素材 整理版.docx》，用于参考分析落脚点和表达结构。",
]:
    add_p(doc, ref)

doc.save(OUT)
print(OUT)
