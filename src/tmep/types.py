from __future__ import annotations

from collections.abc import Callable
from typing import Any

Values = dict[str, Any]

FunctionCollection = dict[str, Callable[..., str | int]]
