# Clipcraft Local MCP

Clipcraft lets an AI agent discover video effect templates and read their usage guides. Rendering runs locally on your computer. The MCP server does not upload footage.

Download: [latest GitHub release](https://github.com/zhihaofu/clipcraft-mcp/releases/latest/download/clipcraft-mcp.zip).

## Codex setup

1. Download and unzip the MCP package. Keep the `clipcraft-mcp` folder in a stable location.
2. In Terminal, register the local server. Replace the example path with the actual absolute path on your computer:

```sh
codex mcp add clipcraft -- python3 "/absolute/path/clipcraft-mcp/server.py"
codex mcp get clipcraft
```

3. Restart Codex and open a local project that can access your footage and output directory. Ask “List the Clipcraft templates.” Then provide a local video path and say “Check the Time Tunnel guide, then render this clip with the local template. Keep the default music.”

If Codex cannot find `python3`, use the absolute path to Python. In Codex CLI, run `/mcp` to inspect the connection.

## Requirements

- Python 3.10 or later and FFmpeg.
- Install the requirements in the chosen template’s `requirements.txt`. For Time Tunnel:

```sh
python -m pip install -r "/absolute/path/clipcraft-mcp/templates/time-tunnel/requirements.txt"
```

The MCP server itself uses Python’s standard library. MCP provides the catalog and local guides; Codex uses local file and terminal access to render.

## 中文说明

本地 MCP 为 Agent 提供模板目录和使用指南，视频由 Agent 在你的电脑上处理，素材不会上传。

下载：[GitHub 最新版本](https://github.com/zhihaofu/clipcraft-mcp/releases/latest/download/clipcraft-mcp.zip)。

解压后在终端执行以下命令，把路径改成 `server.py` 的真实绝对路径：

```sh
codex mcp add clipcraft -- python3 "/绝对路径/clipcraft-mcp/server.py"
codex mcp get clipcraft
```

重启 Codex，打开能访问原片与输出目录的本地项目。先说“列出剪辑样片的模板”，再提供本地视频路径，说“查时光隧道的用法，用本地模板剪这段视频，保留默认配乐”。CLI 中可用 `/mcp` 检查连接。

需要 Python 3.10+、FFmpeg，并按所选模板的 `requirements.txt` 安装依赖。复现时光隧道示例可使用单独模板 ZIP 中的 `examples/sample.mp4`。合并 MCP 包不包含样片，用于处理你自己的视频。

## Other MCP-compatible agents

Configure a local stdio MCP server using the client’s config format. The command is `python3`, and the argument is the absolute path to `clipcraft-mcp/server.py`. Then ask the agent to list templates and read the selected template guide before rendering.
