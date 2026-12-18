"""Jinja2 environment and response helpers for pages translated from the source templates."""
import json
from pathlib import Path
from typing import Any, Dict, Optional
from urllib.parse import quote, unquote

from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

_BASE = Path(__file__).resolve().parent
FLASH_COOKIE = "flash"
templates = Jinja2Templates(directory=str(_BASE / "templates"))
templates.env.globals["msg"] = json.loads((_BASE / "messages.json").read_text(encoding="utf-8"))


def field_value(obj: Any, name: str) -> str:
    snake = "".join("_" + c.lower() if c.isupper() else c for c in name).lstrip("_")
    value = getattr(obj, snake, None) if obj is not None else None
    return "" if value is None else value


templates.env.globals["field_value"] = field_value


def _read_flash(request) -> Dict[str, str]:
    raw = request.cookies.get(FLASH_COOKIE)
    if not raw:
        return {}
    try:
        data = json.loads(unquote(raw))
    except ValueError:
        return {}
    return data if isinstance(data, dict) else {}


def render(request, name: str, context: Dict[str, Any], flash: Optional[Dict[str, str]] = None):
    stored = _read_flash(request)
    response = templates.TemplateResponse(request, name, {**context, **stored})
    if flash:
        response.set_cookie(FLASH_COOKIE, quote(json.dumps(flash)), httponly=True)
    elif stored:
        response.delete_cookie(FLASH_COOKIE)
    return response


def redirect_with_flash(url: str, flash: Optional[Dict[str, str]] = None) -> RedirectResponse:
    response = RedirectResponse(url=url, status_code=302)
    if flash:
        response.set_cookie(FLASH_COOKIE, quote(json.dumps(flash)), httponly=True)
    return response