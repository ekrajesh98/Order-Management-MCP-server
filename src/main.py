from fastmcp import FastMCP
from fastmcp.server.auth.providers.jwt import JWTVerifier

import src.prompts  # noqa: F401
import src.resources  # noqa: F401
import src.tools  # noqa: F401
from src.config import settings
from src.registry import (
    get_registered_prompts,
    get_registered_resources,
    get_registered_tools,
)

auth_provider = JWTVerifier(
    public_key=settings.AUTH.PUBLIC_KEY,
    algorithm=settings.AUTH.ENCRYPTION_ALGORITHM,
)

mcp = FastMCP(name="orders-mcp", version="1.0.0", auth=auth_provider)

for tool in get_registered_tools():
    mcp.add_tool(tool)

for prompt in get_registered_prompts():
    mcp.add_prompt(prompt)

for resource in get_registered_resources():
    mcp.add_resource(resource)
