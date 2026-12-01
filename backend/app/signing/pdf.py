"""Placeholder tanda tangan, ByteRange, dan ekstraksi CMS di PDF (A2). Kontrak 3.7. STUB fase 0: isi oleh Anggota 2."""
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class PreparedPdf:
    data: bytes                               # PDF lengkap dengan placeholder, ByteRange sudah di-patch
    byte_range: tuple[int, int, int, int]     # (0, a, b, len(data) - b)
    contents_offset: int                      # indeks '<' slot /Contents  (= a)
    original_length: int                      # panjang PDF asli (prefix yang dipertahankan)


def prepare_signature_placeholder(pdf_bytes: bytes, *, signer_name: str,
                                  signing_time: datetime) -> PreparedPdf:
    raise NotImplementedError


def byte_range_digest(data: bytes, byte_range: tuple[int, int, int, int]) -> bytes:
    raise NotImplementedError


def embed_cms(prepared: PreparedPdf, cms_der: bytes) -> bytes:
    raise NotImplementedError


@dataclass(frozen=True)
class ExtractedSignature:
    field_name: str
    sub_filter: str
    byte_range: tuple[int, int, int, int]
    cms_der: bytes                            # sudah dipotong sesuai panjang TLV DER (der.parse_prefix)


def extract_signatures(pdf_bytes: bytes) -> list[ExtractedSignature]:
    raise NotImplementedError
