"""ACP Math pilot domain package (independent from acp-core internals)."""
from .triangle import (
    DEFAULT_TRIANGLE_SPEC,
    TRIANGLE_BLOCK_ID,
    TRIANGLE_BLOCK_VERSION,
    TRIANGLE_DOMAIN,
    TriangleConfig,
    TriangleHeronAreaBlock,
    TriangleInput,
)

__version__ = TRIANGLE_BLOCK_VERSION

__all__ = [
    "DEFAULT_TRIANGLE_SPEC",
    "TRIANGLE_BLOCK_ID",
    "TRIANGLE_BLOCK_VERSION",
    "TRIANGLE_DOMAIN",
    "TriangleConfig",
    "TriangleHeronAreaBlock",
    "TriangleInput",
    "__version__",
]
