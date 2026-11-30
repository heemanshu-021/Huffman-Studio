# Contributing to Huffman Studio

Thank you for your interest in contributing to **Huffman Studio**! This project is an enterprise-grade academic text compression and binary archive suite developed collaboratively.

To maintain code quality, deterministic algorithm execution, and clean architecture, please follow these guidelines when submitting contributions.

---

## 1. Code of Conduct & Contribution Philosophy

- **Lossless Fidelity**: Any algorithmic changes must guarantee $100\%$ byte-for-byte fidelity upon decompression across all Unicode characters, including edge cases.
- **Pure Java Core**: The core compression engine (`com.huffmanstudio.algorithm` and `com.huffmanstudio.archive`) must remain framework-agnostic with zero external compression libraries.
- **Type Safety**: Frontend code in React 18 and TypeScript must maintain strict type contracts mirroring backend DTOs with zero compile errors (`npm run build`).

---

## 2. Development Workflow & Branching

1. **Fork or Branch**:
   - Create a feature branch from `main`:
     ```bash
     git checkout -b feature/your-feature-name
     ```
   - For documentation updates:
     ```bash
     git checkout -b docs/your-doc-topic
     ```

2. **Commit Message Conventions**:
   We follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:
   - `feat(...)`: New feature or user-facing capability
   - `fix(...)`: Bug fix or patch
   - `docs(...)`: Documentation, guides, or README updates
   - `test(...)`: Adding or refactoring unit/integration tests
   - `refactor(...)`: Code refactoring without behavioral changes
   - `chore(...)`: Tooling, build config, or dependency maintenance

---

## 3. Local Setup & Building

### Backend (Java 21 + Spring Boot 3.3.5)
```bash
cd backend

# Compile and run test suite (188 tests)
./mvnw clean test

# Run application locally on port 8080
./mvnw spring-boot:run
```

### Frontend (React 18 + TypeScript + Vite)
```bash
cd frontend

# Install dependencies
npm install

# Type-check and build production bundle
npm run build

# Start local Vite development server on port 5173
npm run dev
```

---

## 4. Code Standards & Best Practices

- **Java**:
  - Follow standard Java code conventions (4-space indentation, clear Javadoc on public methods).
  - Use Java 21 features idiomatic to modern Java (Records, Pattern Matching, Stream API).
  - Use `StringBuilder` for single-threaded string assembly; never use `StringBuffer` in performance-critical algorithm paths.
  - Handle Unicode using `String.codePoints()` rather than 16-bit `char` to support multi-byte surrogate pairs.

- **TypeScript / React**:
  - 2-space indentation, semicolons, and single quotes.
  - Functional components with React hooks.
  - Centralize REST API calls in `services/`; components should never call `fetch()` directly.
  - Maintain the dark developer-tool design system using Tailwind CSS utilities.

---

## 5. Pull Request Checklist

Before submitting a pull request, ensure:
- [ ] All 188 backend JUnit tests pass cleanly: `./mvnw clean test`.
- [ ] Frontend builds with 0 TypeScript errors: `npm run build`.
- [ ] Documentation is updated if modifying REST API endpoints or container specs.
- [ ] Commit history is clean and descriptive.
