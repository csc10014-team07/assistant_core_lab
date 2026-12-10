# Lab 9 — Homework H2: Reading Reflection

**Reading:** Docker *Get started* (first two parts); GitHub Actions *Quickstart*; The Twelve-Factor App (*V. Build, release, run* & *X. Dev/prod parity*)

**Two-sentence reflection:**
Our project follows **Factor X (Dev/prod parity)** by separating environment-specific configuration and secrets (`LLM_PROVIDER`, `DATABASE_URL`, `API_ADMIN_KEY`, `SESSION_SALT`) into `.env` loaded via `load_settings()` in `src/assistant_core/config.py` rather than hardcoding them in application code, while pinning dependencies in `requirements.txt`. Combined with Lab 9's containerized setup (`Dockerfile` and `compose.yaml`), the exact same packaged image runs across local development, GitHub Actions CI, and staging or production, with only the runtime environment variables changing between environments.
