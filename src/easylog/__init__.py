"""Easy logging for Python."""

# Make top-level utilities available
from easylog._functional import (
    add_filters_to_target,
    add_handlers_to_logger,
    get_filter,
    get_formatter,
    get_handler,
    get_log_level_map,
    get_log_levels,
    get_logger,
)
from easylog._object_oriented import EasyLogger
from easylog._one_step import configure_default_logger, log

# Make version number available
from easylog._version import __version__


# Define public API
__all__ = [  # noqa: RUF022
    # Metadata
    "__version__",
    # Classes
    "EasyLogger",
    # Functions
    "add_filters_to_target",
    "add_handlers_to_logger",
    "configure_default_logger",
    "get_filter",
    "get_formatter",
    "get_handler",
    "get_log_level_map",
    "get_log_levels",
    "get_logger",
    "log",
]
