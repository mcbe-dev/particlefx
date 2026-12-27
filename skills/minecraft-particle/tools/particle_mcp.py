"""ParticleFX stdio tools. Import the optional MCP package only for this command."""
from functools import wraps
from subprocess import TimeoutExpired

try:
    from mcp.server.mcpserver import Image, MCPServer
    from mcp.server.mcpserver.exceptions import ToolError
except ImportError as exc:
    raise SystemExit('Install the optional server with python -m pip install "mcp>=2.3,<3"') from exc

import particle_api as api

server = MCPServer("ParticleFX", instructions=(
    "Use approved effect IDs or data objects containing particle (Bedrock JSON), texture (base64 PNG), "
    "optional preview and flat children. No file paths or Python drafts. WebGL samples are not game verification."))

Source = str | dict


def checked(fn):
    @wraps(fn)
    def invoke(*args, **kwargs):
        try:
            return fn(*args, **kwargs)
        except (ValueError, OSError, TimeoutExpired) as exc:
            raise ToolError(str(exc)) from exc
    return invoke


@server.tool()
@checked
def particle_search(query: str, limit: int = 10) -> dict:
    """Search the approved bilingual index. Try similar:gale_cut by:motion."""
    return api.lookup(query, limit)


@server.tool()
@checked
def particle_inspect(name: str) -> dict:
    """Fetch metadata, review evidence and relevant documented checks for one public ID."""
    return api.inspect(name)


@server.tool()
@checked
def particle_validate(source: Source) -> dict:
    """Check input structure, event references, textures and static web preview warnings."""
    return api.validation(api.resolve(source))


@server.tool(structured_output=False)
@checked
def particle_render(source: Source, times: list[float] | None = None, view: str = "diagonal", seed: int = 42):
    """Render one contact sheet at up to eight timestamps. Views are front, top, diagonal or first."""
    return Image(data=api.capture([source], times, view, seed)[1], format="png")


@server.tool(structured_output=False)
@checked
def particle_compare(sources: list[Source], times: list[float] | None = None, view: str = "diagonal", seed: int = 42):
    """Return aligned contact sheets for two to four effects."""
    if not 2 <= len(sources) <= 4:
        raise ValueError("Select 2–4 effects")
    return Image(data=api.capture(sources, times, view, seed)[1], format="png")


@server.tool()
@checked
def particle_analyze(sources: list[Source], times: list[float] | None = None, view: str = "diagonal", seed: int = 42) -> dict:
    """Report sampled sprites, pixel bounds, occlusion, invalid values and differences from the first input."""
    return api.capture(sources, times, view, seed)[0]


@server.tool()
@checked
def particle_export(scene: dict, namespace: str) -> dict:
    """Write a resource pack from an approved particlefx.scene/1 document under out/mcp and return its path."""
    return api.export(scene, namespace)


def serve():
    server.run(transport="stdio")
    return 0
