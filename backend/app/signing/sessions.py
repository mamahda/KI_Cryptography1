"""Session prepare/complete dan challenge PoP di memori proses (A3). Kontrak 3.10. STUB fase 0: isi oleh Anggota 3."""
from typing import Literal


class SigningSessionStore:
    def put(self, kind: Literal["pop", "sign"], user_id: str, payload: dict) -> str:
        raise NotImplementedError

    def take(self, kind: str, session_id: str, user_id: str) -> dict | None:
        raise NotImplementedError


store = SigningSessionStore()
