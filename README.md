# Quick Visual Learning

将有出处的内容转换成可离线翻页的知识卡与交互流程。仅提供通用工作流、空白输入结构和渲染程序。

用 Python 3.10 或更新版本，复制 lesson.template.json 为 lesson.json。按 SKILL.md 填写材料和出处，再运行 `python build.py`。空白模板不能直接发布。运行 `python -m unittest` 验证。

内部版 study.html 可切换推演，对外版 share.html 构建时剔除推演卡。标题、原文、出处及流程分支仍写入对外文件，请先审核。输入和生成页面默认不纳入 Git。

MIT 许可。
