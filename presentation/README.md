# Huffman Studio — Project Presentation (PowerPoint)

**Project:** Huffman Studio — Text Compression & Archive System  
**Presentation File:** `Huffman-Studio-Project-Presentation.pptx`  
**Location:** `/Users/heemanshusingh/Huffman-Studio/presentation/`  
**Aspect Ratio:** 16:9 Widescreen (`13.333"` × `7.5"`)  
**Slide Count:** Exactly 18 Slides  
**Visual Style:** Premium SaaS + Dark Developer Tool (Emerald `#10B981` & Cyan `#06B6D4` on Slate `#0B0F19`)  
**Author / Presenter:** Heemanshu Singh  
**Course:** 25CSE0202 — Programming in Java / Advanced Algorithms (Chitkara University)

---

## 1. Overview & Structure

The presentation contains **18 comprehensive slides** engineered specifically for academic evaluation, viva examination, and technical project defense:

| Slide # | Slide Title | Category | Visuals & Screenshots Included |
| :---: | :--- | :--- | :--- |
| **01** | **HUFFMAN STUDIO** | Title Slide | Architectural badges, course details, presenter info |
| **02** | **Introduction to Data Compression** | Foundational Concepts | Worked example: 78.8% raw bit savings card |
| **03** | **Problem Statement & Industry Gaps** | Problem Context | 4-card matrix: bloat, toy simulations, portability, integrity |
| **04** | **Core Project Objectives** | System Goals | 6 core engineering goals & scope boundaries |
| **05** | **Technology Stack & Ecosystem** | Technology Stack | 4 columns: Backend (Java 21), Frontend (React 18), Visuals, QA |
| **06** | **Full-Stack System Architecture** | System Architecture | Clean Layered Architecture: Client → REST → Services → Core |
| **07** | **How Huffman Coding Works** | Algorithm Theory | Greedy choice, WEPL optimality, prefix-free, Shannon entropy |
| **08** | **Compression & Decompression Workflow** | Execution Pipeline | 7-step compression flow vs. 5-step decompression flow |
| **09** | **The .huf Binary Container Specification** | Binary Specification | 29-byte header table, preorder tree, container overhead |
| **10** | **Application Dashboard & System Status** | Live Application UI | **Real Screenshot:** `01_dashboard.png` (Live health & metrics) |
| **11** | **Text & File Compression Engine** | Core Workflow | **Dual Screenshots:** `05_compressor_input.png` + `06_compression_result.png` |
| **12** | **Archive Decompression & CRC-32 Integrity**| Core Workflow | **Dual Screenshots:** `07_decompressor_input.png` + `08_decompression_result.png` |
| **13** | **Interactive Huffman Tree Visualizer** | Visual Diagnostics | **Real Screenshot:** `03_tree_visualizer.png` (Hierarchical SVG tree) |
| **14** | **How It Works & Character Inspector** | Analytics & Education | **Dual Screenshots:** `02_how_it_works.png` + `04_character_inspector.png` |
| **15** | **Testing & Verification Strategy** | Quality Assurance | 188 automated JUnit 5 tests, corruption defense, MockMvc |
| **16** | **Key Technical Challenges & Solutions** | Engineering Defense | Unicode code points, deterministic min-heap, padding bits, atomic I/O |
| **17** | **Future Enhancements & Roadmap** | Project Roadmap | Multi-algorithm benchmark, adaptive Huffman, WebAssembly, cloud |
| **18** | **Conclusion & Technical Defense** | Summary & Defense | Key takeaways, achievements, repository link & Q&A opening |

---

## 2. Real Screenshots & Assets

All screenshots are authentic, high-resolution desktop captures (`1600 × 913` pixels, 16:9 ratio) captured from the live application running on:
- **Frontend:** `http://localhost:5173` (Vite 5.4 + React 18 SPA)
- **Backend:** `http://localhost:8080` (Java 21 Spring Boot 3.3.5)

### Captured Asset Inventory (`presentation/assets/`):
1. `01_dashboard.png`: Operational dashboard with real-time health indicator (`UP`), version `1.0.0`, session stats, and quick links.
2. `02_how_it_works.png`: Educational walkthrough explaining the 7 discrete phases of the algorithm with production Java code snippets.
3. `03_tree_visualizer.png`: Interactive SVG binary tree rendering showing internal nodes (weights), leaf symbols, and labeled branch paths (`0` left, `1` right).
4. `04_character_inspector.png`: Quantitative code table (Hex code point, frequency, binary prefix code, bit length) and Recharts frequency distribution bar chart.
5. `05_compressor_input.png`: File dropzone showing staged text document (`compression_showcase.txt`, 10.18 KB) ready for compression.
6. `06_compression_result.png`: Completed compression results panel showing archive size (6.89 KB), 32.3% net storage savings, and instant `.huf` download.
7. `07_decompressor_input.png`: Archive dropzone with `.huf` binary archive staged for decompression.
8. `08_decompression_result.png`: Restored text preview panel featuring the green `CRC-32 Verified` badge and copy/download controls.

---

## 3. How Screenshots Were Captured

Screenshots were captured programmatically via the **Chrome DevTools Protocol (CDP)**:
1. Headless Google Chrome was launched with `--remote-debugging-port=9222` and `--window-size=1600,1000`.
2. A Node.js automation script (`presentation/capture_all_screenshots.mjs`) connected to Chrome via native WebSockets.
3. The script navigated through each route, injected realistic sample datasets, programmatically selected files via `DOM.setFileInputFiles`, executed genuine compression and decompression operations via the running Java REST backend, waited for UI animations and charts to render, and captured uncompressed PNG bitmaps directly from Chrome's compositor.

---

## 4. Presenter Notes & Viva Defense Guide

Every slide in `Huffman-Studio-Project-Presentation.pptx` contains **detailed speaker notes** accessible in PowerPoint's *Presenter View* or *Notes Pane*.

### Key Technical Talking Points for the Presenter:
- **Bit-Level Packing:** Be sure to emphasize that Huffman Studio does **not** write string representations like `"0101"` to disk; it uses custom `BitWriter` and `BitReader` classes to pack 8 bits into each physical byte.
- **29-Byte Header:** Point out that `.huf` archives are self-contained. The 29-byte fixed header stores `originalCodePointCount` and `meaningfulEncodedBitCount` to completely eliminate terminal padding ambiguity.
- **Preorder DFS Tree Serialization:** Explain that the tree is serialized in preorder format (`0x01` + 4-byte Unicode code point for leaves, `0x00` for internal nodes), requiring only ~5 bytes per distinct character and zero frequency counts.
- **Container Overhead:** Be transparent that for tiny files under ~200 bytes, container metadata creates overhead; for files above ~1 KB, net savings reach 30% to 75%.
- **Lossless Integrity:** Explain that every decompression recomputes an IEEE 802.3 CRC-32 checksum and compares it against the header value to guarantee byte-for-byte fidelity.
