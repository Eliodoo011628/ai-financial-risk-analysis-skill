from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUT = r"C:\Users\33813\Documents\Codex\2026-07-18\xxxx\outputs\金融科技-大数据智能风控行业速研.docx"


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=80, start=120, bottom=80, end=120):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for m, v in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{m}"))
        if node is None:
            node = OxmlElement(f"w:{m}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(v))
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


def set_run_font(run, east_asia="Microsoft YaHei", latin="Calibri", size=None, bold=None, color=None):
    run.font.name = latin
    run._element.rPr.rFonts.set(qn("w:eastAsia"), east_asia)
    if size:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if color:
        run.font.color.rgb = RGBColor.from_string(color)


def add_para(doc, text="", style=None, bold_prefix=None):
    p = doc.add_paragraph(style=style)
    if bold_prefix and text.startswith(bold_prefix):
        r1 = p.add_run(bold_prefix)
        set_run_font(r1, bold=True)
        r2 = p.add_run(text[len(bold_prefix):])
        set_run_font(r2)
    else:
        r = p.add_run(text)
        set_run_font(r)
    return p


doc = Document()
section = doc.sections[0]
section.page_width = Inches(8.5)
section.page_height = Inches(11)
section.top_margin = Inches(1)
section.bottom_margin = Inches(1)
section.left_margin = Inches(1)
section.right_margin = Inches(1)
section.header_distance = Inches(0.492)
section.footer_distance = Inches(0.492)

styles = doc.styles
normal = styles["Normal"]
normal.font.name = "Calibri"
normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
normal.font.size = Pt(11)
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.10

for name, size, color, before, after in [
    ("Heading 1", 16, "2E74B5", 16, 8),
    ("Heading 2", 13, "2E74B5", 12, 6),
    ("Heading 3", 12, "1F4D78", 8, 4),
]:
    st = styles[name]
    st.font.name = "Calibri"
    st._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    st.font.size = Pt(size)
    st.font.color.rgb = RGBColor.from_string(color)
    st.font.bold = True
    st.paragraph_format.space_before = Pt(before)
    st.paragraph_format.space_after = Pt(after)
    st.paragraph_format.line_spacing = 1.10

title = doc.add_paragraph()
title.paragraph_format.space_after = Pt(3)
run = title.add_run("金融科技-大数据智能风控行业速研")
set_run_font(run, size=22, bold=True, color="0B2545")

subtitle = doc.add_paragraph()
subtitle.paragraph_format.space_after = Pt(10)
r = subtitle.add_run("面向非行业读者的快速扫盲版 | 结构与表达参考行业速研训练样例")
set_run_font(r, size=10, color="555555")

add_para(
    doc,
    "本文目标：用公开信息把“大数据智能风控”讲清楚，帮助没有金融科技背景的读者快速知道这个行业在做什么、怎么赚钱、看企业时该问什么。",
)

doc.add_heading("一、看一家企业，先问三大问题", level=1)
q_table = doc.add_table(rows=1, cols=3)
q_table.alignment = WD_TABLE_ALIGNMENT.LEFT
q_table.style = "Table Grid"
headers = ["问题", "具体问法", "为什么重要"]
for i, h in enumerate(headers):
    cell = q_table.rows[0].cells[i]
    set_cell_shading(cell, "F2F4F7")
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rr = p.add_run(h)
    set_run_font(rr, bold=True, color="0B2545")

questions = [
    (
        "1. 做哪类风控场景？",
        "是信贷风控、反欺诈、支付风控、贷后预警、催收分案，还是给银行做整套风险中台？",
        "不同场景的客户、数据、模型要求完全不一样，竞争对手和收费方式也不同。",
    ),
    (
        "2. 数据从哪里来？",
        "数据来源是否合法、稳定、可解释？是否涉及征信、个人信息、设备、交易、经营流水等敏感数据？",
        "大数据风控的核心不是“数据越多越好”，而是数据合规、质量高、能持续更新。",
    ),
    (
        "3. 掌握核心风控吗？",
        "企业是提供模型工具、决策引擎和数据治理，还是替金融机构直接决定放不放贷？",
        "监管要求金融机构不能把核心风控外包。科技公司越靠近“最终拍板”，合规风险越高。",
    ),
]
for row_data in questions:
    row = q_table.add_row()
    for i, text in enumerate(row_data):
        p = row.cells[i].paragraphs[0]
        rr = p.add_run(text)
        set_run_font(rr)
set_table_geometry(q_table, [2100, 4100, 3160])

doc.add_heading("二、七个维度：行研摘要", level=1)
summary = [
    (
        "基本逻辑",
        "大数据智能风控，就是用数据和模型判断“这个客户会不会骗我、会不会还不上钱、这笔交易是不是异常”。传统风控靠人工看材料、看征信、看抵押物；智能风控把客户身份、征信、交易、设备、行为、经营流水、供应链、司法舆情等信息综合起来，形成授信、定价、预警、拦截等决策。它本质上是金融机构的“风险雷达”。",
    ),
    (
        "应用场景",
        "主要用在五类场景：贷前准入和授信，判断能不能借、借多少；贷中监控，发现资金挪用、多头借贷、异常交易；反欺诈，识别黑产、盗刷、虚假申请；贷后预警和催收分案，判断谁可能逾期、怎么处置；小微和供应链金融，用企业经营、发票、物流、订单等数据补足传统抵押不足的问题。",
    ),
    (
        "核心能力",
        "数据能力看能不能接入、清洗、治理多源数据；模型能力看能不能做评分卡、机器学习、图谱、异常检测，并持续迭代；决策能力看能不能把模型结果变成“通过/拒绝/额度/利率/人工复核”的规则；解释能力看能不能说明拒贷、降额、预警的原因；合规能力看能不能满足个人信息保护、征信、数据安全要求。",
    ),
    (
        "评价指标",
        "看企业不能只看“AI概念”。重点看数据源是否合法稳定、模型KS/AUC/召回率等效果是否经真实业务验证、误杀率是否可控、规则引擎是否可配置、模型上线后是否能监控漂移、系统是否低延迟高可用、客户是不是银行/消金/支付等强金融客户。金融风控不是演示系统，最终看坏账率、欺诈损失、审批效率和合规事故。",
    ),
    (
        "技术趋势",
        "第一，风控从“单点评分”走向“全生命周期风控”，覆盖贷前、贷中、贷后。第二，知识图谱和关系网络更重要，用来识别团伙欺诈、关联交易、实际控制人风险。第三，大模型会更多用于材料审核、规则生成、客服质检、催收话术、风险报告生成，但直接替代授信决策仍受合规和可解释性约束。第四，隐私计算、联邦学习、数据脱敏会变重要，因为数据不能再粗放流动。",
    ),
    (
        "市场空间",
        "这个行业没有一个像“新能源汽车销量”那样统一口径的市场总量，因为它嵌在银行、消费金融、支付、保险、征信、助贷和监管科技里。需求是真实存在的：金融机构要降坏账、反欺诈、做普惠金融，还要提高线上审批效率；但供给端会分化，大银行偏自建，中小银行、消金公司、地方金融机构更依赖外部厂商。",
    ),
    (
        "政策监管",
        "政策一边鼓励“数据+AI”提升金融服务效率，一边强监管数据、征信和自动化决策。关键红线包括：个人信息处理要合法必要，自动化决策要透明公平；征信业务需要资质，金融机构不得和无资质机构合作获取征信服务；银行保险机构要建立数据全生命周期安全管理；互联网贷款核心风控不能外包。",
    ),
]
s_table = doc.add_table(rows=1, cols=2)
s_table.alignment = WD_TABLE_ALIGNMENT.LEFT
s_table.style = "Table Grid"
for i, h in enumerate(["维度", "行研摘要"]):
    cell = s_table.rows[0].cells[i]
    set_cell_shading(cell, "F2F4F7")
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rr = p.add_run(h)
    set_run_font(rr, bold=True, color="0B2545")
for dim, text in summary:
    row = s_table.add_row()
    r0 = row.cells[0].paragraphs[0].add_run(dim)
    set_run_font(r0, bold=True, color="1F4D78")
    r1 = row.cells[1].paragraphs[0].add_run(text)
    set_run_font(r1)
set_table_geometry(s_table, [1700, 7660])

doc.add_heading("三、一句话总结", level=1)
add_para(
    doc,
    "大数据智能风控不是“用AI算命放贷”，而是把金融机构过去分散、滞后、靠人工判断的风险管理，升级成数据驱动、模型辅助、实时预警、可审计可解释的系统。这个行业的核心竞争力，不是模型名字多高级，而是数据合规、风控有效、系统稳定、能帮金融机构少亏钱且不踩监管红线。",
)

doc.add_heading("四、公开资料参考", level=1)
refs = [
    "中国人民银行：《金融科技发展规划（2022-2025年）》",
    "原银保监会：《商业银行互联网贷款管理暂行办法》",
    "国家金融监督管理总局：《银行保险机构数据安全管理办法》",
    "全国人大：《中华人民共和国个人信息保护法》",
    "中国人民银行：《征信业务管理办法》",
]
for ref in refs:
    add_para(doc, ref)

footer = section.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
fr = footer.add_run("金融科技-大数据智能风控行业速研")
set_run_font(fr, size=9, color="555555")

doc.save(OUT)
print(OUT)
