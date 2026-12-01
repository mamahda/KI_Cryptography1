// STUB fase 0: diimplementasikan Anggota 4 sesuai Bagian 3.13 (pola sharing.ts).
import type {
  RegisterSigningKeyBody,
  SignatureStatus,
  SignCompleteBody,
  SignCompleteResponse,
  SigningCertificate,
  SigningChallenge,
  SigningKeyResponse,
  SignPrepareResponse,
} from './signingTypes'

function notImplemented(): never {
  throw new Error('not implemented')
}

export const signingApi = {
  getMyKey(_signal?: AbortSignal): Promise<SigningKeyResponse> {
    return notImplemented()
  },
  createChallenge(): Promise<SigningChallenge> {
    return notImplemented()
  },
  registerKey(_body: RegisterSigningKeyBody): Promise<SigningCertificate> {
    return notImplemented()
  },
  revokeKey(): Promise<void> {
    return notImplemented()
  },
  prepareProposalSign(): Promise<SignPrepareResponse> {
    return notImplemented()
  },
  completeProposalSign(_body: SignCompleteBody): Promise<SignCompleteResponse> {
    return notImplemented()
  },
  getItemSignature(_itemId: string, _signal?: AbortSignal): Promise<SignatureStatus> {
    return notImplemented()
  },
  verifyPdf(_file: File): Promise<SignatureStatus> {
    return notImplemented()
  },
}
