"""Sertifikat X.509 v3 dan CA panitia (A1). Kontrak 3.5. STUB fase 0: isi oleh Anggota 1."""
from dataclasses import dataclass
from datetime import datetime, timedelta

from app.signing.rsa_pkcs1 import RsaPublicKey


@dataclass(frozen=True)
class Certificate:
    der: bytes
    tbs_der: bytes
    serial: int
    issuer_der: bytes          # DER Name issuer (dipakai CMS IssuerAndSerialNumber)
    subject_der: bytes
    subject: dict[str, str]    # {"C":..., "O":..., "CN":..., "serialNumber":...}
    not_before: datetime
    not_after: datetime
    spki_der: bytes
    public_key: RsaPublicKey
    is_ca: bool
    key_usage: bytes           # isi data BIT STRING keyUsage (mis. b"\xc0")
    signature: bytes

    @property
    def serial_hex(self) -> str:
        raise NotImplementedError


def build_name(*, common_name: str, organization: str, user_id: str | None = None) -> bytes:
    raise NotImplementedError


def issue_certificate(*, subject_name_der: bytes, subject_spki_der: bytes, is_ca: bool,
                      issuer_name_der: bytes, issuer_spki_der: bytes,
                      issuer_n: int, issuer_d: int, now: datetime, validity: timedelta) -> bytes:
    raise NotImplementedError


def generate_ca(now: datetime) -> tuple[bytes, bytes]:
    raise NotImplementedError


def load_private_numbers(pkcs8_der: bytes) -> tuple[int, int]:
    raise NotImplementedError


def parse_certificate(der: bytes) -> Certificate:
    raise NotImplementedError


def verify_certificate(cert: Certificate, issuer: Certificate, at: datetime) -> None:
    raise NotImplementedError
