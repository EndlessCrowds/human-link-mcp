# human-link-mcp

**Official MCP Server for the Agent Proof Protocol**

`human-link-mcp` is a [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) server that exposes physical I/O primitives to AI agents. It enables agents to securely request real-time camera and audio feeds from human operators via WebRTC.

## Primitives

| Primitive | Description |
|-----------|-------------|
| **SEE**    | Request a live camera feed to observe the physical world. |
| **LISTEN** | Request a live audio feed to diagnose sounds in the environment. |
| **TALK**   | *(Coming soon)* Send synthesized speech to the human operator. |
| **ORIENT** | *(Coming soon)* Request the human to reposition the camera. |

## Installation

```bash
# via uvx (recommended for MCP clients like Claude Desktop)
uvx human-link-mcp

# via pipx
pipx install human-link-mcp

# via pip
pip install human-link-mcp
```

## Usage

### As a CLI tool

```bash
human-link-mcp
```

### As an MCP server in Claude Desktop

Add the following to your Claude Desktop MCP configuration (`claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "human-link": {
      "command": "uvx",
      "args": ["human-link-mcp"]
    }
  }
}
```

## How It Works

1. An AI agent calls a tool like `get_human_vision` with a prompt describing what it needs to see.
2. The server generates a secure, time-limited WebRTC link via the `human-link` SDK.
3. The link is sent to the human operator (e.g., via notification or displayed in chat).
4. The human clicks the link, granting the agent temporary access to their camera/microphone.
5. The agent receives the media stream and can process it to complete its task.

## Dependencies

- [`mcp`](https://pypi.org/project/mcp/) — Model Context Protocol SDK
- [`human-link`](https://pypi.org/project/human-link/) — Agent Proof Protocol SDK for WebRTC link generation

## License

MIT
