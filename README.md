# EOTP - Open Technical Protocol (Umbrella Standards Repository)

[![License: CC BY 4.0](https://img.shields.io/badge/Prose-CC--BY--4.0-blue.svg)](LICENSE-CC-BY-4.0.txt)
[![License: Apache 2.0](https://img.shields.io/badge/Schemas-Apache--2.0-green.svg)](LICENSE-APACHE-2.0.txt)
[![Zenodo DOI](https://img.shields.io/badge/Zenodo-Reserved%20(Dec%202026)-lightgrey.svg)](CITATION.cff)

**Maintainer:** Decentral Technologies PLC (Addis Ababa, Ethiopia)
**Reference Implementation & Live Demo (IDX FinPass):** https://github.com/nathanbogale/IDX | https://idx.decentral.technology

---

## 1. Overview

**EOTP** is Decentral Technologies PLC's modular, open technical protocol suite for sovereign digital identity, consented financial data portability, settlement interoperability, and verifiable compliance across Ethiopia and emerging markets.

## 2. Published Wave 1: Credit Portability Profile (`v1.0.0`)

Wave 1 (`profiles/credit-portability-v1.0.0/`) publishes the normative specifications, Draft 2020-12 JSON Schemas, and 14-fixture conformance suite implemented by **IDX FinPass**:

- **`EOTP-001` (`eotp.credit.tradeline.v1.2`):** 29-field loan-level portability payload with integer Ethiopian cents, `IFB_MURABAHA` Sharia zero-APR isolation, and `NON_CREDIT_WAGE_LIQUIDITY` EWA tagging.
- **`ERFC-022 v3.3` (`erfc.intent.v3.3`):** Pre-authentication 7-actor, 13-flow transaction intent envelope (`citizen_fee_etb = 0.0`).
- **`ERFC-021 v3.3` (`erfc.consent.record.v3.3`):** Unbundled granular borrower consent artifact aligned with Ethiopia's PDPP Proclamation No. `1321/2024`.
- **`ERFC-020 v3.3` (`erfc.repayment-record.v3.3`):** `application/dc+sd-jwt` consented repayment record credential and borrower-held Credit Passport (`Passport v0` -> `FaydaPass`).

### Verify Conformance Locally

```bash
cd profiles/credit-portability-v1.0.0
python verify_conformance.py
```

## 3. Public Roadmap (Waves 2-5)

- **Wave 2 (Planned):** Core Sovereign Identity & Verifiable Credential Profiles (`Hadid Core` / `Wallet+`)
- **Wave 3 (Planned):** Community Savings & Offline/USSD Financial Channels (`Birrezy` / `Akafay`)
- **Wave 4 (Planned):** Settlement, Collateral & Trade Finance (`EquityOne` / `EDATS`)
- **Wave 5 (Planned):** AI Assurance, Governance & Climate / EUDR Traceability (`Watchdog` / `Agaz AI`)

See [REGISTRY.md](REGISTRY.md) for the public standards index.
