"""kubecast: forecast server load minutes ahead, with the full MLOps lifecycle."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("kubecast")
except PackageNotFoundError:
    __version__ = "0.0.0"
