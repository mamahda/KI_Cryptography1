// STUB fase 0: diimplementasikan Anggota 1 sesuai Bagian 3.4.
// Dilarang memakai crypto.subtle.sign/verify di file ini.

function notImplemented(): never {
  throw new Error('not implemented')
}

export const SHA256_DIGESTINFO_PREFIX: Uint8Array = new Uint8Array([
  0x30, 0x31, 0x30, 0x0d, 0x06, 0x09, 0x60, 0x86, 0x48, 0x01, 0x65, 0x03, 0x04, 0x02, 0x01, 0x05,
  0x00, 0x04, 0x20,
])

export function base64UrlToBytes(_value: string): Uint8Array {
  return notImplemented()
}

export function bytesToBigInt(_bytes: Uint8Array): bigint {
  return notImplemented()
}

export function bigIntToBytes(_value: bigint, _length: number): Uint8Array {
  return notImplemented()
}

export function modPow(_base: bigint, _exponent: bigint, _modulus: bigint): bigint {
  return notImplemented()
}

export function emsaPkcs1V15Encode(_digest: Uint8Array, _k: number): Uint8Array {
  return notImplemented()
}

export function signDigest(_digest: Uint8Array, _privateJwk: JsonWebKey): Uint8Array {
  return notImplemented()
}

export function verifyDigest(
  _signature: Uint8Array,
  _digest: Uint8Array,
  _publicJwk: Pick<JsonWebKey, 'n' | 'e'>,
): boolean {
  return notImplemented()
}

export async function signMessage(_message: Uint8Array, _privateJwk: JsonWebKey): Promise<Uint8Array> {
  return notImplemented()
}
