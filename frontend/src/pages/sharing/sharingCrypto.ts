/**
 * The single place the sharing UI reaches for browser crypto (contract section 6).
 * The implementations live in `lib/sharingKeys.ts` (RSA key backup and unwrapping)
 * and `lib/sharingData.ts` (HMAC verification and AES-CTR decryption).
 */
export { decryptWrappedKey, generateKeyBackup, unlockPrivateKey } from '@/lib/sharingKeys'
export { decryptSharedData } from '@/lib/sharingData'
