# CODEX Taxonomy and Multidimensional Technology Map

## 1. Data representation and code families

### Human-readable and machine-readable
Natural language, controlled vocabulary, serial numbers, labels, OCR text, UUID/ULID, URI/URL, EPC, GTIN, SSCC, GLN, asset IDs and device IDs. Binary/text representations include ASCII, UTF-8, UTF-16, Base64, Base32, hexadecimal and percent-encoding. These are representations, not encryption.

### Linear (1D) symbologies
UPC-A/UPC-E, EAN-8/EAN-13, Code 39, Code 93, Code 128, GS1-128, ITF-14, Codabar, MSI and GS1 DataBar. Readers may use laser line scanners or image-based capture. Practical limits include orientation, quiet zones, print contrast, module width and damage.

### Two-dimensional symbologies
- Matrix: QR Code, Micro QR, rMQR, Data Matrix (ECC 200), Aztec, MaxiCode, Han Xin.
- Stacked/row: PDF417, MicroPDF417, GS1 Composite.
- Specialized: DotCode, postal and direct-part-marking variants.

Separate symbol specification, payload syntax, application profile and issuer registry. GS1 Digital Link is a URI syntax and ecosystem, not a new optical symbology.

### Beyond conventional barcodes
Color-channel codes, multi-spectral/infrared/UV marks, invisible fluorescent inks, microtext, nanostructured features, geometric/texture fingerprints, physical unclonable functions (PUFs), diffraction gratings and optically variable devices. 3D identifiers may use spatial geometry, depth maps, point clouds, structured-light patterns, object surface signatures or volumetric marks; “3D barcode” is not one universal standard.

## 2. Cryptographic and trust primitives

- Historical substitution/transposition ciphers: educational only.
- Symmetric encryption: AES; authenticated modes such as AES-GCM. ChaCha20-Poly1305 is another deployed AEAD construction.
- Asymmetric cryptography: RSA and elliptic-curve systems; use vetted protocols and libraries.
- Hash/XOF: SHA-2, SHA-3, SHAKE. Password hashing needs dedicated password KDFs such as Argon2id, scrypt or policy-approved PBKDF2.
- MAC: HMAC and CMAC.
- Digital signatures: EdDSA/ECDSA/RSA-PSS and post-quantum ML-DSA / SLH-DSA where appropriate.
- Key establishment: DH/ECDH and post-quantum ML-KEM; hybrid transition may be appropriate.
- Key derivation: HKDF and approved KDFs.
- Certificates, PKI, trust stores, timestamping, transparency logs, revocation lists and hardware-backed key storage.

Do not confuse encryption, encoding, hashing, signing, authentication, authorization and key exchange.

## 3. Steganography, watermarking and media provenance

Spatial-domain image embedding (including LSB families); transform-domain approaches (DCT/DWT); adaptive and learned methods; audio, video, text, network-protocol and file-format steganography. Steganalysis includes statistical features, residual analysis, ML classifiers and forensic comparison. Watermarks may be visible/invisible, robust/fragile/semi-fragile, and serve ownership, tamper localization or monitoring. A watermark can be removed or copied; a signature can authenticate a false statement.

## 4. Holography and optical security

Analog embossed, reflection, transmission, rainbow and volume holograms; computer-generated holograms; digital holographic microscopy; diffractive optical elements; kinegrams; optically variable devices; interference patterns; micro/nanostructures and laser engraving. Inspection modalities include controlled-angle white light, polarized light, UV/IR excitation, microscopy and spectral imaging. A visual effect is not a registered security feature until it has measurable acceptance criteria.

## 5. Scanning and sensing

### Phone camera
CMOS sensor, lens, autofocus, exposure, rolling shutter, ISP, flash/torch, focus distance, motion blur, glare and perspective all affect decode. Pipeline: permission → capture → quality gate → ROI detection → geometric normalization → decode → parse → verify → safe presentation. Offline use requires local decoders, trust material and policy; revocation freshness must be disclosed.

### Dedicated readers
Laser line scanner; CCD/linear imager; 2D area imager; fixed-mount industrial reader; handheld rugged scanner; omnidirectional POS scanner; DPM-capable reader. Document/flatbed, sheet-fed, film and 3D scanners are different device classes.

### 3D and advanced acquisition
Stereo vision, structured light, time-of-flight, LiDAR, photogrammetry, confocal and digital holographic microscopy. Evaluate calibration, depth error, working distance, field of view, surface reflectivity, ambient light, eye safety and repeatability.

## 6. Processing pipeline and algorithms

1. Capture and metadata collection.
2. Exposure/white-balance normalization; justified denoising/deblurring.
3. Binarization: global/adaptive thresholding and local contrast enhancement.
4. Detection: finder-pattern search, contours/features, morphology and geometric priors.
5. Localization and rectification: homography, perspective transform and lens-distortion correction.
6. Sampling and decoding: symbology-specific state machine, module estimation and codeword recovery.
7. Error correction: e.g. Reed–Solomon in QR/Data Matrix families; not tamper detection.
8. Payload parsing: strict grammar, bounds, canonicalization and schema validation.
9. Trust verification: signature/MAC, issuer, audience, expiry, revocation and policy.
10. Safe action: render inert text first; require user confirmation for external navigation or sensitive action.
11. Evidence/audit: timestamp, decoder version, quality score and decision reason; minimize personal data.

## 7. Classification axes

Index every technology by: physical/digital; visible/invisible; 1D/2D/3D/volumetric; static/dynamic; public/private; readable/opaque; human/machine-readable; optical/RF/contact/electrical/acoustic; identity/locator/credential/transaction/provenance/anti-counterfeit; offline/online/hybrid; fixed/mobile/industrial; destructive/non-destructive; passive/active; error-correcting/authenticated/unauthenticated; open/proprietary; license/patent status; risk, privacy impact, maturity, cost and environmental tolerance.

## 8. Neighboring and higher-level fields

AIDC, information theory, coding theory, digital communications, computer vision, computational imaging, optics/photonics, materials science, printing engineering, signal processing, cryptography, cybersecurity, digital identity, PKI, supply-chain traceability, anti-counterfeit science, digital forensics, HCI, accessibility, privacy engineering and safety engineering.
