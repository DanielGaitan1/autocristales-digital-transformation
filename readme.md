# Autocristales Gaitán — Digital Transformation & Software Engineering

An evolving real-world business technology project: an operational **AppSheet inventory and quotation system** plus a separate **Django customer catalog prototype**.

> **Project boundaries:** The internal business system is in use; the Django website is a local proof of concept using **synthetic data only**. They are not connected. Screenshots are illustrative and must be reviewed for private information before publication.

## Business problem and impact

The business used to depend on fragmented spreadsheets, warehouse checks, telephone calls and individual supplier price lists to respond to customers. Product availability and supplier pricing took time to verify.

I gathered requirements, modeled the data, built the internal app, iterated with users, and maintained the solution. The application supports approximately **7 internal users** and a catalog of **2,000+ product records**. For common products, quoting can now be completed in seconds; cases requiring supplier confirmation still take longer. Previously, complex requests could require multiple calls and 10–20 minutes.

These figures are operational estimates, not controlled performance benchmarks.

## V1 — Internal operations (in production)

**Stack:** AppSheet, Google Sheets, AppSheet Expressions, Python/Pandas for catalog extraction.

**Core entities:**
- `Stock` — product catalog, quantities, selling prices, supplier prices.
- `Clientes` — customer records (`ID_Cliente` primary key).
- `Cotizaciones` — product and customer references, supplier, adjustments and quotation price.
- `Ventas` — product and customer references, sales amounts, supplier costs and calculated gross profit.

**Verified relationships:** `Cotizaciones.Producto → Stock`, `Cotizaciones.Cliente → Clientes`, `Ventas.Producto → Stock`, `Ventas.Cliente → Clientes`.

**Automation:** On `Ventas_Form` save, an AppSheet action calls `Trigger inventario`, which acts on `LIST([Producto])` in `Stock` and executes `Disminuir Stock`: `[Stock] - 1`.

**Important limitations:** Not every transaction is recorded in the app; physical inventory is reconciled monthly. The decrement action assumes a single unit and currently lacks robust idempotency, concurrency, and cancellation handling. The quotation `App Formula` refers to the live product price, which merits testing for historical price stability. These are documented improvement opportunities, not claims of completed fixes.

**Why AppSheet?** I first prototyped locally with MariaDB and Tkinter. Mobile access, cross-device synchronization, and support for nontechnical users made that approach unsuitable at the time. AppSheet made the operational solution easier to access and maintain.

## Supplier catalog ETL

A separate Python script uses PDF text extraction, regular expressions, and Pandas to clean supplier catalog data into structured CSV records. The source files and exports are not included here. Supplier stock and pricing are **periodic snapshots**, not live availability feeds.

## V2 — Customer catalog (local Django prototype)

The code lives in [`customer-catalog/`](customer-catalog/). This is a **separate public-facing read-only concept**, not a migration or live integration with the internal system.

**Stack:** Python, Django 5.2, Django ORM, SQLite, server-rendered HTML/CSS, JSON endpoint, Django automated tests.

**Features:** Search by product code, description or vehicle; display public prices and illustrative availability; JSON endpoint `GET /api/products/?q=nissan`. Product data is synthetic.

**Architecture:** `Browser → Django URL/view → Django ORM → SQLite`; the website renders HTML on the server and the JSON endpoint responds separately. The website does **not** currently fetch its own API from client-side JavaScript.

**Testing:** Five automated Django tests passing locally (catalog page, search, no matches, unpublished-record exclusion, public API field allowlist).

### Screenshots

Add screenshots **after checking them for personal and commercially sensitive information**:

- `docs/screenshots/customer-catalog-home.png` — local demo homepage.
- `docs/screenshots/customer-catalog-search.png` — filtered search using synthetic items.
- `docs/screenshots/customer-catalog-api.png` — JSON response.
- `docs/screenshots/customer-catalog-tests.png` — passing test runner.

## Planned improvements — not implemented

- Validated export of a customer-safe product catalog from V1.
- Automated import and scheduled synchronization with error handling.
- Historical price snapshots and inventory movement audit trail.
- Authentication only if required by customer-specific functionality.
- More test coverage, CI and a secure cloud deployment.
- A separate, offline machine-learning experiment for demand trends **if suitable historical data can be prepared**.

## Security and privacy

This public repository intentionally excludes production data, real customer or supplier information, prices or commercial agreements, credentials, tokens, `.env` files and production databases. The Django demo uses fabricated sample data. An AppSheet slice is a UI-level projection, **not by itself a substitute for backend access controls**.

## Project status

| Component | Status |
|---|---|
| Internal AppSheet business system | In production |
| PDF/CSV extraction scripts | Existing experimental workflow; format-specific validation required |
| Customer-facing Django demo | Local prototype, not deployed |
| Django automated tests | 5 passed locally |
| Live integration, CI, cloud hosting, ML | Planned / not implemented |
