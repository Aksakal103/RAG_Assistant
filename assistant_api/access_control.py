import hashlib
import hmac
import json
import re
from pathlib import Path


def load_credentials(path, *, rag=False, modes=(), profiles=()):
    if not path:
        return None
    try:
        rows = json.loads(Path(path).read_text(encoding="utf-8-sig"))
        if not isinstance(rows, list) or not rows:
            raise ValueError()
        result = {}
        names = set()
        for row in rows:
            name = row["id"]
            digest = row["sha256"]
            if not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", name) or not re.fullmatch(r"[a-f0-9]{64}", digest):
                raise ValueError()
            if name in names or digest in result:
                raise ValueError()
            names.add(name)
            grants = {}
            if rag:
                for endpoint, allowed in (("query", modes), ("retrieve", modes), ("generate", profiles)):
                    values = row.get(endpoint, [])
                    if not isinstance(values, list) or any(not isinstance(v, str) or v not in allowed for v in values):
                        raise ValueError()
                    grants[endpoint] = frozenset(values)
            if set(row) - ({"id", "sha256", "query", "retrieve", "generate"} if rag else {"id", "sha256"}):
                raise ValueError()
            result[digest] = (name, grants)
        return result
    except Exception:
        raise RuntimeError("Invalid credential configuration") from None


def authenticate(credentials, token):
    if not token or len(token) > 512:
        return None
    digest = hashlib.sha256(token.encode()).hexdigest()
    return next((value for key, value in credentials.items() if hmac.compare_digest(key, digest)), None)

from fastapi import HTTPException

def authorize(request, endpoint, profile):
    credentials = getattr(request.app.state, "credentials", None)
    if credentials is None:
        return None
    identity = authenticate(credentials, request.headers.get("X-API-Key", ""))
    if identity is None:
        raise HTTPException(401, "Invalid API key")
    if profile not in identity[1][endpoint]:
        raise HTTPException(403, "Profile access denied")
    return identity[0]
