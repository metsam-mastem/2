# CODEX Glossary, Standards and Source Register

## Persian–English glossary

| English | فارسی پیشنهادی | Meaning |
|---|---|---|
| AIDC | شناسایی خودکار و گردآوری داده | Automatic Identification and Data Capture |
| Barcode | بارکد / رمزینه میله‌ای | Machine-readable symbol |
| QR Code | کد پاسخ سریع | Matrix barcode symbology |
| Data Matrix | ماتریس داده | 2D matrix symbology |
| Symbology | نمادشناسی رمزینه | Rules defining symbol structure |
| Encoding | کدگذاری / بازنمایی | Converting data to a representation |
| Decoding | بازخوانی / رمزگشایی نماد | Recovering represented data |
| Encryption | رمزنگاری | Confidentiality transformation |
| Decryption | رمزگشایی رمزنگارانه | Recovering plaintext with key |
| Cipher | الگوریتم رمز | Cryptographic transformation |
| Cryptanalysis | تحلیل رمز | Study of breaking cryptographic protection |
| Hash | درهم‌ساز | Fixed-size digest |
| MAC | کد احراز اصالت پیام | Keyed integrity/authentication tag |
| Digital signature | امضای دیجیتال | Public-key authenticity/integrity |
| Steganography | نهان‌نگاری | Concealing message existence |
| Steganalysis | تحلیل نهان‌نگاری | Detecting hidden payloads |
| Watermark | واترمارک / نشان‌نهان | Embedded ownership/provenance signal |
| Holography | هولوگرافی | Wavefront recording/reconstruction |
| Scanner | اسکنر / پویشگر | Signal/image acquisition device |
| Scan | پویش / اسکن | Acquisition and interpretation |
| Error correction | تصحیح خطا | Recovering data from noise/damage |
| PUF | تابع فیزیکی غیرقابل‌تکثیر | Physical unclonable function |
| Quiet zone | حاشیه سکوت | Required clear margin around symbol |
| Quishing | فیشینگ با QR | Phishing initiated through QR code |

Persian terminology often uses “رمزگشایی” for both barcode decoding and cryptographic decryption. In CODEX, use “بازخوانی/رمزگشایی نماد” for barcode decoding and “رمزگشایی رمزنگارانه” for decryption.

## Standards and primary references

- ISO/IEC 18004:2024 — QR Code symbology: https://www.iso.org/standard/18004
- ISO/IEC 16022:2024 — Data Matrix symbology: https://www.iso.org/standard/80926.html
- GS1 barcode standards and Digital Link: https://www.gs1.org/standards/barcodes
- GS1 General Specifications: https://ref.gs1.org/standards/genspecs/
- NIST FIPS 197 — AES: https://csrc.nist.gov/pubs/fips/197/final
- NIST SP 800-38D — GCM and GMAC: https://csrc.nist.gov/pubs/sp/800/38/d/final
- NIST SP 800-57 — Key management: https://csrc.nist.gov/projects/key-management
- NIST FIPS 203 — ML-KEM: https://csrc.nist.gov/pubs/fips/203/final
- NIST FIPS 204 — ML-DSA: https://csrc.nist.gov/pubs/fips/204/final
- NIST FIPS 205 — SLH-DSA: https://csrc.nist.gov/pubs/fips/205/final
- OWASP ASVS: https://owasp.org/www-project-application-security-verification-standard/
- OWASP Cheat Sheet Series: https://cheatsheetseries.owasp.org/
- Digital Holography Foundation: https://www.digitalholography.org/

## Research literature

- Setiadi et al., “Digital image steganography survey and investigation”, Signal Processing, 2023, DOI: https://doi.org/10.1016/j.sigpro.2022.108908
- Luo et al., “A Comprehensive Survey of Digital Image Steganography and Steganalysis”, APSIPA Transactions on Signal and Information Processing, 2024.

For each additional paper capture DOI, date, authors, venue, license/access, methods, datasets, limitations and relevance. Do not treat abstracts or vendor marketing as implementation evidence.

## Source quality and provenance

Priority: normative standards and standards bodies; government security publications; peer-reviewed research/reproducible datasets; maintainer docs/source; independent evaluations; vendor docs (labeled); community discussions (leads only).

Record URL, retrieval date, version, license/access terms, checksum for downloaded artifacts, claim supported, confidence, conflicts and review date in the Knowledge Realm source schema. Do not commit full copyrighted standards or unlicensed books.

## Open research questions

- Conformance vectors and licensing for each barcode library.
- Secure offline revocation and clock-trust model for air-gapped verifiers.
- QR/Data Matrix payload profile and canonicalization choice.
- Camera/reader hardware matrix for low-cost Android and industrial use.
- PUF repeatability, environmental sensitivity and false-accept/false-reject measurement.
- Hologram/OVD optical inspection protocol, reference samples and measurable grading.
- PQC signature-size trade-offs for compact printed symbols.
- Digital Link interoperability and retail 2D transition profiles by sector.
