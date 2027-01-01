# Domain Benchmark Matrices

Use these concrete checklists during **Phase 1 (Intent & Benchmark)** before writing plans or code for any feature in its category.

---

## 1. Quick-Commerce / Fresh Grocery Storefront (Benchmark: Blinkit, Zepto, BigBasket)

| Capability | Must-Have Enterprise Standard | Common Trap to Avoid |
| :--- | :--- | :--- |
| **Product Cards** | One unified card per base item with inline pack-size pills (`250g`, `500g`, `1kg`), discount badge, stable height when added to cart, clear `Add` / `- qty +` stepper. | Rendering 3 separate grid cards for `Tomato 250g`, `500g`, `1kg`, or adding clutter icons (hearts) on tiny mobile cards. |
| **Category Navigation** | Hide empty categories (`count == 0`) automatically unless explicitly flagged `Coming Soon`; smart shortcuts (`Daily Essentials`, `Leafy Greens`, `Seasonal Best`, `Exotics`). | Showing empty categories leading to "No products available right now" dead-ends. |
| **Search** | Exact & prefix matches ranked first -> alias/Hindi-English synonyms -> category match; handle chopped/combo intent accurately; <300ms response. | Naive `ILIKE '%term%'` returning unrelated mix packs above the requested vegetable. |
| **Cart, Cutoff & Checkout** | Clear morning drop cutoff (`Order before 11:00 PM`), transparent bill breakdown (Item Total, Early-Bird/Tier Discount, Delivery Fee, Wallet Deduction vs Net Payable), sticky mobile cart bar that doesn't hide footer/tabs. | Ambiguous totals, missing society/flat guard, or double-order submission on slow network. |
| **Mobile & APK (`390x844`)** | Zero horizontal overflow, thumb-friendly 40px+ tap targets, skeleton loading placeholders, persisted auth session. | Desktop-only spacing or broken web/APK token mismatches. |

---

## 2. Operations Console / Admin ERP (Benchmark: Shopify Admin, Linear, Stripe Dashboard)

| Capability | Must-Have Enterprise Standard | Common Trap to Avoid |
| :--- | :--- | :--- |
| **Navigation & Layout** | Persistent dark or high-contrast sidebar (`256px` / `72px` collapsed), single-active accordion group, explicit `default/hover/expanded/active/focus` CSS, slim scrollbar, route-synced active highlight. | Accordion `<button>` inheriting white background; every submenu expanded at once; unstyled focus states. |
| **Overview Dashboard** | Global reporting period/date picker, KPI cards reconciled 1:1 with chart buckets in local timezone, interactive SVG/chart tooltips & Y-axis ticks, fulfilment donut, neutral zero-alert cards (`amber` ONLY when count > 0), latest 5 records + `View All`. | `Revenue ₹0` vs chart `₹436` UTC/column mismatch; bright yellow warning boxes when alerts are `0`; developer jargon (`Nightly Cron`) or manual trigger buttons cluttering Overview. |
| **High-Volume Tables** | Server-side pagination (`25-50` rows), search/filter without full page reload, bulk actions via **POST JSON batches** keyed by UUID, preserving scroll/filter state. | Loading full 5,000-row catalog in browser startup, or passing 500 UUIDs in GET query strings. |
| **RBAC & Safety** | DB-backed permissions per action (`view`, `stage_draft`, `publish_live`, `refund`), immutable audit logs with before/after snapshots, confirmation dialogs for destructive or batch-dispatch jobs. | Blocking legitimate ops staff due to narrow hardcoded role checks, or allowing unlogged silent overwrites. |

---

## 3. Bulk Data Generators, Import/Export & Media Studio (Benchmark: Airtable, Shopify CSV/Media)

| Capability | Must-Have Enterprise Standard | Common Trap to Avoid |
| :--- | :--- | :--- |
| **Spreadsheet Round-Trip** | Identical schema for Export & Blank Import template; human labels (`Product Name`, `Category Name`, `Visibility`), protected UUID column, header-name mapping (position-independent), auto-SKU/UUID generation, inline preview error fixing + Draft-before-Publish. | Expecting staff to paste internal UUIDs, failing when columns are reordered, parsing Instructions/Lookup sheets as data rows, or overwriting live prices before review. |
| **Bulk Entity Generators** *(e.g. Towers/Flats)* | Live pre-save KPI counts (`Total Floors`, `Total Flats`, `Range`), floor-by-floor preview table, duplicate-safe diff (`X new / Y preserved`), custom formats, skip rules & exceptions, transactional save preserving historical FKs, CSV import/export. | Requiring manual creation of 88+ records one by one, or deleting/recreating IDs that break historical orders/addresses. |
| **Media & Image Studio** | Master prompt consistency (`#F8F5EE`, square 1:1, clean daylight), grouping variants under parent item (`Apply to all packs`), signed CDN/Cloudinary uploads, WebP optimization, background broken-link health scan. | Sending multi-MB base64 blobs via NestJS JSON bodies (`entity too large`) or blocking page load to ping 500 image URLs. |

---

## 4. Residential Logistics & Role-Based Portals (Doorstep Delivery)

| Capability | Must-Have Enterprise Standard | Common Trap to Avoid |
| :--- | :--- | :--- |
| **Hierarchy & Delivery Window** | `Area/Zone -> Cluster -> Society -> Wing -> Floor -> Flat -> Orders`; clean active/inactive flat filtering (inactive hidden from new customer picks, retained for old order records). | Exposing inactive/test societies or flats to customers, or losing historical flat names when edited. |
| **Delivery Runner Portal** | Dedicated focused mobile-first view (no customer storefront distractions), tower/flat grouped manifest, `mark delivered` with photo/OTP/cash note, daily settlement & reconciliation, strictly scoped by `societyScope`. | Letting delivery staff access other societies' orders or burying manifest under complex admin menus. |
