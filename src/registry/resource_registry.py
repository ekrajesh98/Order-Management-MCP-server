from fastmcp.resources import Resource

_resource_registry: list[Resource] = []


def mcp_resource(func):
    """Decorator to register a function as an MCP tool."""

    tool = Resource.from_function(func)
    _resource_registry.append(tool)
    return func


def get_registered_resources() -> list[Resource]:
    return _resource_registry
