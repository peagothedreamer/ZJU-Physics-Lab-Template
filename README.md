# ZJU Physics Lab Report Template

浙江大学大学物理实验预习/正式报告 LaTeX 模板与可复用的 AI 辅助工作流（非校方发布）。

本仓库是独立的模板-only 版本，不包含学生姓名、学号、实际课程表、正式报告、原始照片或其他个人记录。模板来源于作者公开分享的 [物理实验报告工作流](https://peagothedreamer.github.io/learning/ai-agent-physics-lab-report/)。

## 快速开始

1. 下载或克隆模板，到**私有工作目录**复制一份。
2. 在 Template 目录将 personal.example.tex 复制为 personal.local.tex，并填写自己的信息（实际配置默认忽略）。
3. 在私有目录提供本人课程安排、获准使用的资料和真实测量数据。
4. 使用 XeLaTeX 编译预习和正式报告。参见 [模板说明](Template/README.md) 与 [数据处理](src/README.md)。
5. 原始数据、照片、带个人信息的报告 PDF 只留在私有目录，不应上传至公共仓库。

## 主要内容

- Template：两套 LaTeX 文档类、空白报告、示例排版。
- Courseware：空白课程安排示例。
- src：通用 Python 数据处理工具与依赖清单。
- AGENTS.md、CLAUDE.md、Prompt.md：面向 AI 助手的隐私优先工作流。

## 隐私保护

感兴趣的同学请只提交通用模板和明确标注的示例，无需提交真实学号或报告。运行 `python scripts/check_public.py` 扫描公共文件，另人工检查新增图片与文档（本模板默认不含二进制文件）。更改前查看 git diff；不要使用 force add 跳过忽略规则。
