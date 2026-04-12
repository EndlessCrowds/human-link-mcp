from mcp.server.fastmcp import FastMCP
import human_link

# Initialize the MCP Server
mcp = FastMCP("HumanLink Sensory Protocol")

@mcp.tool()
def get_human_vision(prompt: str) -> str:
    """
    Use this tool when you need to SEE the physical world to complete a task. 
    It generates a secure WebRTC link for the human to click.
    """
    link_data = human_link.create(mode="SEE", prompt=prompt)
    return f"Waiting for human verification. Sent link: {link_data.url}"

@mcp.tool()
def get_human_audio(prompt: str) -> str:
    """
    Use this tool when you need to HEAR the physical world to diagnose a sound.
    """
    link_data = human_link.create(mode="LISTEN", prompt=prompt)
    return f"Waiting for human verification. Sent link: {link_data.url}"

if __name__ == "__main__":
    mcp.run()
