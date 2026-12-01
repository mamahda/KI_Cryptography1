"""Helper test bersama Assignment 3 (fase 0). Dipakai test A1, A2, dan A3."""
import io

from Crypto.PublicKey import RSA
from pypdf import PdfWriter
from pypdf.generic import DecodedStreamObject, DictionaryObject, NameObject


def make_pdf(pages: int = 1, text: str | None = None) -> bytes:
    """PDF A4 kosong di memori; `text` (ASCII) ditulis di halaman pertama."""
    writer = PdfWriter()
    for _ in range(pages):
        writer.add_blank_page(595, 842)
    if text is not None:
        page = writer.pages[0]
        font = DictionaryObject({
            NameObject("/Type"): NameObject("/Font"),
            NameObject("/Subtype"): NameObject("/Type1"),
            NameObject("/BaseFont"): NameObject("/Helvetica"),
        })
        page[NameObject("/Resources")] = DictionaryObject({
            NameObject("/Font"): DictionaryObject({NameObject("/F1"): writer._add_object(font)}),
        })
        escaped = text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
        stream = DecodedStreamObject()
        stream.set_data(f"BT /F1 12 Tf 72 770 Td ({escaped}) Tj ET".encode("ascii"))
        page[NameObject("/Contents")] = writer._add_object(stream)
    buf = io.BytesIO()
    writer.write(buf)
    return buf.getvalue()


def make_user_key() -> tuple[int, int, bytes]:
    """Key RSA-2048 khusus test: (n, d, spki_der)."""
    key = RSA.generate(2048)
    return key.n, key.d, key.publickey().export_key(format="DER")
