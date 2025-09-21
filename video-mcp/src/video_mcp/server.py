
import click
from fastmcp import FastMCP

from video_mcp.prompts import general_system_prompt, routing_system_prompt, tool_use_system_prompt
from video_mcp.resources import list_tables
from video_mcp.tools import (
    ask_question_about_video,
    get_video_clip_from_image,
    get_video_clip_from_user_query,
    process_video,
)


def add_mcp_tools(mcp: FastMCP):
    # Use the tool decorator to add tools
    mcp.tool(
        name="process_video",
        description="Process a video file and prepare it for searching.",
        tags={"video", "process"},
    )(process_video)

    mcp.tool(
        name="get_video_clip_from_user_query",
        description="Use this tool to get a video clip from a video file based on a user query or question.",
        tags={"video", "clip", "query", "question"},
    )(get_video_clip_from_user_query)

    mcp.tool(
        name="get_video_clip_from_image",
        description="Use this tool to get a video clip from a video file based on a user image.",
        tags={"video", "clip", "image"},
    )(get_video_clip_from_image)

    mcp.tool(
        name="ask_question_about_video",
        description="Use this tool to get an answer to a question about the video.",
        tags={"ask", "question", "information"},
    )(ask_question_about_video)


def add_mcp_resources(mcp: FastMCP):
    mcp.add_resource_fn(
        fn=list_tables,
        uri="file:///app/.records/records.json",
        name="list_tables",
        description="List all video indexes currently available.",
        tags={"resource", "all"},
    )


def add_mcp_prompts(mcp: FastMCP):
    # Use the prompt decorator to add prompts
    mcp.prompt(
        name="routing_system_prompt",
        description="Latest version of the routing prompt from Opik.",
        tags={"prompt", "routing"},
    )(routing_system_prompt)

    mcp.prompt(
        name="tool_use_system_prompt",
        description="Latest version of the tool use prompt from Opik.",
        tags={"prompt", "tool_use"},
    )(tool_use_system_prompt)

    mcp.prompt(
        name="general_system_prompt",
        description="Latest version of the general prompt from Opik.",
        tags={"prompt", "general"},
    )(general_system_prompt)


mcp = FastMCP("VideoProcessor")

add_mcp_prompts(mcp)
add_mcp_tools(mcp)
add_mcp_resources(mcp)


@click.command()
@click.option("--port", default=9090, help="FastMCP server port")
@click.option("--host", default="0.0.0.0", help="FastMCP server host")
@click.option("--transport", default="streamable-http", help="MCP Transport protocol type")
def run_mcp(port, host, transport):
    """
    Run the FastMCP server with the specified port, host, and transport protocol.
    """
    mcp.run(host=host, port=port, transport=transport)


if __name__ == "__main__":
    run_mcp()