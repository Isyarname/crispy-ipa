from importlib.metadata import version, PackageNotFoundError
from .transcriber import Transcriber
from .conversion import is_word_token

try:
    __version__ = version("crispy-ipa")
except PackageNotFoundError:
    __version__ = "0.0.0-dev"

__all__ = ["Transcriber", "is_word_token"]
