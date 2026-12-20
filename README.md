# Olive Young Global K-Beauty Bestsellers Dataset & Scraper Quickstart

Live sample dataset (JSON & CSV) + zero-dependency Python / cURL / MCP quickstart for extracting **Olive Young Global (`global.oliveyoung.com`)** K-Beauty bestseller rankings, USD sale/original prices, discount %, star ratings, Olive Young Awards flags, and exclusive editions.

> **Run live extraction (full catalog, keyword search & product URLs):**
> **[Olive Young Global Scraper on Apify](https://apify.com/monove/oliveyoung-global-scraper)** — `$3.00 / 1,000 products` (Apify's free `$5/mo` credit extracts **~1,500+ products/month** at `$0`).

---

## Live Sample Snapshot (Top 10 of 20 — Scraped 2026-12-21)

Full 20-item sample files:
- [`data/oliveyoung_bestsellers_top20_2026-12-21.csv`](data/oliveyoung_bestsellers_top20_2026-12-21.csv)
- [`data/oliveyoung_bestsellers_top20_2026-12-21.json`](data/oliveyoung_bestsellers_top20_2026-12-21.json)

| Rank | Brand | Product | Sale (USD) | Orig (USD) | Discount | Rating | Award |
|---:|---|---|---:|---:|---:|---:|:---:|
| 1 | JUNGSAEMMOOL | ★2026 AWARDS★ Essential Skin Nuder Cushion | $34.92 | $45.00 | -22% | 4.8 | Yes |
| 2 | MEDIHEAL | ★2026 AWARDS★ Essential Mask Sheet 10ea | $13.46 | $27.00 | -50% | 4.9 | Yes |
| 3 | Anua | PDRN Hyaluronic Acid Hydrating Capsule Mist | $37.63 | $81.00 | -54% | 4.8 | — |
| 4 | Anua | PDRN Hyaluronic Capsule 100 Serum Double Set | $45.74 | $95.96 | -52% | 4.8 | — |
| 5 | MEDIHEAL | ★2026 AWARDS★ Toner Pads 100P Double | $33.76 | $47.00 | -28% | 4.9 | Yes |
| 6 | hetras | Hetras Solid Air Freshener 300g (2 Pack) | $21.64 | $22.00 | -2% | 4.8 | — |
| 7 | beplain | ★2026 AWARDS★ Mung Bean pH-Balanced Cleanser | $29.04 | $31.00 | -6% | 4.8 | Yes |
| 8 | JUNGSAEMMOOL | Artist Eye Palette Core (9 Options) | $30.49 | $39.00 | -22% | 4.7 | — |
| 9 | celimax | The Vita A Retinal Shot Tightening Booster 15ml | $17.50 | $24.00 | -27% | 4.7 | — |
| 10 | Centellian24 | Madeca Cream Time Reverse 50ml Double Pack | $39.48 | $88.00 | -55% | 4.8 | — |

---

## Quick Start (Extract Fresh Data Anytime)

### 1. One-Click Web UI (No Code)
Open **[apify.com/monove/oliveyoung-global-scraper](https://apify.com/monove/oliveyoung-global-scraper)**, paste any input recipe below, and export CSV/JSON/Excel:

```json
{
  "mode": "bestsellers",
  "maxItems": 100,
  "includeDetails": false
}
```

Keyword search mode (e.g., PDRN, sunscreen, toner pad):
```json
{
  "mode": "search",
  "keywords": ["pdrn", "sunscreen", "toner pad"],
  "maxItems": 50,
  "includeDetails": false
}
```

### 2. Python (Standard Library Only — Zero Dependencies)
```bash
export APIFY_TOKEN="your_apify_token"
python3 examples/fetch_bestsellers.py --max-items 50 --out kbeauty_top50.csv
```

### 3. cURL / n8n / Make HTTP Request
```bash
curl -X POST "https://api.apify.com/v2/acts/monove~oliveyoung-global-scraper/run-sync-get-dataset-items?token=${APIFY_TOKEN}&memory=1024" \
  -H "Content-Type: application/json" \
  -d '{"mode":"bestsellers","maxItems":50,"includeDetails":false}' \
  -o oliveyoung_top50.json
```

### 4. AI Agents & MCP (Claude, Cursor, ChatGPT)
Add `monove/oliveyoung-global-scraper` to your [Apify MCP Server](https://mcp.apify.com) configuration to query live K-Beauty pricing, discounts, and bestseller rankings directly from your AI agent.

---

## Related Asian Cross-Border E-Commerce Scrapers (`monove`)
- **Korean Reviews + Sponsored/Ad Detector**: [monove/naver-blog-scraper](https://apify.com/monove/naver-blog-scraper) (`$1.20 / 1K`, 256MB browserless, 16-rule 내돈내산 vs 협찬 filter)
- **Japan Resale & Sold Comps**: [monove/mercari-japan-scraper](https://apify.com/monove/mercari-japan-scraper) (`$3.20 / 1K`, active & sold-out comps in JPY/USD/KRW)

## License
MIT (sample schema & helper scripts). Product catalog metadata belongs to its respective rights holders; only publicly visible listings are extracted.
