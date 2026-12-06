# Auth Security Audit

- **Date/Time:** 2026-12-05 21:00 EST
- **Checks Performed:**
  1. Inspected `User` record (`gardener@example.com`) in `flask shell` (`instance/dev.db`) to verify password storage.
  2. Tested `POST /auth/login` with invalid passwords (`totally-wrong-password`, `totally-wrong-password2`) via `curl`.
- **Key Results:**
  - `password_hash` stores a salted one-way `scrypt` hash (`scrypt:32768:8:1$...`), never plaintext.
  - Both wrong-password login attempts independently returned `401 UNAUTHORIZED` with `{"error": "Invalid credentials"}` and no token issued.
