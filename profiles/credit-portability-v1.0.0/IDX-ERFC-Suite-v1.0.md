# EOTP Wave 1 Public Release - Credit Portability Profile (v1.0.0): EOTP-001, ERFC-020, ERFC-021, and ERFC-022 (v3.3)

| Control Attribute | Value |
| :--- | :--- |
| **Document Title** | EOTP Wave 1 Public Release - Credit Portability Profile (`v1.0.0`) |
| **Release Date** | `2026-12-11` |
| **Author** | Nathan Bogale (Sole Founder & CEO, Decentral Technologies PLC, Addis Ababa, Ethiopia) |
| **DOI** | `10.5281/zenodo.RESERVED` |
| **Dual Licenses** | `CC-BY-4.0` (Normative Specification Text) / `Apache-2.0` (JSON Schemas, Fixtures, Conformance Runner) |
| **Canonical Standards Repository** | `https://github.com/Decentral-Systems/EOTP` |
| **Reference Implementation & Live Demo Repository** | `https://github.com/nathanbogale/IDX` |
| **Live Web Mirror** | `https://idx.decentral.technology/specs/` |

---

## 1. Abstract, Scope & Umbrella EOTP Lineage

EOTP Wave 1 Public Release - Credit Portability Profile (`v1.0.0`): Normative specification for `EOTP-001` (`eotp.credit.tradeline.v1.2`) and `ERFC-020`, `ERFC-021`, `ERFC-022 (v3.3)`, published as the first open profile of the broader EOTP standards framework and implemented by **Intelligent Data Exchange (IDX) FinPass**.

- **Umbrella EOTP Architecture:** The complete EOTP (Open Technical Protocol) suite maintained by Decentral Technologies PLC spans sovereign identity, payments, settlement, capital markets, AI assurance, and climate traceability across multiple products. This Wave 1 release publishes strictly the **Credit Portability Profile** (`profiles/credit-portability-v1.0.0/`) under `https://specs.idx.et/` while Waves 2-5 remain in active internal development.
- **Normative Language:** The key words `MUST`, `MUST NOT`, `SHOULD`, `SHOULD NOT`, and `MAY` in this document are to be interpreted as described in RFC 2119 and RFC 8174.
- **Three Sovereign Invariants:**
  1. **Non-PSO Boundary:** Implementations `MUST NOT` hold customer funds (`ETB 0.00` customer float) or clear interbank payments.
  2. **Zero Citizen Fees:** Borrowers `MUST` pay `ETB 0.00` for consent, credit pulls, Credit Passports, self-checks, and `1/5/10` business-day disputes.
  3. **Minimal Persistence (`<= 60s` Volatile RAM):** Raw furnisher tradelines and NBE CRS payloads `MUST` reside exclusively in volatile RAM during scoring (`0` raw statement tables on disk) and `MUST` be explicitly zeroed immediately after credential issuance.

### 1.4 Composable FinPass Multi-Credential Architecture

Rather than cramming fast-expiring credit risk, raw cashflow, community savings, MSME tax records, and collateral into a single monolithic credential, **IDX FinPass** separates fast-expiring Credit Risk (`ERFC-020 v3.3`, Wave 1 published today, `7-30d` TTL) from planned sibling Verifiable Credentials. Citizens present multiple VCs together inside `FaydaPass` via `OpenID4VP` and may link optional references via `linked_finpass_credentials`:

| Composable Credential | Lifecycle & Consent Template | Role in Ecosystem |
| :--- | :--- | :--- |
| **Credit Record & Layered Risk Passport (`ERFC-020 v3.3`)** | Wave 1 (Published Today, `7-30d` TTL) | Core consented repayment record, 7-signal intelligence, and `dc+sd-jwt` Passport |
| **Cashflow, Income & Affordability Attestation** | Phase 2 (NBE Sandbox, `CT-CASHFLOW`) | Verified income/cashflow affordability bands without raw bank statements |
| **Community & Alternative Financial Standing (`Equb`/`Iddir`/Utilities)** | Phase 2 (`CT-ALTDATA`) | Alternative repayment and utility regularity attestations |
| **MSME Business & Tax Verification VC (`MoTRI`/`TIN`/`POS`/`DSCR`)** | Phase 2/3 (`CT-MSME`, Flow `F11`) | Verified business registration, turnover, and debt-service coverage |
| **Verified Assets & Collateral Attestation VC (`NBE CSD` / `EquityOne`)** | Phase 3 (`EDATS`) | Tokenized/registered collateral and lien-free asset attestations |

---

## 2. `EOTP-001` (`eotp.credit.tradeline.v1.2`) - Canonical Portability Tradeline

Furnishers (banks, MFIs, digital lenders, payroll/EWA platforms, cooperatives) `MUST` normalize every loan or wage-advance record into `eotp-credit-tradeline-v1.schema.json` (`additionalProperties: false`). Monetary fields `MUST` use integer Ethiopian cents (`1 ETB = 100 cents`). Conditional IFB rule (`allOf`): when `facility_category == "IFB_MURABAHA"`, `sharia_compliant` `MUST` be `true`, `apr_fields_omitted` `MUST` be `true`, `dti_ratio_bps` `MUST` be `0..3333`, `disclosed_markup_etb_cents` is mandatory, and `interest_rate_pct` / `apr_bps` `MUST NOT` appear.

| # | Field Name | Type | Req | Normative Rule & Constraint |
| :-: | :--- | :--- | :---: | :--- |
| 1 | `schema_id` | `string` | REQ | Enum: `"eotp.credit.tradeline.v1"` or `"eotp.credit.tradeline.v1.2"`. |
| 2 | `furnisher_id` | `string` | REQ | `minLength: 2`; recommended pattern `^[a-z0-9_]{3,32}$` bound to mTLS / SFTP identity. |
| 3 | `fayda_fin_hmac` | `hex64` | REQ | `^[a-f0-9]{64}$`; keyed `HMAC-SHA256(K_furn_i, canonical_FIN)` or `sector_token_36`. |
| 4 | `loan_ref_hash` | `hex64` | REQ | `^[a-f0-9]{64}$`; `SHA-256(furnisher_id + ":" + internal_loan_id)` for deduplication. |
| 5 | `facility_category` | `enum` | REQ | `CONVENTIONAL_SHORT_CYCLE`, `IFB_MURABAHA`, or `NON_CREDIT_WAGE_LIQUIDITY`. |
| 6 | `principal_etb_cents` | `integer` | REQ | Minimum `100` integer Ethiopian cents. |
| 7 | `disclosed_markup_etb_cents` | `integer` | COND | Minimum `0`; mandatory for `IFB_MURABAHA`. |
| 8 | `disbursed_date` | `date` | REQ | ISO-8601 `YYYY-MM-DD` (`format: date`). |
| 9 | `maturity_date` | `date` | REQ | ISO-8601 `YYYY-MM-DD` (`>= disbursed_date`). |
| 10 | `as_of_date` | `date` | REQ | Snapshot date (`format: date`, `>= disbursed_date`). |
| 11 | `status` | `enum` | REQ | `ACTIVE`, `PAID_ON_TIME`, `PAID_LATE`, `DEFAULT`, or `WRITE_OFF`. |
| 12 | `dpd_max_6m` | `integer` | REQ | Minimum `0`; max days past due over trailing 180 days. |
| 13 | `dpd_current` | `integer` | OPT | Minimum `0`; current days past due as of snapshot. |
| 14 | `on_time_instalments_12m` | `integer` | REQ | Minimum `0` (`<= total_instalments_12m`), 3-day mobile-money grace. |
| 15 | `total_instalments_12m` | `integer` | REQ | Minimum `0`; total scheduled instalments over trailing 12 months. |
| 16 | `dti_ratio_bps` | `integer` | REQ | `0..10000`; `MUST` satisfy `0..3333` (`<= 33.33%`) for `IFB_MURABAHA`. |
| 17 | `interest_rate_pct` | `number` | COND | Annual interest %; `MUST NOT` be present when `IFB_MURABAHA`. |
| 18 | `apr_bps` | `integer` | COND | Annual percentage rate in basis points; `MUST NOT` be present when `IFB_MURABAHA`. |
| 19 | `sharia_compliant` | `boolean` | REQ | `true` when `facility_category == "IFB_MURABAHA"`. |
| 20 | `apr_fields_omitted` | `boolean` | REQ | `MUST` be `true` when `IFB_MURABAHA`. |
| 21 | `dispute_freeze_active` | `boolean` | REQ | `true` freezes tradeline globally during `1/5/10d` dispute redress. |
| 22 | `nbe_crs_fayda_fin_mapped` | `boolean` | REQ | `true` if loan is mapped in NBE Credit Reference System. |
| 23 | `ewa_non_credit_tag` | `string` | COND | Constant `"NON_CREDIT_WAGE_LIQUIDITY"` for payroll/EWA liquidity isolation. |
| 24 | `repayment_schedule_type` | `enum` | OPT | `STANDARD_MONTHLY`, `WEEKLY_MICRO`, `BULLET`, `AGRI_SEASONAL`, `TRADE_CYCLE`. |
| 25 | `forbearance_reason` | `enum` | OPT | `NONE`, `DECLARED_SHOCK`, or `LENDER_MODIFIED`. |
| 26 | `forbearance_event_id` | `string` | COND | `minLength: 4`; NBE/EDRMC circular or Board attestation ID when `DECLARED_SHOCK`. |
| 27 | `product_segment` | `enum` | OPT | `MICRO`, `STANDARD`, `MSME`, `STARTER`, `BNPL`, or `AGRI_SEASONAL`. |
| 28 | `business_id_hmac` | `hex64` | COND | `^[a-f0-9]{64}$`; keyed SHA-256 of MoTRI/TIN for MSME `F11` linkage. |
| 29 | `channel_id` | `string` | OPT | `minLength: 2`; Rural Reserve (`DOC-19`) whitelist identifier. |

---

## 3. `ERFC-022 v3.3` (`erfc.intent.v3.3`) - Pre-Authentication Transaction Intent

`erfc-022-intent-v3.3.schema.json` separates pre-authentication transaction intent from citizen-signed `ERFC-021` consent across all **7 ecosystem actors** and **13 normative flows (`F1-F13`)**, enforcing `additionalProperties: false` and `citizen_fee_etb = 0.0`.

| # | Field Name | Type | Req | Normative Rule & Constraint |
| :-: | :--- | :--- | :---: | :--- |
| 1 | `schema_id` | `string` | REQ | Constant `"erfc.intent.v3.3"`. |
| 2 | `intent_id` | `string` | REQ | Pattern `^int_[A-Za-z0-9]{8,48}$`. |
| 3 | `flow_code` | `enum` | REQ | `F1` through `F13`. |
| 4 | `actor_role` | `enum` | REQ | `BORROWER`, `FURNISHER`, `LENDER`, `CHANNEL_APP`, `IDENTITY_PROVIDER`, `REGULATOR`, `SPONSOR`. |
| 5 | `channel` | `enum` | REQ | `CH1_SMARTPHONE_WEB`, `CH2_ASSISTED_BRANCH`, `CH3_USSD_SMS`. |
| 6 | `requested_lender_ids` | `array` | REQ | Array of lender IDs (`minItems: 0`, `maxItems: 3`). |
| 7 | `requested_amount_etb` | `number` | REQ | Minimum `0`. |
| 8 | `product_segment` | `enum` | REQ | `MICRO`, `STANDARD`, `MSME`, `STARTER`, `BNPL`, `AGRI_SEASONAL`. |
| 9 | `language` | `enum` | REQ | `en`, `am`, `om`, `ti`, or `so`. |
| 10 | `ttl_seconds` | `integer` | REQ | `60..900` seconds before intent expiry. |
| 11 | `citizen_fee_etb` | `number` | REQ | Constant `0.0` (Zero Citizen Fee invariant). |

### 3.1 Thirteen-Flow Routing Table (`F1-F13`)

| Flow | Initiator -> Target | Purpose | Phase |
| :---: | :--- | :--- | :---: |
| `F1` | `LENDER` -> `BORROWER` | Direct `T1` underwriting pull (`MICRO`/`STANDARD`/`MSME`) | Pilot |
| `F2` | `CHANNEL_APP` -> `LENDER` | Marketplace pre-qualification (`T2`, up to `3` lenders) | Pilot |
| `F3` | `BORROWER` -> `LENDER` | Path 2 Starter Ladder (`ETB 2,500-5,000`, `80/20` First-Loss Pool) | Pilot |
| `F4` | `BORROWER` -> `IDENTITY_PROVIDER` | Issue Credit Passport (`Passport v0` SMS/USSD -> `FaydaPass`) | Pilot |
| `F5` | `BORROWER` -> `LENDER` | Present Credit Passport (`8-digit` code or `OpenID4VP`) | Pilot |
| `F6` | `FURNISHER` -> Exchange | Tradeline upload (`API` or `CSV/SFTP`) + Give-to-Get credit | Pilot |
| `F7` | `BORROWER` -> Exchange | Citizen `T6` free self-check & `1/5/10d` dispute freeze | Pilot |
| `F8` | `LENDER` -> Exchange | Standing `T4` portfolio monitoring (`MONTHLY_BATCH`) | Phase 2 |
| `F9` | `LENDER` -> Exchange | Real-time `R7` cross-lender stacking alert (`T5`) | Phase 2 |
| `F10` | `CHANNEL_APP` -> Exchange | Shop & Port embedded credit-app SDK integration | Pilot |
| `F11` | `BORROWER` -> `LENDER` | MSME MoTRI/TIN `business_id_hmac` owner linkage | Phase 2 |
| `F12` | `REGULATOR` -> Exchange | NBE `FS/01/2026` & PDPP supervisory audit export | Pilot |
| `F13` | `SPONSOR` -> Exchange | Rural Inclusion Reserve (`DOC-19`) subsidy settlement | Phase 2 |

```json
{
  "schema_id": "erfc.intent.v3.3",
  "intent_id": "int_KamaPilot001A",
  "flow_code": "F1",
  "actor_role": "LENDER",
  "channel": "CH1_SMARTPHONE_WEB",
  "requested_lender_ids": ["bunna_bank_sc"],
  "requested_amount_etb": 15000.0,
  "product_segment": "STANDARD",
  "language": "am",
  "ttl_seconds": 600,
  "citizen_fee_etb": 0.0
}
```

---

## 4. `ERFC-021 v3.3` (`erfc.consent.record.v3.3`) - Granular Borrower Consent Artifact

`erfc-021-consent-record-v3.schema.json` enforces explicit, unbundled borrower consent (`Art. 14` of `PDPP 1321/2024`) with `additionalProperties: false`, prohibiting raw bank statements, line-item narrations, SMS logs, and biometric templates (`prohibited_categories`).

| # | Field Name | Type | Req | Normative Rule & Constraint |
| :-: | :--- | :--- | :---: | :--- |
| 1 | `schema_id` | `string` | REQ | `"erfc.consent.record.v3"` or `"erfc.consent.record.v3.3"`. |
| 2 | `template_code` | `enum` | OPT | `CT-LENDER`, `CT-MARKET`, `CT-PASSPORT`, `CT-SELF`, `CT-MONITOR`, `CT-MSME`, `CT-DELEGATE`, `CT-ML`. |
| 3 | `intent_id` | `string` | OPT | Pattern `^int_[A-Za-z0-9]{8,48}$`. |
| 4 | `fayda_master_sync_id` | `string` | OPT | Optional FaydaVerse consent-sync correlation identifier. |
| 5 | `consent_ui_mode` | `enum` | OPT | `FAYDA_HOSTED` (Option A) or `IDX_HOSTED_MIRRORED` (Option B). |
| 6 | `consent_jti` | `string` | REQ | Pattern `^cns_[A-Za-z0-9]{10,48}$`. |
| 7 | `subject_pseudonym_scope` | `string` | REQ | Pattern `^atok_[a-z0-9_]{8,64}$` (pairwise lender pseudonym). |
| 8 | `citizen_fee_etb` | `number` | REQ | Constant `0.0`. |
| 9 | `auth_context` | `object` | REQ | `identity_rail` (`FAYDA_36_DIGIT_SECTOR_TOKEN` / `FAYDA_ESIGNET_PSUT`), `esignet_auth_mode`, `channel`, `language`. |
| 10 | `data_categories` | `array` | REQ | `minItems: 1`, `uniqueItems: true` from 7 permitted tradeline/CRS enums. |
| 11 | `prohibited_categories` | `array` | REQ | Constant `["RAW_BANK_STATEMENTS", "LINE_ITEM_NARRATIONS", "RAW_SMS_LOGS", "BIOMETRIC_TEMPLATES"]`. |
| 12 | `purpose_limitation` | `enum` | REQ | `SINGLE_LOAN_UNDERWRITING`, `MULTI_LENDER_PREQUALIFICATION`, `STANDING_PORTFOLIO_MONITORING`, `FRAUD_AND_STACKING_PREVENTION`, `CITIZEN_SELF_CHECK`, `DISPUTE_INVESTIGATION`. |
| 13 | `requesting_party_scope` | `object` | REQ | `scope_type`, `authorized_lender_ids` (`1..3`), optional `permitted_categories`, `borrower_opt_out_enabled: true`. |
| 14 | `duration_and_renewal` | `object` | REQ | `consent_mode` (`ONE_TIME`/`STANDING_MONITORING`), `granted_at`, `expires_at`, `auto_renewal_allowed: false`, `revocation_methods`, `revocation_legal_effect`. |
| 15 | `future_updates_and_monitoring` | `object` | REQ | `covers_future_tradeline_updates`, `covers_active_loan_monitoring`, `monitoring_frequency` (`NONE`/`MONTHLY_BATCH`/`EVENT_DRIVEN_R7`). |
| 16 | `secondary_use_consents` | `object` | REQ | `ml_outcome_label_telemetry`, `academic_and_rct_fairness_research`, `aggregated_product_analytics` (default `false`), `third_party_marketing: false`. |

### 4.1 Eight Unbundled Consent Templates (`CT-LENDER` to `CT-ML`)

| Template | Purpose & Scope | Consent Mode |
| :--- | :--- | :--- |
| `CT-LENDER` | Single-lender underwriting pull (`F1`, `F3`) | `ONE_TIME` |
| `CT-MARKET` | Multi-lender marketplace pre-qualification (`F2`, up to `3` lenders) | `ONE_TIME` |
| `CT-PASSPORT` | Borrower-held Credit Passport issuance (`F4`) | `ONE_TIME` |
| `CT-SELF` | Free citizen self-check & `1/5/10d` dispute filing (`F7`) | `ONE_TIME` |
| `CT-MONITOR` | Active-loan monitoring & `R7` alert (`F8`, `F9`, Phase 2) | `STANDING_MONITORING` |
| `CT-MSME` | MSME owner-to-business MoTRI/TIN linkage (`F11`, Phase 2) | `ONE_TIME` |
| `CT-DELEGATE` | Assisted branch (`CH2`) Citizen Private Mode | `ONE_TIME` |
| `CT-ML` | Optional de-identified ML/RCT research opt-in (`default: false`) | `ONE_TIME` |

```json
{
  "schema_id": "erfc.consent.record.v3.3",
  "template_code": "CT-LENDER",
  "intent_id": "int_KamaPilot001A",
  "consent_ui_mode": "IDX_HOSTED_MIRRORED",
  "consent_jti": "cns_KamaConsent9876",
  "subject_pseudonym_scope": "atok_bunna_almaz_9f3a12",
  "citizen_fee_etb": 0.0,
  "auth_context": {
    "identity_rail": "FAYDA_36_DIGIT_SECTOR_TOKEN",
    "esignet_auth_mode": "SMS_OTP",
    "channel": "CH1_SMARTPHONE_WEB",
    "language": "am"
  },
  "data_categories": ["REPAYMENT_HISTORY", "DELINQUENCY_DPD", "NBE_CRS_NEGATIVE_STATUS"],
  "prohibited_categories": ["RAW_BANK_STATEMENTS", "LINE_ITEM_NARRATIONS", "RAW_SMS_LOGS", "BIOMETRIC_TEMPLATES"],
  "purpose_limitation": "SINGLE_LOAN_UNDERWRITING",
  "requesting_party_scope": {
    "scope_type": "LENDER_SPECIFIC",
    "authorized_lender_ids": ["bunna_bank_sc"],
    "borrower_opt_out_enabled": true
  },
  "duration_and_renewal": {
    "consent_mode": "ONE_TIME",
    "granted_at": "2026-12-11T12:00:00Z",
    "expires_at": "2026-12-12T12:00:00Z",
    "auto_renewal_allowed": false,
    "revocation_methods": ["CH1_WEB_ONE_TAP", "CH2_SMS_REPLY_REVOKE", "CH3_USSD_MENU", "L2_DISPUTE_DESK"],
    "revocation_legal_effect": "HALTS_FUTURE_PULLS_AND_MONITORING_SHREDS_ATOK_PRESERVES_EXISTING_LOAN_AND_WORM_AUDIT"
  },
  "future_updates_and_monitoring": {
    "covers_future_tradeline_updates": false,
    "covers_active_loan_monitoring": false,
    "monitoring_frequency": "NONE"
  },
  "secondary_use_consents": {
    "ml_outcome_label_telemetry": false,
    "academic_and_rct_fairness_research": false,
    "aggregated_product_analytics": false,
    "third_party_marketing": false
  }
}
```

---

## 5. `ERFC-020 v3.3` - Consented Credit Record and Layered Risk Passport (IDX FinPass Core VC)

`erfc-020-repayment-record-v3.schema.json` defines the signed Verifiable Credential issued in `application/dc+sd-jwt` format (`additionalProperties: false`, canonical `vct`: `https://specs.idx.et/erfc-020/repayment-record/v3.3`). Deterministic `allOf` rules enforce that `PATH_2_STARTER_LADDER` (`grade: "STARTER"`) and `INSUFFICIENT_HISTORY` (`grade: "INSUFFICIENT_HISTORY"`, `coverage_cap_flag: "INSUFFICIENT_DATA"`) `MUST` set `repayment_summary.score_0_1000` to `null`. A top-level `not.anyOf` minimal-persistence privacy guard explicitly rejects `raw_fin`, `raw_fan`, `raw_msisdn`, `raw_bank_statements`, `raw_transactions`, `subjectDid`, and `ab_cohort_sealed`.

| # | Field Name | Type | Req | Normative Rule & Constraint |
| :-: | :--- | :--- | :---: | :--- |
| 1 | `vct` | `string` | REQ | `"https://specs.idx.et/erfc-020/repayment-record/v3"` or `".../v3.3"`. |
| 2 | `iss` | `string` | REQ | Constant `"https://issuer.idx.et"`. |
| 3 | `sub` | `string` | REQ | Pattern `^atok_[a-z0-9_]{8,64}$`. |
| 4 | `aud` | `string/array` | OPT | Verifier / lender audience binding (`draft-ietf-oauth-sd-jwt-vc-28`). |
| 5 | `jti` | `string` | REQ | UUID (`format: uuid`). |
| 6 | `iat` | `integer` | REQ | Unix timestamp (`>= 1700000000`). |
| 7 | `exp` | `integer` | REQ | Unix timestamp (`>= 1700000000`). |
| 8 | `cnf` | `object` | OPT | Holder-bound `jwk` (`kty: "EC"`, `crv: P-256/P-384`, `x`, `y`) for `FaydaPass`. |
| 9 | `_sd` | `array` | OPT | Salted SHA-256 selective-disclosure digests (`^[A-Za-z0-9_-]{43,86}$`). |
| 10 | `_sd_alg` | `string` | OPT | Constant `"sha-256"` when `_sd` is present. |
| 11 | `consent_jti` | `string` | REQ | Pattern `^cns_[A-Za-z0-9]{10,48}$`. |
| 12 | `score_id` | `string` | REQ | Pattern `^scr_[a-f0-9]{16,32}$`. |
| 13 | `intake_path` | `enum` | REQ | `PATH_1_TRADELINES`, `PATH_2_STARTER_LADDER`, `INSUFFICIENT_HISTORY`. |
| 14 | `model_version` | `enum` | REQ | `idx-tradeline-10r-v3` or `idx-shadow-ml-v3`. |
| 15 | `credential_format` | `enum` | OPT | `dc+sd-jwt` or `jwt-vc-json`. |
| 16 | `disclosure_mode` | `enum` | OPT | `SUMMARY_V0_PILOT` or `SD_JWT_SELECTIVE_PHASE2`. |
| 17 | `repayment_summary` | `object` | REQ | `grade`, `score_0_1000` (`300..900` or `null`), `loans_repaid_count`, `on_time_12m_pct`, `max_dpd_6m`, `months_since_first_loan`, `distinct_good_lenders`, `open_loans_and_7d_inquiries`, `nbe_crs_negative_clear`, `coverage_cap_flag`. |
| 18 | `reason_codes` | `array` | REQ | `minItems: 1`; `rule_id` (`R1-R10`), `plain_reason_en/am/om` (req) + `ti/so` (opt). |
| 19 | `status` | `object` | REQ | W3C Bitstring Status List: `idx` (`>= 0`) and `uri` (`format: uri`). |
| 20 | `passport_metadata` | `object` | OPT | `passport_id` (`^psp_[A-Za-z0-9]{8,32}$`), `passport_status`, optional `superseded_by_score_id`. |
| 21 | `credit_risk_signal` | `object` | OPT | `score_0_1000`, `grade`, `calibrated_pd_band`, `calibration_segment`, `calibration_version`, `rule_config_sha256`. |
| 22 | `evidence_strength_signal` | `object` | OPT | `tier_1_5` (`1..5`), `composite_index_0_100`, `coverage_cap_flag`, `anchor_dominance_capped`, 5 `components`. |
| 23 | `stacking_velocity_signal` | `object` | OPT | `open_loans_count`, `weighted_inquiries_7d_ceil`, `v_stack_total`, `velocity_status`, `product_threshold_applied`. |
| 24 | `identity_fraud_signal` | `object` | OPT | `fraud_status`, `sim_swap_cooling_active`, `device_burst_flagged`, `agent_anomaly_flagged`, `account_name_match_required`, `reason_codes`. |
| 25 | `reported_debt_burden_summary` | `object` | OPT | `active_principal_etb_cents`, `reported_monthly_debt_service_etb_cents`, `ifb_dsr_3333bps_compliant`, `non_underwriting_disclaimer: "REPORTED_TRADELINES_ONLY_NOT_INCOME_AFFORDABILITY"`. |
| 26 | `counterfactuals` | `array` | OPT | `maxItems: 3`; `target_grade`, `points_needed`, `action_code`, 5-language `plain_text_*`. |
| 27 | `provenance_assurance` | `object` | OPT | `source_categories_observed`, `dqs_weighted_avg` (`0..100`), `ec_calendar_normalized`, `execution_mode` (`VOLATILE_RAM`/`AMD_SEV_SNP`/`INTEL_TDX`). |
| 28 | `linked_finpass_credentials` | `array/null` | OPT | Up to `10` composable FinPass VC pointers (`vct`, `jti`, `credential_domain`). |
| 29 | `early_warning_signal` | `object` | OPT | Nullable; `ews_phase: "PHASE_2_T4_MONITORING"`, `dpd30_prob_30d_pct`, `ews_band`, `trigger_drivers`. |

### 5.1 Dual-Track Credential Delivery (`Passport v0` -> `FaydaPass`)

| Dimension | Phase 1 Pilot (`Passport v0`) | Phase 2 (`FaydaPass` Native Wallet) |
| :--- | :--- | :--- |
| **Format & Mode** | `dc+sd-jwt` with `disclosure_mode: "SUMMARY_V0_PILOT"` (empty `_sd`) | `dc+sd-jwt` with `disclosure_mode: "SD_JWT_SELECTIVE_PHASE2"` (`_sd` + `cnf.jwk`) |
| **Transport** | `CH1` PWA, `CH2` Branch Tablet, `CH3` 8-digit SMS/USSD code | `OpenID4VCI` issuance + `OpenID4VP` presentation in `FaydaPass` |
| **Phone Reach** | `100%` of Ethiopian phones (including feature phones) | Smartphones + MOSIP Inji / `FaydaPass` hardware keystore |

```json
{
  "vct": "https://specs.idx.et/erfc-020/repayment-record/v3.3",
  "iss": "https://issuer.idx.et",
  "sub": "atok_bunna_almaz_9f3a12",
  "jti": "550e8400-e29b-41d4-a716-446655440000",
  "iat": 1765454400,
  "exp": 1768046400,
  "consent_jti": "cns_KamaConsent9876",
  "score_id": "scr_0123456789abcdef01234567",
  "intake_path": "PATH_1_TRADELINES",
  "model_version": "idx-tradeline-10r-v3",
  "credential_format": "dc+sd-jwt",
  "disclosure_mode": "SUMMARY_V0_PILOT",
  "repayment_summary": {
    "grade": "A1",
    "score_0_1000": 830,
    "loans_repaid_count": 5,
    "on_time_12m_pct": 99.0,
    "max_dpd_6m": 0,
    "months_since_first_loan": 18,
    "distinct_good_lenders": 2,
    "open_loans_and_7d_inquiries": 1,
    "nbe_crs_negative_clear": true,
    "coverage_cap_flag": "FULL"
  },
  "reason_codes": [
    {
      "rule_id": "R2",
      "plain_reason_en": "99% on-time repayments over 12 months",
      "plain_reason_am": "ባለፉት 12 ወራት 99% በወቅቱ ተከፍሏል",
      "plain_reason_om": "Ji'oota 12 darbanitti %99 yeroon kaffalameera",
      "plain_reason_ti": "ኣብ ዝሓለፉ 12 ኣዋርሕ 99% ብሰዓቱ ተኸፊሉ",
      "plain_reason_so": "99% lacag-bixintii 12-kii bilood waqtigeeda ayaa la bixiyay"
    }
  ],
  "status": { "idx": 1024, "uri": "https://api.idx.et/v3/status/finpass-v3-01.jwt" },
  "credit_risk_signal": {
    "score_0_1000": 830,
    "grade": "A1",
    "calibrated_pd_band": { "pd_point_pct": 1.4, "pd_lower_pct": 0.9, "pd_upper_pct": 2.1, "horizon_days": 30, "macro_intercept_bps": 0 },
    "calibration_segment": "RETAIL_SHORT_CYCLE",
    "calibration_version": "cal-idx-v4.2",
    "rule_config_sha256": "0000000000000000000000000000000000000000000000000000000000000000"
  },
  "evidence_strength_signal": {
    "tier_1_5": 5,
    "composite_index_0_100": 88,
    "coverage_cap_flag": "FULL",
    "anchor_dominance_capped": false,
    "components": { "furnishers_score": 22, "instalments_score": 23, "closed_loans_score": 16, "seasoning_score": 12, "freshness_score": 15 }
  },
  "stacking_velocity_signal": {
    "open_loans_count": 1,
    "weighted_inquiries_7d_ceil": 0,
    "v_stack_total": 1,
    "velocity_status": "CLEAR",
    "product_threshold_applied": "CONSUMER_4"
  },
  "identity_fraud_signal": {
    "fraud_status": "CLEAR",
    "sim_swap_cooling_active": false,
    "device_burst_flagged": false,
    "agent_anomaly_flagged": false,
    "account_name_match_required": true,
    "reason_codes": []
  },
  "reported_debt_burden_summary": {
    "active_principal_etb_cents": 350000,
    "reported_monthly_debt_service_etb_cents": 125000,
    "ifb_dsr_3333bps_compliant": null,
    "non_underwriting_disclaimer": "REPORTED_TRADELINES_ONLY_NOT_INCOME_AFFORDABILITY"
  },
  "counterfactuals": [
    {
      "target_grade": "A1",
      "points_needed": 20,
      "action_code": "LEVER_DIVERSIFY_LENDERS",
      "sharia_ifb_mode": false,
      "plain_text_en": "Maintain 0 days past due across 2+ verified lenders to stay in Tier A1.",
      "plain_text_am": "በA1 ደረጃ ለመቆየት በ2+ አበዳሪዎች ላይ ያለምንም መዘግየት ይክፈሉ።",
      "plain_text_om": "Sadarkaa A1 keessa turuuf liqeessitoota 2+ biratti yeroon kaffali.",
      "plain_text_ti": "ኣብ ደረጃ A1 ንምጽናሕ ብዘይ ምድንጓይ ክፈል።",
      "plain_text_so": "Ilaali dib u dhac la'aan si aad ugu sii jirto heerka A1."
    }
  ],
  "provenance_assurance": {
    "source_categories_observed": ["BANK_MFI_TRADELINE", "DIGITAL_MICRO_CREDIT", "NBE_CRS"],
    "dqs_weighted_avg": 92.5,
    "ec_calendar_normalized": true,
    "execution_mode": "VOLATILE_RAM"
  },
  "linked_finpass_credentials": [],
  "early_warning_signal": null
}
```

---

## 6. Security, Privacy & 16-Fixture Conformance Matrix

- **Cryptographic Isolation:** Institutional `TLS 1.3 mTLS` (`ECDSA P-256`) + `private_key_jwt` + `HKDF-SHA256` 4-domain key separation (`lender_atok`, `furnisher_fin`, `rct_ab`, `ml_train`).
- **Automated Conformance:** Run `python verify_conformance.py` inside `profiles/credit-portability-v1.0.0/` (`zenodo-release-v1.0.0/`) to validate all `4` Draft 2020-12 schemas against all `16` fixtures (`11` PASS + `5` REJECT, `exit code 0`).

| # | Fixture Filename | Schema | Expected | Normative Rule Verified |
| :-: | :--- | :--- | :---: | :--- |
| 1 | `eotp-credit-tradeline-v1.valid.json` | `eotp-credit-tradeline-v1` | `PASS` | Standard 29-field conventional short-cycle tradeline |
| 2 | `eotp-credit-tradeline-v1.boundary-ifb.json` | `eotp-credit-tradeline-v1` | `PASS` | `IFB_MURABAHA` zero-APR (`apr_fields_omitted: true`, `dti <= 3333`) |
| 3 | `eotp-credit-tradeline-v1.boundary-ewa.json` | `eotp-credit-tradeline-v1` | `PASS` | `NON_CREDIT_WAGE_LIQUIDITY` EWA isolation tag |
| 4 | `eotp-credit-tradeline-v1.invalid.json` | `eotp-credit-tradeline-v1` | `REJECT` | Rejects IFB tradeline containing prohibited `interest_rate_pct` |
| 5 | `erfc-020-repayment-record-v3.valid.json` | `erfc-020-repayment-record-v3` | `PASS` | Path 1 scored `ERFC-020 v3` credential |
| 6 | `erfc-020-repayment-record-v3.starter.json` | `erfc-020-repayment-record-v3` | `PASS` | `PATH_2_STARTER_LADDER` (`grade: STARTER`, `score: null`) |
| 7 | `erfc-020-repayment-record-v3.insufficient.json` | `erfc-020-repayment-record-v3` | `PASS` | `INSUFFICIENT_HISTORY` (`score: null`, `INSUFFICIENT_DATA`) |
| 8 | `erfc-020-repayment-record-v3.5lang.json` | `erfc-020-repayment-record-v3` | `PASS` | 5-language reason codes (`en`, `am`, `om`, `ti`, `so`) |
| 9 | `erfc-020-repayment-record-v3.v42.json` | `erfc-020-repayment-record-v3` | `PASS` | `v4.2` 7-signal blocks + `dc+sd-jwt` + counterfactuals |
| 10 | `erfc-020-repayment-record-v3.phase2-sdjwt.json` | `erfc-020-repayment-record-v3` | `PASS` | Phase 2 `dc+sd-jwt` (`aud`, `cnf.jwk`, `_sd`, `_sd_alg`, `provenance_assurance`, `linked_finpass_credentials`) |
| 11 | `erfc-020-repayment-record-v3.invalid.json` | `erfc-020-repayment-record-v3` | `REJECT` | Rejects non-null numeric score on `STARTER` / invalid properties |
| 12 | `erfc-020-repayment-record-v3.invalid-pii-leak.json` | `erfc-020-repayment-record-v3` | `REJECT` | Rejects forbidden `raw_fin` / `raw_bank_statements` PII keys (`not.anyOf`) |
| 13 | `erfc-021-consent-record-v3.valid.json` | `erfc-021-consent-record-v3` | `PASS` | Valid unbundled `CT-LENDER` consent artifact (`citizen_fee_etb: 0.0`) |
| 14 | `erfc-021-consent-record-v3.invalid.json` | `erfc-021-consent-record-v3` | `REJECT` | Rejects `auto_renewal_allowed: true` / prohibited categories |
| 15 | `erfc-022-intent-v3.3.valid.json` | `erfc-022-intent-v3.3` | `PASS` | Valid `erfc.intent.v3.3` 7-actor intent envelope |
| 16 | `erfc-022-intent-v3.3.invalid.json` | `erfc-022-intent-v3.3` | `REJECT` | Rejects non-zero citizen fee / invalid flow enum |
