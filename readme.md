# Autocristales Gaitán | Digital Transformation

**From manual quoting and fragmented records to a working internal operations app — with a separate Django catalog prototype.**

**Project status:** Internal system **in use** · Django catalog **local prototype** · Live integration **not implemented**

## Overview

Autocristales Gaitán is an automotive-glass business. I worked with the team to replace repetitive inventory lookups, supplier calls, and scattered spreadsheets with an internal application supporting daily workflows.

The solution was designed for **7 internal users** and manages **2,000+ product records**. A quotation that previously could take **15+ minutes** can often be prepared in **around 2 minutes or less**, depending on whether the item is in stock or its availability must be confirmed with a supplier. These are practical operational estimates, not controlled performance benchmarks.

**My contribution:** Requirements gathering, data modeling, application configuration, business rules, supplier catalog processing, user feedback, and iterative maintenance.

## 1. The business problem

Before the system, preparing a quotation could require checking separate files, contacting the warehouse or suppliers, and manually calculating costs and final prices. This increased response time and made operational information harder to keep consistent.

**Design goal:** Make product lookup, quoting, sales registration, and basic inventory management usable on multiple devices by nontechnical staff, without interrupting daily operations.

## 2. V1 — Internal operations system (in use)

**Technology:** AppSheet · Google Sheets · AppSheet Expressions · Python-based supplier catalog processing.

I initially explored a **Python/Tkinter + MariaDB** desktop prototype. However, mobile access, multi-location use, simpler updates, and ease of adoption were higher priorities at that stage. AppSheet was a pragmatic choice for the operating environment.

### Core workflows

| Module | Responsibility | Key implementation |
|---|---|---|
| **Stock** | Product catalog, internal quantities, public prices, supplier-specific price fields | Central table with product identifiers and descriptive attributes |
| **Clientes** | Customer and business contact records | Referenced by quotations and sales |
| **Cotizaciones** | Produce quotations with supplier selection and price adjustments | Product/customer references and AppSheet expressions |
| **Ventas** | Register sales and estimate gross profit | Product/customer references and stock-update action |
| **Supplier catalog utilities** | Transform external PDF price/catalog data | Offline Python extraction and CSV preparation |

### Operational data model

The following diagram reflects **confirmed AppSheet `Ref` relationships** in the main operational workflow. It is a conceptual ER diagram, not a claim that Google Sheets enforces SQL foreign-key constraints.

```mermaid
erDiagram
    CLIENTES ||--o{ COTIZACIONES : receives
    CLIENTES ||--o{ VENTAS : makes
    STOCK ||--o{ COTIZACIONES : quoted_in
    STOCK ||--o{ VENTAS : sold_in

    STOCK {
        string ID PK
        string CLAVE
        string Equivale
        string Tono
        string DESCRIPCION
        string Modelo
        int Stock
        decimal Precio_Cliente
        decimal Supplier_Price_Fields
        string Categoria
    }
    CLIENTES {
        string ID_Cliente PK
        string Nombre
        string Negocio_Empresa
        string Telefono
        string Direccion
    }
    COTIZACIONES {
        string ID_Cotizacion PK
        string Producto FK
        string Cliente FK
        date Fecha
        string Proveedor
        decimal Precio_Cliente
        string Tipo_Ajuste
        decimal Valor_Ajuste
        decimal Precio_Final
    }
    VENTAS {
        string ID_Venta PK
        string Producto FK
        string Cliente FK
        date Fecha
        string Proveedor
        decimal Costo_Proveedor
        decimal Monto
        decimal Utilidad
    }
```

**How to read it:** `Stock` and `Clientes` are the central entities. Each quotation or sale references one product and can reference a customer. One product or customer can appear in many quotations and sales. The **FK** labels represent AppSheet references, not database-enforced foreign keys.

**Supporting structures:** `Vehiculos` and `BuscadorClaves` were explored for searching automotive-glass identification keys by vehicle; this module is **not finished**. Imported supplier records such as `Euroglass` are auxiliary data sources, not confirmed SQL foreign-key relationships with `Stock`. Supplier pricing is currently represented by several columns in `Stock`, rather than a normalized supplier-price table.

### Pricing and stock automation

- **Quotation pricing:** A selected product supplies the public base price; AppSheet expressions apply a discount or extra charge to calculate the quoted amount.
- **Supplier cost:** A supplier selection determines which product cost field is used. Some imported supplier lists are **periodic snapshots**, not live availability information.
- **Estimated gross profit:** A sale calculates `Amount - Supplier Cost`. This is not full net profit after all business expenses.
- **Inventory update:** Saving the sales form invokes an AppSheet action that identifies the referenced product and reduces its `Stock` value by **one unit**.

This workflow helped the team work faster but has known boundaries: it assumes one unit per sale, does not provide verified protection against repeated form edits or concurrent updates, and depends on staff recording sales consistently. Physical inventory counts and manual corrections are still part of the process.

### V1 screenshots

*These screenshots show the internal application. Review images for confidential information before sharing the repository.*

| App launch | Main menu | Product search |
| :---: | :---: | :---: |
| <img src="Inicio.jpeg" width="220" alt="Internal app launch"> | <img src="menuStock.jpeg" width="220" alt="Internal main menu"> | <img src="search2.jpeg" width="220" alt="Product search"> |

| Product details | Sales dashboard | Quotation interface |
| :---: | :---: | :---: |
| <img src="details.jpeg" width="220" alt="Product details"> | <img src="dashboard.jpeg" width="220" alt="Sales dashboard"> | <img src="cotizacion2.jpeg" width="220" alt="Quotation workflow"> |

### Additional operational screenshots

| Quotation record | Analytics detail | Navigation and search |
| :---: | :---: | :---: |
| <img src="cotizacion.jpeg" width="220" alt="Internal quotation record"> | <img src="dashboard2.jpeg" width="220" alt="Operational reporting detail"> | <img src="side.jpeg" width="220" alt="Internal navigation"> |

`search.jpeg` is also retained in the repository as an additional view of the internal search workflow.

## 3. Supplier catalog processing (offline ETL)

I developed Python-based utilities to extract product identifiers and vehicle/application information from supplier PDF catalogs, clean the resulting records, and prepare structured CSV files for review and import.

**Pipeline:** `Supplier PDF → Python extraction/parsing → Cleaning and normalization → CSV → Reviewed import`

This is a **manual/offline workflow**, not a scheduled real-time supplier integration. Supplier formats differ, and parsed data needs validation before business use. Real supplier files are intentionally excluded from this public repository.

## 4. V2 — Customer-facing catalog (Django prototype)

To explore a code-based extension without disrupting V1, I built a separate local prototype with **Python, Django, Django ORM, SQLite, server-rendered HTML/CSS, and a read-only JSON API**.

### Django Catalog — Screenshots

The customer-facing catalog is a local Django prototype using synthetic data.

| Homepage | Product Catalog | Search Results |
| :---: | :---: | :---: |
| <img src="customer-catalog/docs/img/Autocristales%20Local%20view.png" width="300"> | <img src="customer-catalog/docs/img/Local%20view.png" width="300"> | <img src="customer-catalog/docs/img/localview3.png" width="300"> |

**Backend:** Python · Django · SQLite  
**API:** `GET /api/products/?q=nissan`  
**Automated tests:** 5 passing

| Feature | Status |
|---|---|
| Search products by code, description, or vehicle | Implemented in prototype |
| Product model and SQLite persistence | Implemented in prototype |
| `GET /api/products/?q=nissan` returning JSON | Implemented in prototype |
| Synthetic demonstration products | 6 records |
| Automated tests | 5 passed locally |
| Connection to V1 inventory | Not implemented |
| Customer accounts, production deployment | Not implemented |

```mermaid
flowchart LR
    B[Browser] --> U[Django URL routing]
    U --> V[Catalog view and search logic]
    V --> O[Django ORM]
    O --> DB[(SQLite demo database)]
    V --> H[Server-rendered HTML]
    V --> J[JSON API response]
```

The HTML page and JSON API are **two separate server responses**. The webpage does not currently call its own API from client-side JavaScript. All demo prices and availability values are **fabricated**; they are not synchronized with real inventory.

**Explore the source and setup instructions:** [`customer-catalog/`](customer-catalog/).

### Prototype screenshots

The working local prototype has been validated with six synthetic products, a product search page, and a JSON response. Screenshots of the prototype are stored locally and will be added to the repository after verifying that they contain no sensitive content. The V2 screenshots are intentionally not linked here until their files have been copied into the repository.


## 5. V1 vs. V2 — Engineering concepts

| Working V1 concept | Software engineering equivalent / V2 direction |
|---|---|
| Google Sheets data tables | Relational persistence; SQLite in the local V2 prototype |
| AppSheet `Ref` columns | Entity relationships; Django model relationships where appropriate |
| AppSheet expressions | Explicit backend business logic and validated calculations |
| AppSheet actions | Application workflows / backend operations |
| AppSheet slices | UI projections; **not sufficient by themselves for data security** |
| Python PDF parsing | Offline ETL and data validation |
| Manual catalog search / quotation UI | Django search interface and JSON endpoint |

**Important:** This table compares concepts; it does **not** mean V1 was rewritten in Django or that V2 already implements all of these behaviors.

## 6. Trade-offs and next engineering steps

The original design prioritized rapid deployment, accessibility and adoption. A future production-grade system would need to address:

1. **Data integrity:** validated quantities, prevention of negative inventory, duplicate-submit protection, and auditable stock movements.
2. **Transaction consistency:** atomic stock updates and clear handling of edits, cancellations, and concurrent sales.
3. **Normalization:** a separate `Suppliers` / `SupplierPrices` structure instead of many supplier-specific columns.
4. **Historical accuracy:** explicit price snapshots so later catalog changes do not alter past quotations.
5. **Secure integration:** a reviewed, minimal export of customer-safe data; authorization and access controls where required.
6. **Reliability:** automated ETL validation, broader tests, CI, logging, and safe deployment procedures.

**Proposed migration strategy:** Preserve the working internal system → define a clean public product schema → validate/sanitize exports → build automated synchronization → test inventory and pricing correctness → deploy only when security and reliability requirements are met.

## 7. Project status and scope

| Component | Current status |
|---|---|
| Internal quoting/inventory/sales application | **In use** |
| Supplier PDF-to-CSV extraction | Existing offline utility; requires format-specific review |
| Vehicle-key lookup module | Incomplete / experimental |
| Django customer catalog | Local prototype with synthetic records |
| Django automated tests | 5 passed locally |
| Production API integration, cloud hosting, ML-based predictions | **Not implemented** |

## Privacy

The code demo uses fictional sample products. Do not upload actual customer records, private supplier cost lists, business credentials, or production databases. Public repositories and screenshots should be reviewed before publication.

---

**Key takeaway:** This project combines real operational problem-solving with an incremental move toward software engineering practices, without overstating the completeness of the newer prototype.
