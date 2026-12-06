from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
SCREENSHOTS = ROOT / "docs" / "screenshots"
OUTPUT = ROOT / "docs" / "蛇鉴实验报告.docx"

GREEN = RGBColor(0x31, 0x5A, 0x3B)
DARK = RGBColor(0x1D, 0x28, 0x1F)
MUTED = RGBColor(0x69, 0x74, 0x6B)
RED = RGBColor(0x9F, 0x37, 0x2B)


def set_cell_shading(cell, fill: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_run_font(run, name: str = "Microsoft YaHei", size: float | None = None, bold: bool | None = None):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold


def add_body(doc: Document, text: str, *, bold_prefix: str | None = None, space_after: float = 7):
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.space_after = Pt(space_after)
    paragraph.paragraph_format.line_spacing = 1.55
    if bold_prefix and text.startswith(bold_prefix):
        first = paragraph.add_run(bold_prefix)
        set_run_font(first, size=10.5, bold=True)
        rest = paragraph.add_run(text[len(bold_prefix):])
        set_run_font(rest, size=10.5)
    else:
        run = paragraph.add_run(text)
        set_run_font(run, size=10.5)
    return paragraph


def add_bullets(doc: Document, items: list[str]):
    for item in items:
        paragraph = doc.add_paragraph(style="List Bullet")
        paragraph.paragraph_format.space_after = Pt(4)
        paragraph.paragraph_format.line_spacing = 1.45
        run = paragraph.add_run(item)
        set_run_font(run, size=10.5)


def add_numbered(doc: Document, items: list[str]):
    for item in items:
        paragraph = doc.add_paragraph(style="List Number")
        paragraph.paragraph_format.space_after = Pt(4)
        paragraph.paragraph_format.line_spacing = 1.45
        run = paragraph.add_run(item)
        set_run_font(run, size=10.5)


def add_heading(doc: Document, text: str, level: int = 1):
    paragraph = doc.add_heading(level=level)
    paragraph.paragraph_format.space_before = Pt(12 if level == 1 else 8)
    paragraph.paragraph_format.space_after = Pt(7)
    run = paragraph.add_run(text)
    set_run_font(run, size=17 if level == 1 else 13, bold=True)
    run.font.color.rgb = GREEN if level == 1 else DARK


def add_caption(doc: Document, text: str):
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_after = Pt(8)
    run = paragraph.add_run(text)
    set_run_font(run, size=9, bold=False)
    run.font.color.rgb = MUTED


def add_image(doc: Document, filename: str, caption: str, width: float = 6.2):
    path = SCREENSHOTS / filename
    if not path.exists():
        add_body(doc, f"[缺少截图：{filename}]")
        return
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run()
    run.add_picture(str(path), width=Inches(width))
    add_caption(doc, caption)


def add_table(doc: Document, headers: list[str], rows: list[list[str]], widths: list[float] | None = None):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    for i, header in enumerate(headers):
        cell = table.rows[0].cells[i]
        set_cell_shading(cell, "E0EBDF")
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        paragraph = cell.paragraphs[0]
        run = paragraph.add_run(header)
        set_run_font(run, size=9.5, bold=True)
        run.font.color.rgb = DARK
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cells[i].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
            paragraph = cells[i].paragraphs[0]
            paragraph.paragraph_format.space_after = Pt(1)
            run = paragraph.add_run(value)
            set_run_font(run, size=9)
    if widths:
        for row in table.rows:
            for i, width in enumerate(widths):
                row.cells[i].width = Cm(width)
    doc.add_paragraph().paragraph_format.space_after = Pt(1)


def style_document(doc: Document) -> None:
    section = doc.sections[0]
    section.top_margin = Cm(2.2)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(2.2)
    section.right_margin = Cm(2.2)

    normal = doc.styles["Normal"]
    normal.font.name = "Microsoft YaHei"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    normal.font.size = Pt(10.5)

    for style_name in ["List Bullet", "List Number"]:
        style = doc.styles[style_name]
        style.font.name = "Microsoft YaHei"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")


def build_title_page(doc: Document) -> None:
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_before = Pt(70)
    run = paragraph.add_run("《人工智能基础与应用》")
    set_run_font(run, size=20, bold=True)
    run.font.color.rgb = GREEN

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_before = Pt(4)
    run = paragraph.add_run("实  验  报  告")
    set_run_font(run, size=26, bold=True)
    run.font.color.rgb = DARK

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_before = Pt(55)
    run = paragraph.add_run("蛇鉴 · 中国野外蛇类线索检索站")
    set_run_font(run, size=22, bold=True)
    run.font.color.rgb = GREEN

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run("一个可解释的蛇类标签检索与候选比较网页")
    set_run_font(run, size=12)
    run.font.color.rgb = MUTED

    doc.add_paragraph().paragraph_format.space_after = Pt(50)

    fields = [
        ("实验名称", "蛇鉴 · 中国野外蛇类线索检索"),
        ("学    号", "____________________________"),
        ("姓    名", "____________________________"),
        ("班    级", "____________________________"),
        ("成果链接", "https://wkkwmm.github.io/snake-field-guide/"),
    ]
    table = doc.add_table(rows=len(fields), cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    for i, (label, value) in enumerate(fields):
        label_cell, value_cell = table.rows[i].cells
        label_cell.width = Cm(3.5)
        value_cell.width = Cm(11.0)
        set_cell_shading(label_cell, "F3EFE5")
        p = label_cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(label)
        set_run_font(run, size=10.5, bold=True)
        p2 = value_cell.paragraphs[0]
        run2 = p2.add_run(value)
        set_run_font(run2, size=10.5)

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_before = Pt(80)
    run = paragraph.add_run("2026 年 12 月")
    set_run_font(run, size=11)
    run.font.color.rgb = MUTED

    doc.add_page_break()


def build_report(doc: Document) -> None:
    add_heading(doc, "一、项目概述", 1)
    add_heading(doc, "1.1 项目名称与形式", 2)
    add_body(doc, "项目名称为“蛇鉴 · 中国野外蛇类线索检索”，作品形式为部署在 GitHub Pages 上的静态交互网页。")

    add_heading(doc, "1.2 选题背景", 2)
    add_body(
        doc,
        "在野外遇到蛇时，普通用户往往只能记住颜色、斑纹、体型和出现环境，很难立即说出物种名称。与此同时，直接用一张照片做“自动识蛇”存在较高误判风险，尤其容易把无毒蛇误认为毒蛇，或把医学重要毒蛇误认为无毒蛇。",
    )
    add_body(
        doc,
        "因此，本项目没有把“拍照自动识别”作为核心承诺，而是设计一个可解释的线索检索系统：用户选择自己能够确认的特征，网页返回多个候选物种，并展示匹配依据、风险提示、相似种和图片来源。",
    )

    add_heading(doc, "1.3 目标用户与使用场景", 2)
    add_bullets(
        doc,
        [
            "在中国野外、农田、林地或住宅附近遇到蛇，希望初步缩小物种范围的普通用户；",
            "已经知道部分名称或别名，希望快速查找图片与资料的用户；",
            "需要做课程演示或了解常见毒蛇与非毒蛇差异的学习者。",
        ],
    )
    add_body(doc, "主要使用场景是手机端在安全距离外记录线索，或在电脑端进行物种对比和学习。")

    add_heading(doc, "1.4 项目解决的问题与价值", 2)
    add_numbered(
        doc,
        [
            "将零散的野外观察特征转化为可以比较的候选物种；",
            "避免用一个“最像结果”误导用户，改为展示多个候选和匹配理由；",
            "在检索界面中持续提示安全边界，避免用户为了确认蛇种而靠近、追打或捕捉蛇。",
        ],
    )
    add_body(
        doc,
        "本项目的价值不在于替代专业鉴定，而在于帮助用户把观察信息整理得更清楚，并为后续咨询专业人员或就医提供线索。",
    )

    doc.add_page_break()
    add_heading(doc, "二、项目目标与方案设计", 1)
    add_heading(doc, "2.1 项目目标", 2)
    add_bullets(
        doc,
        [
            "支持按中文名、别名和学名搜索；",
            "支持按地点、颜色、斑纹、环境、体型和辅助特征筛选；",
            "支持把一句自然语言描述整理成筛选标签；",
            "返回多个优先候选，并显示匹配项；",
            "提供物种详情、风险说明和相似种比较；",
            "提供独立的蛇伤安全提示和照片授权说明；",
            "完成手机端适配并部署到 GitHub Pages。",
        ],
    )

    add_heading(doc, "2.2 产品原则", 2)
    add_numbered(
        doc,
        [
            "不直接给出唯一蛇种。页面使用“候选物种”和“线索吻合度”，不使用“识别概率”。",
            "不伪装 AI 能力。运行时的智能描述只做标签提取，不调用大模型判定蛇种。",
            "地区只作提示。省份信息用于说明分布记录，不显示虚假的遇见概率。",
            "安全提示优先。被咬伤时应先远离蛇、联系急救或就医，不依赖网页判断。",
            "图片必须可追溯。使用真实观察照片，并保留作者、许可证和原始记录链接。",
        ],
    )

    add_heading(doc, "2.3 核心功能与模块结构", 2)
    add_body(doc, "网页采用单页应用结构，包含四个主要页面和一个详情/比较层：")
    add_bullets(
        doc,
        [
            "线索检索页：名称搜索、AI 描述辅助、多标签筛选、候选卡片；",
            "物种图鉴页：搜索并浏览全部收录物种；",
            "安全指南页：被咬伤后的通用安全提示与不建议做法；",
            "资料说明页：收录范围、AI 使用说明、照片授权和免责声明；",
            "详情与比较弹窗：物种资料、相似种、资料来源、并排比较。",
        ],
    )

    add_heading(doc, "2.4 数据设计", 2)
    add_body(doc, "每个物种使用统一 JSON 字段，主要包括：")
    add_bullets(
        doc,
        [
            "中文名、别名、学名、分类备注；",
            "风险等级、医学重要性说明；",
            "分布省份、发现环境；",
            "主色、斑纹、体型、活动时间；",
            "识别特征、相似种及区别；",
            "资料来源、照片授权与原始观察记录。",
        ],
    )
    add_body(doc, "首版共收录 34 个物种，其中 16 个为医学重要、医学关注或高医学风险毒蛇，18 个为常见非毒蛇。")

    add_heading(doc, "2.5 匹配算法设计", 2)
    add_numbered(
        doc,
        [
            "用户选择地点、颜色、斑纹、环境和特征；",
            "每组根据匹配比例计算分数；",
            "多组线索时，要求候选至少匹配其中若干个特征组；",
            "结果按吻合度排序，并展示具体匹配项；",
            "页面只显示“高度吻合 / 较吻合 / 部分吻合”等文字，不给出识别概率。",
        ],
    )
    add_body(doc, "这一方法的优点是用户能够看到“为什么它被列为候选”，而不是把最终判断完全交给黑箱模型。")

    add_heading(doc, "2.6 界面风格与操作流程", 2)
    add_body(doc, "界面采用“野外图鉴 + 轻量工作台”的视觉方向，使用自然绿、米白和警示红。主要操作流程为：")
    add_body(doc, "选择名称搜索或标签检索 → 整理地点与外观线索 → 查看候选卡片 → 打开物种详情 → 比较相似种 → 查看安全提示或资料来源。")
    add_image(doc, "home-top.png", "图 1  首页与线索检索界面", 6.0)
    add_image(doc, "results-filtered.png", "图 2  使用自然语言整理线索后的候选结果", 6.0)

    doc.add_page_break()
    add_heading(doc, "三、制作工具与实施过程", 1)
    add_heading(doc, "3.1 使用工具", 2)
    add_table(
        doc,
        ["工具", "用途"],
        [
            ["ChatGPT / Codex", "需求拆解、方案讨论、代码草稿、文案与测试案例"],
            ["HTML / CSS / JavaScript", "页面结构、视觉样式、筛选和交互逻辑"],
            ["JSON", "保存物种资料和图片授权信息"],
            ["Python + Pillow", "筛选、压缩和整理授权照片"],
            ["Edge Headless + CDP", "浏览器自动烟雾测试与截图"],
            ["GitHub Pages", "最终网页部署"],
        ],
        [4.2, 11.4],
    )

    add_heading(doc, "3.2 主要实施步骤", 2)
    add_numbered(
        doc,
        [
            "需求分析：从用户最初的“标签搜蛇 + 名称搜索 + 毒性说明”出发，区分检索、鉴定和医疗建议的边界。",
            "方案收敛：将“自动识蛇”改为“可解释的候选检索”，确定中国常见与高关注物种作为首版范围。",
            "信息架构：确定检索、图鉴、安全指南和资料说明四个页面，以及详情和比较弹窗。",
            "数据准备：设计物种 JSON 字段，筛选 34 个物种，并为其匹配研究级观察照片。",
            "页面实现：完成名称搜索、标签筛选、智能描述、候选评分、详情、比较和响应式布局。",
            "测试修正：使用浏览器自动测试检查筛选、搜索、详情、比较和页面切换，并修正自然语言识别和筛选严格程度。",
            "部署准备：补充 README、运行说明、图片授权和 AI 协作记录。",
        ],
    )

    add_heading(doc, "3.3 本人承担的工作与 AI 辅助部分", 2)
    add_body(doc, "本人承担的工作：", bold_prefix="本人承担的工作：")
    add_bullets(
        doc,
        [
            "确定项目选题和面向的用户场景；",
            "决定首版采用全国常见与高关注物种，而不是一次收录全国全部蛇类；",
            "判断自动拍照识蛇不适合作为课程作品的核心承诺；",
            "对页面方案、视觉方向和功能取舍进行确认；",
            "后续继续核对物种资料、部署仓库并完成最终提交。",
        ],
    )
    add_body(doc, "AI 辅助完成的工作：", bold_prefix="AI 辅助完成的工作：")
    add_bullets(
        doc,
        [
            "将长需求拆解为产品模块；",
            "比较“拍照识别”和“标签检索”的可行性；",
            "生成低保真原型和页面结构；",
            "编写初版 HTML/CSS/JavaScript；",
            "设计物种 JSON 结构和同义词规则；",
            "生成测试流程和部分说明文案。",
        ],
    )

    doc.add_page_break()
    add_heading(doc, "四、作品成果展示", 1)
    add_heading(doc, "4.1 线索检索与智能描述", 2)
    add_body(
        doc,
        "在线索检索页中，用户可以输入“云南水边，通体绿色，尾巴尖有点红”，系统会自动整理出地点、环境、颜色和尾尖特征，并返回 9 个候选。页面展示匹配标签和吻合度，同时保留多个候选，避免把结果包装成确诊。",
    )
    add_body(doc, "当前作品已通过 GitHub Pages 部署，访问地址为：https://wkkwmm.github.io/snake-field-guide/。")
    add_heading(doc, "4.2 物种详情", 2)
    add_body(doc, "详情页展示图片、学名、风险等级、体型、活动时间、识别特征、分布、生境、安全提示、相似种和资料来源。")
    add_image(doc, "species-detail.png", "图 3  眼镜王蛇物种详情", 6.1)

    add_heading(doc, "4.3 相似种比较", 2)
    add_body(doc, "用户最多可以同时选择 3 个候选进行并排比较，比较项包括风险、学名、体型、颜色、斑纹、生境、关键特征和分布提示。")
    add_image(doc, "species-compare.png", "图 4  候选物种并排比较", 6.1)

    add_heading(doc, "4.4 物种图鉴与安全指南", 2)
    add_body(doc, "图鉴页支持按中文名、别名和学名搜索。安全指南页突出“远离蛇、记录线索、尽快就医、减少活动”等原则，并列出不建议依赖的做法。")
    add_image(doc, "catalog.png", "图 5  物种图鉴", 5.9)
    add_image(doc, "safety-guide.png", "图 6  安全指南", 5.9)

    add_heading(doc, "4.5 手机端适配", 2)
    add_body(doc, "页面针对手机端重新排列搜索、筛选和候选卡片，方便在野外场景中单手浏览。")
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run()
    run.add_picture(str(SCREENSHOTS / "mobile-home.png"), width=Inches(2.2))
    add_caption(doc, "图 7  手机端首页")

    doc.add_page_break()
    add_heading(doc, "五、项目总结与学习体会", 1)
    add_heading(doc, "5.1 项目目标完成情况", 2)
    add_body(doc, "首版完成了名称搜索、多标签筛选、智能描述、候选排序、物种详情、相似种比较、安全指南、资料授权和响应式布局。作品已经具备部署到 GitHub Pages 的条件，但还需填写实际部署链接，并继续核对部分物种资料。")

    add_heading(doc, "5.2 项目效果", 2)
    add_body(doc, "项目的主要效果不是“百分之百识别蛇”，而是把一个高风险问题转化为可解释、可比较、带有安全边界的检索流程。对于课程展示来说，用户能够清楚看到数据、算法、界面和 AI 之间的关系。")

    add_heading(doc, "5.3 主要不足", 2)
    add_bullets(
        doc,
        [
            "只收录 34 个物种，不能覆盖全国全部蛇类；",
            "地区分布仍较宽泛，未接入精细地理数据；",
            "每个物种只有一张代表照片，无法体现幼体和个体差异；",
            "智能描述依赖离线同义词规则，不能处理复杂长句；",
            "网页不能替代专业鉴定和医疗建议。",
        ],
    )

    add_heading(doc, "5.4 后续改进方向", 2)
    add_numbered(
        doc,
        [
            "扩充全国蛇类数据并增加更多相似种；",
            "为每个物种增加多角度照片和幼体/成体对照；",
            "引入经过审核的分布数据与地图；",
            "改进自然语言规则，或使用有后端保护的大模型接口；",
            "增加专业机构审核记录和资料更新时间；",
            "持续保留“候选而非诊断”的产品边界。",
        ],
    )

    add_heading(doc, "5.5 对 AI 能力与局限的认识", 2)
    add_body(doc, "AI 能显著提高需求拆解、代码草稿和资料整理效率，但在物种、毒性和急救等高风险管理问题上，不能把生成内容直接当成事实。本次制作中最重要的学习是：AI 的价值不只是“替人做决定”，还可以帮助人更快地比较方案、暴露问题，并让最终系统的边界更清楚。")

    doc.add_page_break()
    add_heading(doc, "补充材料：AI 协作与迭代改进", 1)
    add_body(doc, "关键迭代节点包括：")
    add_numbered(
        doc,
        [
            "从“拍照识蛇”转向“可解释的标签检索”；",
            "决定保留离线 AI 描述辅助，但不假装自动判定蛇种；",
            "将地区信息从“概率”改为“分布提示”；",
            "从低保真草图收敛到单页检索工作台；",
            "通过浏览器测试修正自然语言识别和多线索筛选。",
        ],
    )

    add_heading(doc, "AI 协作关键节点表", 2)
    add_table(
        doc,
        ["节点", "问题", "AI 输出", "人工取舍", "结果"],
        [
            ["需求澄清", "标签、名称、毒性与急救信息混杂", "拆分检索、详情与安全提示", "不做个体化医疗结论", "形成完整范围"],
            ["AI 取舍", "课程鼓励 AI，但自动识蛇不可靠", "一句话描述转为标签", "保留能力边界", "AI 辅助而非自动判定"],
            ["地区信息", "希望体现地区差异", "改为分布提示与加权", "不显示虚假概率", "避免误导"],
            ["界面方案", "新手与熟练用户需求不同", "工作台与向导式两种方案", "采用组合式布局", "兼顾浏览与筛选"],
            ["评分设计", "单一结果易误导", "分组加权与匹配项", "使用吻合度措辞", "结果可解释"],
            ["测试修正", "尾尖特征未识别、候选过多", "浏览器烟雾测试", "补充同义词并提高严格度", "关键路径通过"],
        ],
        [2.1, 3.7, 4.0, 3.2, 2.7],
    )

    add_body(doc, "完整的提示词、AI 输出、人工取舍和测试记录见项目目录中的 AI 协作记录文件。提交课程作业时，建议同时导出本次对话的完整记录作为附件。")


def main() -> None:
    doc = Document()
    style_document(doc)
    build_title_page(doc)
    build_report(doc)
    doc.save(OUTPUT)
    print(f"Saved {OUTPUT}")


if __name__ == "__main__":
    main()
