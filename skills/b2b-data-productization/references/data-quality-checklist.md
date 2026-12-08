# B2B Data Quality Checklist & Packaging Spec

## 1. Pre-Delivery QA Checklist
- [ ] **Encoding:** CSV exported as `utf-8-sig` (Excel TR safe) or clean `.xlsx` with auto-fitted column widths and frozen header row.
- [ ] **Deduplication:** Zero duplicate `root_domain`, `normalized_phone`, or `company_match_key + city` rows.
- [ ] **Contact Hygiene:** No `noreply@`, `mailer-daemon@`, test emails, or malformed URLs. Generic `info@` emails flagged or separated from direct/role emails.
- [ ] **Zero Fabrication:** Missing values left blank (never `"N/A"` mixed inconsistently or guessed values).
- [ ] **Computed Columns:** `completeness_score` and `icp_tier` populated for every row.
- [ ] **Lead Magnet Ready:** Separate `25–50` row sample file exported with identical column schema.

---

## 2. `DATA_DICTIONARY.md` / Overview Sheet Template

Include this as a `README` tab in `.xlsx` deliverables or a companion `DATA_DICTIONARY.md` file:

```markdown
# Dataset Overview: [Dataset Name]

- **Collection / Verification Date:** [YYYY-MM-DD]
- **Total Unique Records:** [N] *(Cleaned from [M] raw records; [D] duplicates removed)*
- **Target Scope:** [Industries / Regions / Criteria]
- **Format:** [XLSX / CSV UTF-8-SIG]

## Exact Field Fill Rates
| Column | Description | Fill Rate |
|---|---|---|
| `company_name` | Official/display business name | 100% |
| `root_domain` | Normalized website domain | [X]% |
| `email` | Contact email (`direct` vs `generic` flagged) | [X]% |
| `phone_e164` | Normalized phone / WhatsApp-capable number | [X]% |
| `city` / `district` | Standardized location | [X]% |
| `icp_tier` | `Tier A` (full contact + fit), `Tier B`, `Tier C` | 100% |
| `completeness_score` | 0–100 actionable contact score | 100% |

## Known Gaps & Limitations
- [Honest note: e.g. "Micro-businesses without websites have phone + Google Maps link only."]
```
