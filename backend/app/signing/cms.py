"""CMS SignedData detached (A2). Kontrak 3.6. STUB fase 0: isi oleh Anggota 2."""
from dataclasses import dataclass
from datetime import datetime


def build_signed_attrs(content_digest: bytes, signing_time: datetime) -> bytes:
    raise NotImplementedError


def build_content_info(*, signed_attrs_set: bytes, signature: bytes,
                       signer_cert_der: bytes, ca_cert_der: bytes) -> bytes:
    raise NotImplementedError


@dataclass(frozen=True)
class ParsedCms:
    signed_attrs_set: bytes       # sudah dikembalikan ke tag 0x31 (siap di-hash)
    content_type_oid: str
    message_digest: bytes
    signing_time: datetime | None
    digest_algorithm_oid: str
    signature_algorithm_oid: str
    signature: bytes
    signer_issuer_der: bytes
    signer_serial: int
    certificates: list[bytes]


def parse_content_info(der: bytes) -> ParsedCms:
    raise NotImplementedError
