[English](README.md) | [简体中文](README.zh-CN.md) | [العربية](README.ar.md)

# Chrome Manifest V3 Side-Panel DOM Scraper & AES-GCM Vault

[![CI](https://github.com/mrhusiling/chrome-mv3-sidepanel-scraper/actions/workflows/ci.yml/badge.svg)](https://github.com/mrhusiling/chrome-mv3-sidepanel-scraper/actions/workflows/ci.yml)
[![Live Portfolio](https://img.shields.io/badge/Interactive_Portfolio-mrhusiling.github.io-059669?style=flat-square)](https://mrhusiling.github.io/#demo-scraper)
[![NDA Privacy](https://img.shields.io/badge/Privacy-NDA_Masked_(**)-0B132B?style=flat-square)](https://github.com/mrhusiling)

> **Read-only Chrome MV3 Side-Panel extension skeleton that extracts structured DOM tables with 4-field deduplication, encrypts user webhook credentials inside an IndexedDB WebCrypto AES-GCM vault, and exports clean `.xlsx` / BOM `.csv` deliverables.**

---

## Live Execution & Deliverable Preview

![Live Execution Demo](assets/demo.gif)

### Before → After Verified Deliverable

![Before and After Preview](assets/preview.png)

> **NDA Privacy Notice:** All sample client names, reference numbers, domains, and emails use `**` masking to protect client confidentiality. No source credentials or private endpoints are included.

---

## Who Needs This & Client Pain Points

| Typical Client | Manual Bottleneck | Automated Outcome |
| :--- | :--- | :--- |
| **Procurement & Research Teams** | Browser popups auto-close the moment users click outside to copy or paginate a table | Persistent MV3 `sidePanel` stays docked beside the page across clicks |
| **Security-Conscious Clients** | Storing API webhook tokens in plaintext `localStorage` exposes credentials | Generates a non-extractable WebCrypto AES-256-GCM key inside IndexedDB |
| **Data Operations Staff** | Paginated portals repeat rows across overlapping page boundaries | Deduplicates in-browser and via Python `export_to_excel.py` into `.xlsx` |

---

## Features & Pipeline Architecture

```mermaid
flowchart LR
    A["Active Public Tab DOM"] --> B["Content Script Selector + 4-Field Dedup"]
    B --> C["MV3 Side Panel Table Preview"]
    D["IndexedDB AES-GCM Key"] --> C
    C --> E["utf-8-sig CSV Download / Python .xlsx Formatter"]
```

- **MV3 Spec Compliant:** Uses `chrome.sidePanel.setPanelBehavior({ openPanelOnActionClick: true })` and valid 16/48/128 icons.
- **WebCrypto AES-GCM Vault:** Encrypts user endpoint/token settings locally without hardcoded secrets.
- **CSP Cleanliness Tested:** Automated unit tests verify zero `eval()` or unsafe `innerHTML` sinks in extension scripts.
- **Companion Python Exporter:** `export_to_excel.py` converts snapshot JSON arrays into styled Excel workbooks.

---

## Core Code Highlights

```javascript
const key = await crypto.subtle.generateKey({ name: 'AES-GCM', length: 256 }, false, ['encrypt', 'decrypt']);
const iv = crypto.getRandomValues(new Uint8Array(12));
const cipher = await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, new TextEncoder().encode(JSON.stringify(obj)));
```

---

## Quick Start & Automated Tests

```bash
pip install -r requirements.txt
python export_to_excel.py --output-dir out
# Run unit test suite:
python -m unittest discover -s tests -v
```

---

## Want a Custom Automation Pipeline?

Send 1–2 representative sample files or requirements via [mrhusiling.github.io](https://mrhusiling.github.io#estimator) (or email `mr.husiling@gmail.com`) to get a **free 20-row sample preview** before ordering.
