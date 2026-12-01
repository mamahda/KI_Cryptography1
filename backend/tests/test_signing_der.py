import pytest

from app.signing.der import boolean, encode_length, integer, tlv


@pytest.mark.parametrize(
    ("length", "expected"),
    [
        (0, "00"),
        (127, "7f"),
        (128, "81 80"),
        (255, "81 ff"),
        (256, "82 01 00"),
        (65535, "82 ff ff"),
        (65536, "83 01 00 00"),
        (16777215, "83 ff ff ff"),
        (16777216, "84 01 00 00 00"),
        (0xFFFFFFFF, "84 ff ff ff ff"),
    ],
)
def test_encode_length_uses_shortest_der_encoding(length: int, expected: str) -> None:
    assert encode_length(length) == bytes.fromhex(expected)


@pytest.mark.parametrize("length", [-1, 0x100000000])
def test_encode_length_rejects_lengths_outside_contract(length: int) -> None:
    with pytest.raises(ValueError):
        encode_length(length)


@pytest.mark.parametrize(
    ("tag", "content", "expected_header"),
    [
        (0x05, b"", "05 00"),
        (0x04, b"\x00\xff", "04 02"),
        (0x04, b"x" * 127, "04 7f"),
        (0x04, b"x" * 128, "04 81 80"),
    ],
)
def test_tlv_combines_tag_length_and_content(
    tag: int, content: bytes, expected_header: str
) -> None:
    assert tlv(tag, content) == bytes.fromhex(expected_header) + content


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (0, bytes.fromhex("02 01 00")),
        (127, bytes.fromhex("02 01 7f")),
        (128, bytes.fromhex("02 02 00 80")),
        (256, bytes.fromhex("02 02 01 00")),
        (2**2048, bytes.fromhex("02 82 01 01 01") + b"\x00" * 256),
    ],
)
def test_integer_uses_minimal_positive_der_encoding(value: int, expected: bytes) -> None:
    assert integer(value) == expected


def test_integer_rejects_negative_values() -> None:
    with pytest.raises(ValueError):
        integer(-1)


@pytest.mark.parametrize(("value", "expected"), [(True, "01 01 ff"), (False, "01 01 00")])
def test_boolean_uses_canonical_der_encoding(value: bool, expected: str) -> None:
    assert boolean(value) == bytes.fromhex(expected)
