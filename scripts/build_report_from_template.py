from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph
from docx.shared import Inches, Pt


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = Path(r"C:\Users\18192\Desktop\《人工智能基础与应用》_实验报告样例.docx")
SCREENSHOTS = ROOT / "docs" / "screenshots"
OUTPUTS = [
    ROOT / "docs" / "26020100088_吴华聪_蛇鉴实验报告.docx",
    ROOT / "docs" / "26020100088_吴华聪_人工智能基础与应用_实验报告.docx",
    ROOT / "docs" / "蛇鉴实验报告.docx",
]

PAGES_URL = "https://wkkwmm.github.io/snake-field-guide/"
REPO_URL = "https://github.com/wkkwmm/snake-field-guide"


def fill_cover_field(paragraph: Paragraph, label: str, value: str) -> None:
    """Fill a cover field while keeping the template's original run formatting."""
    if paragraph.runs:
        first = paragraph.runs[0]
        for run in paragraph.runs[1:]:
            run._element.getparent().remove(run._element)
        first.text = label + value
    else:
        paragraph.add_run(label + value)


def fill_cover_links(paragraph: Paragraph) -> None:
    """Keep the cover label formatting while fitting both links on two short lines."""
    if not paragraph.runs:
        paragraph.add_run("成果链接：")
    label_run = paragraph.runs[0]
    for run in paragraph.runs[1:]:
        run._element.getparent().remove(run._element)
    label_run.text = "成果链接："

    first = paragraph.add_run(f" 网页：{PAGES_URL}")
    first.font.size = Pt(10)
    first.add_break()
    second = paragraph.add_run(f"       源码：{REPO_URL}")
    second.font.size = Pt(10)
    paragraph.paragraph_format.keep_together = True


def insert_paragraph_after(paragraph: Paragraph, text: str = "", style: str | None = None) -> Paragraph:
    new_p = OxmlElement("w:p")
    paragraph._p.addnext(new_p)
    new_paragraph = Paragraph(new_p, paragraph._parent)
    if style:
        new_paragraph.style = style
    if text:
        new_paragraph.add_run(text)
    return new_paragraph


def fill_section(paragraph: Paragraph, section_title: str, paragraphs: list[str]) -> Paragraph:
    if not paragraphs:
        return paragraph
    paragraph.text = paragraphs[0]
    last = paragraph
    for text in paragraphs[1:]:
        last = insert_paragraph_after(last, text, "ReportBody")
    return last


def fill_section_under_heading(doc: Document, heading_text: str, paragraphs: list[str]) -> Paragraph:
    heading = next(p for p in doc.paragraphs if p.text.strip() == heading_text)
    body = heading._p.getnext()
    body_paragraph = Paragraph(body, heading._parent)
    return fill_section(body_paragraph, heading_text, paragraphs)


def insert_picture(paragraph: Paragraph, filename: str, caption: str, width_inches: float = 5.7) -> Paragraph:
    image_p = insert_paragraph_after(paragraph, "", "Normal")
    image_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    image_p.paragraph_format.space_before = Pt(6)
    image_p.paragraph_format.space_after = Pt(3)
    image_p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    image_p.paragraph_format.first_line_indent = Inches(0)
    image_p.paragraph_format.left_indent = Inches(0)
    image_p.paragraph_format.right_indent = Inches(0)
    image_p.paragraph_format.keep_with_next = True
    image_p.add_run().add_picture(str(SCREENSHOTS / filename), width=Inches(width_inches))

    caption_p = insert_paragraph_after(image_p, caption, "ReportBody")
    caption_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption_p.paragraph_format.space_after = Pt(8)
    caption_p.paragraph_format.first_line_indent = Inches(0)
    caption_p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    for run in caption_p.runs:
        run.font.size = Pt(9)
    return caption_p


def remove_from_heading(doc: Document, heading_text: str) -> None:
    remove = False
    for paragraph in list(doc.paragraphs):
        if paragraph.text.strip().startswith(heading_text):
            remove = True
        if remove:
            paragraph._element.getparent().remove(paragraph._element)


def main() -> None:
    doc = Document(TEMPLATE)

    # Cover: only fill the existing blanks, without changing the template's styles.
    fill_cover_field(doc.paragraphs[9], "实验名称：", "  蛇鉴 · 中国野外蛇类线索检索站")
    fill_cover_field(doc.paragraphs[10], "学    号：", "  26020100088")
    fill_cover_field(doc.paragraphs[11], "姓    名：", "  吴华聪")
    fill_cover_field(doc.paragraphs[12], "班    级：", "  计算机技术")
    fill_cover_links(doc.paragraphs[13])

    section_1 = [
        "本项目名称为“蛇鉴·中国野外蛇类线索检索站”，作品形式为部署在 GitHub Pages 上的静态交互网页。选题来源于野外遇到蛇时难以快速判断物种、毒性和风险的实际问题。用户通常只能记住地点、颜色、斑纹和发现环境，而直接用一张照片作自动识别又容易产生高风险误判。",
        "作品的目标用户包括在野外、农田、林地或住宅附近遇到蛇的普通用户，以及希望按名称、别名或学名查找蛇类资料的学习者。网页希望帮助用户把零散观察线索整理为多个候选物种，并提示风险、相似种和资料来源，而不是给出虚假的“确诊结果”。",
        "项目价值主要体现在三个方面：一是通过地点、颜色、斑纹和环境等标签缩小物种范围；二是用“线索吻合度”和相似种比较替代单一识别结果；三是在检索和详情页面持续提醒用户保持距离、不要冒险捕蛇，若被咬伤应及时就医。",
    ]

    section_2 = [
        "项目的主要目标包括：支持中文名、别名和学名搜索；支持按省份、颜色、斑纹、发现环境和辅助特征筛选；支持将一句自然语言描述整理成筛选标签；展示多个候选物种及匹配理由；提供物种详情、风险说明、相似种比较和安全指南；完成手机端适配并部署到 GitHub Pages。",
        "网页采用单页应用结构，主要包括线索检索、物种图鉴、安全指南和资料说明四个页面，以及物种详情和并排比较弹窗。界面采用自然绿、米白和警示红，强调“野外图鉴”的视觉氛围。操作流程为：选择名称搜索或标签检索，整理地点与外观线索，查看候选卡片，进入物种详情，比较相似种，并查看安全提示或照片来源。",
        "数据层使用 JSON 保存 34 个中国常见及高关注蛇类的名称、学名、别名、分布、生境、颜色、斑纹、体型、风险、相似种和资料来源。匹配算法按地点、颜色、斑纹、环境和辅助特征分组加权，要求候选匹配至少若干特征组，并按线索覆盖程度排序。结果只使用“高度吻合、较吻合、部分吻合”等文字，不显示容易误导的识别概率。",
    ]

    section_3 = [
        "实际使用的工具包括 ChatGPT/Codex、HTML、CSS、JavaScript、JSON、Python、Pillow、Edge Headless 浏览器测试和 GitHub Pages。ChatGPT/Codex 主要用于需求拆解、方案讨论、代码草稿、数据结构、同义词规则、文案和测试案例；HTML、CSS 和 JavaScript 用于页面结构、交互与响应式布局；JSON 用于保存物种资料和图片授权；Python 与 Pillow 用于筛选、压缩和整理授权照片；GitHub Pages 用于最终部署。",
        "主要实施过程为：首先分析用户需求和课程要求，明确“标签检索”比“自动识蛇”更安全、更可解释；随后确定中国常见与高关注蛇类的首版范围，设计统一物种字段；接着完成页面视觉、筛选、评分、智能描述、详情和比较功能；再从 iNaturalist 研究级观察记录中筛选授权照片；最后进行浏览器自动测试、GitHub 部署和实际访问验证。",
        "本人负责确定项目选题、目标用户和功能取舍，确认采用全国常见与高关注物种，判断不应把自动识蛇作为核心承诺，并对页面方案和最终成果进行确认。AI 辅助完成了需求拆解、方案比较、低保真结构、代码初稿、JSON 数据结构、同义词规则、测试案例和部分说明文案。完整的 AI 交互过程作为独立附件提交，不写入本报告正文。",
    ]

    section_4 = [
        "作品已完成部署并通过实际访问验证。首页名称搜索、标签筛选、AI 辅助整理线索、候选卡片、物种详情、相似种比较、安全指南、资料说明和手机端布局均可正常使用。页面中的蛇类照片来自 iNaturalist 研究级观察记录，每张图片均保留作者、许可证和原始观察链接。",
        f"作品链接（GitHub Pages）：{PAGES_URL}\n源代码仓库（GitHub）：{REPO_URL}",
    ]

    section_5 = [
        "项目已完成名称搜索、多标签筛选、智能描述、候选排序、物种详情、相似种比较、安全指南、资料授权和响应式布局，并成功部署到 GitHub Pages。作品将高风险物种识别问题转化为可解释的候选检索流程，用户可以查看匹配依据，而不是只得到一个无法验证的结论。",
        "当前作品仍存在一些不足：首版只收录 34 个物种，不能覆盖全国全部蛇类；地区分布信息仍较宽泛；每个物种只有一张代表照片；离线智能描述不能处理特别复杂的自然语言；网页也不能替代专业鉴定和医疗建议。后续可以继续扩充物种、增加多角度照片和幼体/成体对照、接入更精细的分布数据，并保留“候选而非诊断”的产品边界。",
        "通过本次制作，我认识到 AI 可以显著提高需求拆解、代码草稿和资料整理效率，但在物种、毒性和急救等高风险管理问题上，不能把生成内容直接当成事实。AI 的价值不只是替人给出答案，更在于帮助人比较方案、发现问题并明确系统边界。实际作品中仍需由人完成资料筛选、功能取舍、授权检查和安全审查。",
    ]

    fill_section_under_heading(doc, "一、项目概述", section_1)
    fill_section_under_heading(doc, "二、项目目标与方案设计", section_2)
    fill_section_under_heading(doc, "三、制作工具与实施过程", section_3)
    last_4 = fill_section_under_heading(doc, "四、作品成果展示", section_4)
    fill_section_under_heading(doc, "五、项目总结与学习体会", section_5)

    insert_picture(last_4, "report-collage.png", "图 1  首页、物种详情、候选比较与安全指南", 5.7)

    # The AI collaboration record is submitted separately; the optional supplement is omitted.
    remove_from_heading(doc, "补充材料：AI 协作与迭代改进")

    # Remove the template's outline label and any unused instruction placeholders.
    for paragraph in list(doc.paragraphs):
        text = paragraph.text.strip()
        if text == "课程大作业报告大纲" or text.startswith("（本节应") or text.startswith("（展示多轮"):
            paragraph._element.getparent().remove(paragraph._element)

    for output in OUTPUTS:
        doc.save(output)
        print(f"Saved {output}")


if __name__ == "__main__":
    main()
