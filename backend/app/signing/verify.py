"""Verifikasi tanda tangan PDF (A2). Kontrak 3.8. STUB fase 0: isi oleh Anggota 2."""
from dataclasses import dataclass
from datetime import datetime
from typing import Literal

Status = Literal["valid", "unsigned", "malformed", "digest_mismatch",
                 "invalid_signature", "untrusted_certificate", "modified_after_signing"]


@dataclass(frozen=True)
class VerificationResult:
    status: Status
    message: str                       # bahasa Indonesia, lihat tabel 3.8
    signer_name: str | None            # CN sertifikat
    signer_user_id: str | None         # atribut serialNumber
    certificate_serial_hex: str | None
    signing_time: datetime | None
    byte_range: tuple[int, int, int, int] | None
    covers_whole_document: bool


def verify_pdf(pdf_bytes: bytes, *, ca_cert_der: bytes, now: datetime) -> VerificationResult:
    raise NotImplementedError
