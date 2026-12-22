# LaTeX 模板使用

- Preport底板.tex：预习报告，Phyport底板.tex：实验报告。
- Phyport.cls / Preport.cls：文档类。注意事项.tex / 选用宏.tex：公共组件。功能实例.tex：排版示例。
- 在私有工作目录复制 Template；将 personal.example.tex 复制为 personal.local.tex，按需填写。公共默认仅显示占位符。
- 安装完整 TeX Live 或包含 ctex、xeCJK、fontspec、cncolours、stackengine 等依赖的环境。XeLaTeX 编译；需要安装原模板使用的 SimSun、SimHei、KaiTi、FangSong 和 DejaVu Sans Mono 字体。校名默认文字显示；如有合法本地校名图，可放置 figures/浙江大学.pdf（被忽略）。
- 编译示例：在 Template 目录执行 `xelatex -interaction=nonstopmode -halt-on-error Preport底板.tex`，正式报告同理，两遍。
- 课程提交版 PDF 和带身份原始数据仅留在本地私有目录。
