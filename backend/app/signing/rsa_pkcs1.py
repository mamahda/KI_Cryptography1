"""RSASSA-PKCS1-v1_5 + SHA-256 buatan sendiri (A1). Kontrak 3.4. STUB fase 0: isi oleh Anggota 1."""
from dataclasses import dataclass


@dataclass(frozen=True)
class RsaPublicKey:
    n: int
    e: int

    @property
    def size_bytes(self) -> int:
        raise NotImplementedError


def emsa_pkcs1_v15_encode(digest: bytes, k: int) -> bytes:
    raise NotImplementedError


def sign_digest(digest: bytes, n: int, d: int) -> bytes:
    raise NotImplementedError


def verify_digest(signature: bytes, digest: bytes, key: RsaPublicKey) -> bool:
    raise NotImplementedError


def sign_message(message: bytes, n: int, d: int) -> bytes:
    raise NotImplementedError


def verify_message(signature: bytes, message: bytes, key: RsaPublicKey) -> bool:
    raise NotImplementedError


def encode_spki(key: RsaPublicKey) -> bytes:
    raise NotImplementedError


def parse_spki(spki_der: bytes) -> RsaPublicKey:
    raise NotImplementedError


def require_user_key(key: RsaPublicKey) -> None:
    raise NotImplementedError
