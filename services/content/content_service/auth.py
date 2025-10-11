"""Verifies a user's Supabase access token (JWT) on download routes.

Signature keys come from the project's JWKS (asymmetric ES256/RS256 keys). Projects still on the
legacy shared secret (HS256) can set SUPABASE_JWT_SECRET instead. Any failure is a 401.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import jwt
from jwt import PyJWKClient

ASYMMETRIC = ["ES256", "RS256", "EdDSA"]


class Unauthorized(Exception):
    pass


@dataclass(frozen=True)
class User:
    id: str
    role: str


class TokenVerifier:
    def __init__(self, supabase_url: str, jwt_secret: str = "", jwks_client: Any | None = None) -> None:
        self.issuer = supabase_url.rstrip("/") + "/auth/v1"
        self.secret = jwt_secret
        self.jwks = jwks_client or PyJWKClient(self.issuer + "/.well-known/jwks.json", cache_keys=True, lifespan=600)

    def verify(self, token: str) -> User:
        try:
            alg = jwt.get_unverified_header(token).get("alg")
            if alg == "HS256":
                if not self.secret:
                    raise Unauthorized("HS256 token but no SUPABASE_JWT_SECRET configured")
                key: Any = self.secret
                algorithms = ["HS256"]
            elif alg in ASYMMETRIC:
                key = self.jwks.get_signing_key_from_jwt(token).key
                algorithms = [alg]
            else:
                raise Unauthorized(f"unsupported algorithm {alg}")
            claims = jwt.decode(token, key, algorithms=algorithms, audience="authenticated",
                                options={"require": ["exp", "sub", "aud"]}, leeway=10)
        except Unauthorized:
            raise
        except Exception as exc:
            raise Unauthorized(type(exc).__name__) from exc
        if claims.get("role") != "authenticated":
            raise Unauthorized("not a signed-in user token")
        iss = claims.get("iss")
        if iss and iss.rstrip("/") != self.issuer:
            raise Unauthorized("wrong issuer")
        return User(id=str(claims["sub"]), role=str(claims["role"]))
