# Huffman Studio — Testing & Quality Assurance Guide

This guide details the complete testing strategy, test suites, and verification procedures for the **Huffman Studio** project.

---

## 1. Overview & Test Metrics

- **Test Framework**: JUnit 5 (Jupiter), AssertJ, Spring Boot Test (`MockMvc`)
- **Total Test Suites**: 18 test classes
- **Total Automated Tests**: 188 tests passing ($100\%$ pass rate, 0 failures, 0 errors)
- **Scope**: Core algorithmic unit tests, bitstream I/O tests, binary archive round-trips, security/corruption defense, and RESTful API integration.

---

## 2. Test Suite Taxonomy

### 2.1 Algorithmic Core Unit Tests (`com.huffmanstudio.algorithm`)
- **`FrequencyCounterTest`**:
  - Validates frequency map construction across standard ASCII, spaces, newlines, and tabs.
  - Verifies multi-byte Unicode handling (Hindi Devanagari, Chinese, Arabic, emojis) via `String.codePoints()`.
  - Asserts empty string edge case returns an empty immutable map.
- **`HuffmanTreeBuilderTest`**:
  - Verifies greedy Min-Heap `PriorityQueue` mechanics and pairwise merging.
  - Asserts deterministic tie-breaking: identical frequencies order by lowest code point to prevent cross-JVM divergence.
  - Tests single-symbol inputs (e.g. repeated `'A'`) to ensure proper internal node root creation.
- **`HuffmanCodeGeneratorTest`**:
  - Validates the **Prefix-Free Property**: asserts that no generated code is a prefix of another code.
  - Verifies canonical code generation across shallow and deeply skewed trees.
- **`HuffmanEncoderTest` & `HuffmanDecoderTest`**:
  - Verifies encoding into binary strings and inverse tree-walk decoding.

### 2.2 Bitstream & Container I/O Tests (`com.huffmanstudio.archive`)
- **`BitWriterReaderTest`**:
  - Tests true bit-level packing: verifies packing bits into `ByteArrayOutputStream`.
  - Asserts byte boundary crossing (writing 1 to 64 bits across arbitrary byte alignments).
  - Verifies `BitReader` correctly skips terminal zero-padding bits.
- **`HuffmanArchiveRoundTripTest`**:
  - In-memory round-trip tests encoding text into raw `.huf` bytes and decompressing without original frequency tables.
  - Parameterized tests across 12 short string patterns.
  - Large text tests: repeated paragraphs and 5,000+ character documents.
  - Multilingual verification: Hindi, Chinese, Arabic, Japanese, Greek, Cyrillic, and emojis.
- **`HuffmanArchiveFileOpsTest` & `HuffmanArchivePersistenceTest`**:
  - Asserts atomic file creation via `Files.createTempFile()` and `StandardCopyOption.ATOMIC_MOVE`.
  - Confirms temporary file cleanup on exceptions.
- **`HuffmanArchiveCorruptionTest`**:
  - Rejects invalid magic signature (not `HUFN`).
  - Rejects unsupported container versions (not `0x01`).
  - Rejects truncated headers, corrupt tree node counts, and code points outside Unicode range.
  - Verifies that single-bit flips in the payload trigger `CorruptedArchiveException` via CRC-32 verification.

### 2.3 Spring Boot REST API Integration Tests (`com.huffmanstudio.controller`)
- **`CompressionControllerTest`**:
  - Tests `POST /api/compress` via MockMvc.
  - Verifies `200 OK`, `application/octet-stream` content type, and sanitized `Content-Disposition: attachment; filename="sample.huf"`.
  - Asserts presence and accuracy of `X-Original-Bytes`, `X-Archive-Bytes`, `X-Compression-Ratio`, and `X-Bytes-Saved` headers.
  - Asserts `400 Bad Request` on non-`.txt` files, empty filenames, or missing parts.
  - Asserts `422 Unprocessable Entity` on invalid UTF-8 byte sequences.
- **`DecompressionControllerTest`**:
  - Tests `POST /api/decompress` with multipart `.huf` archives.
  - Verifies restoration of exact plain text and statistics headers.
- **`AnalysisControllerTest`**:
  - Tests `POST /api/analyze` for JSON and multipart payloads, asserting correct `TreeNodeDto` emission.
- **`HealthControllerTest`**:
  - Tests `GET /api/health` returning operational status `UP`.

---

## 3. Running Automated Tests

### Run All 188 Tests
```bash
cd backend
./mvnw clean test
```

### Run Specific Test Suites
```bash
# Run in-memory round-trip tests
./mvnw test -Dtest=HuffmanArchiveRoundTripTest

# Run corruption and security tests
./mvnw test -Dtest=HuffmanArchiveCorruptionTest

# Run REST API MockMvc integration tests
./mvnw test -Dtest=CompressionControllerTest,DecompressionControllerTest
```

### Frontend TypeScript Verification
```bash
cd frontend
npm run build
```
*(Ensures zero TypeScript errors and clean bundle output).*
