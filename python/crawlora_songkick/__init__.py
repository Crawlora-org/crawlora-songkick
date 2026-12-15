"""Typed Songkick client for the Crawlora hosted API."""

from .platform import SongkickClient, AsyncSongkickClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = SongkickClient
AsyncClient = AsyncSongkickClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Songkick'
PLATFORM = 'songkick'
CONTRACT_REVISION = 'sha256:db1eb56c97c01d1229350b6069baa33e51c223a4480338c74147a7016547221c'

__all__ = [
    "SongkickClient", "AsyncSongkickClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
