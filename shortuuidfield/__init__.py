from importlib.metadata import PackageNotFoundError, version
from .fields import ShortUUIDField

try:
    VERSION = version("django-shortuuidfield")
except PackageNotFoundError:
    VERSION = "unknown"
