"""Encoder dan parser DER buatan sendiri (A1). Kontrak 3.3. STUB fase 0: isi oleh Anggota 1."""
from dataclasses import dataclass
from datetime import datetime


def encode_length(n: int) -> bytes:
    if not 0 <= n <= 0xFFFFFFFF:
        raise ValueError("Panjang DER harus antara 0 dan 4294967295")
    if n < 128:
        return bytes([n])

    byte_count = (n.bit_length() + 7) // 8
    return bytes([0x80 | byte_count]) + n.to_bytes(byte_count, "big")


def tlv(tag: int, content: bytes) -> bytes:
    return bytes([tag]) + encode_length(len(content)) + content


def integer(value: int) -> bytes:
    if value < 0:
        raise ValueError("DER INTEGER harus bernilai nonnegatif")

    byte_count = max(1, (value.bit_length() + 7) // 8)
    content = value.to_bytes(byte_count, "big")
    if content[0] & 0x80:
        content = b"\x00" + content
    return tlv(0x02, content)


def boolean(value: bool) -> bytes:
    return tlv(0x01, b"\xff" if value else b"\x00")


def null() -> bytes:
    raise NotImplementedError


def oid(dotted: str) -> bytes:
    raise NotImplementedError


def octet_string(data: bytes) -> bytes:
    raise NotImplementedError


def bit_string(data: bytes, unused_bits: int = 0) -> bytes:
    raise NotImplementedError


def utf8_string(s: str) -> bytes:
    raise NotImplementedError


def printable_string(s: str) -> bytes:
    raise NotImplementedError


def utc_time(dt: datetime) -> bytes:
    raise NotImplementedError


def sequence(*items: bytes) -> bytes:
    raise NotImplementedError


def set_of(*items: bytes) -> bytes:
    raise NotImplementedError


def explicit(n: int, inner: bytes) -> bytes:
    raise NotImplementedError


def implicit_constructed(n: int, content: bytes) -> bytes:
    raise NotImplementedError


def implicit_primitive(n: int, content: bytes) -> bytes:
    raise NotImplementedError


@dataclass(frozen=True)
class Node:
    tag: int          # byte tag (mis. 0x30)
    offset: int       # posisi awal TLV di buffer induk
    header_len: int
    length: int       # panjang isi
    raw: bytes        # seluruh TLV (header + isi)

    @property
    def content(self) -> bytes:
        raise NotImplementedError

    @property
    def constructed(self) -> bool:
        raise NotImplementedError

    def children(self) -> list["Node"]:
        raise NotImplementedError


def parse(data: bytes) -> Node:
    raise NotImplementedError


def parse_prefix(data: bytes) -> Node:
    raise NotImplementedError


def parse_all(content: bytes) -> list[Node]:
    raise NotImplementedError


def read_integer(node: Node) -> int:
    raise NotImplementedError


def read_boolean(node: Node) -> bool:
    raise NotImplementedError


def read_oid(node: Node) -> str:
    raise NotImplementedError


def read_octet_string(node: Node) -> bytes:
    raise NotImplementedError


def read_bit_string(node: Node) -> tuple[int, bytes]:
    raise NotImplementedError


def read_string(node: Node) -> str:
    raise NotImplementedError


def read_time(node: Node) -> datetime:
    raise NotImplementedError


def expect(node: Node, tag: int) -> Node:
    raise NotImplementedError
