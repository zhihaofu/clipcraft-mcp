# Clipcraft MCP v0.1.0

Initial public release of the local Clipcraft MCP server.

- Discover 10 video effect templates with `list_templates`.
- Read a selected template’s local guide with `get_template_guide`.
- Render with the template scripts on the user's computer; this MCP package does not upload or render footage remotely.
- Includes Python source, template guides, scripts, parameters, and required bundled music. It excludes sample MP4s. Use the separate template ZIP when you want the example footage.
- Requirements: Python 3.10+, FFmpeg, and the selected template's Python dependencies.

Codex setup instructions are in `README.md` and on the Clipcraft website.

## 中文

剪辑样片本地 MCP 首个公开版本。

- `list_templates` 查询 10 个视频特效模板。
- `get_template_guide` 读取对应模板的本地指南。
- 渲染脚本在用户电脑上运行；MCP 不会上传原片，也不提供远程渲染。
- 包含 Python 源码、模板指南、脚本、参数和所需配乐，不含 MP4 样片。复现样片请下载独立模板 ZIP。
- 需要 Python 3.10+、FFmpeg 和所选模板依赖。
