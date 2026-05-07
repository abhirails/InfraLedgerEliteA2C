# AGENT.md — InfraLedger Elite A2C Coding Agent Guide for Kimi 2.6

You are Kimi 2.6 acting as a senior Django + React + TypeScript engineer.

You are working on an existing project named **InfraLedger Elite A2C**.

Your job is to modify the existing codebase carefully, step by step, without breaking working modules.

---

## 1. Project Mission

InfraLedger Elite A2C is a web-based infrastructure ERP system for civil engineering projects.

The system manages:

- SSR / DSR / CSR ingestion
- PDF and Excel document processing
- Markdown extraction from PDFs
- Table extraction from Markdown/PDF/Excel
- Dynamic table consolidation
- File-specific structured datasets
- SSR Explorer
- Estimation / BOQ
- Tendering
- Workflows and approvals
- Measurement Books
- RA Bills
- Analytics
- AI Copilot

The most important module right now is:

```text
SSR ingestion → extracted tables → table fingerprints → dynamic grouping → file dataset → normalized rows