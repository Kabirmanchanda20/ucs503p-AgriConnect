# AgriConnect

<p align="center">
  <img alt="AgriConnect typing tagline" src="https://readme-typing-svg.demolab.com?font=Poppins&weight=600&size=22&duration=2800&pause=900&color=22C55E&center=true&vCenter=true&width=780&lines=Direct+market+access+for+farmers.;Live+mandi+prices+before+you+sell.;Grounded+Kisan+advice+you+can+cite.;Sub-2s+WebRTC+voice+negotiation.;Multimodal+AI+crop+photo+verification." />
</p>

<p align="center">
  <img alt="CI" src="https://img.shields.io/github/actions/workflow/status/Kabirmanchanda20/ucs503p-AgriConnect/ci.yml?branch=master&label=CI&logo=githubactions&logoColor=white" />
  <a href="https://ucs503p-agri-connect-dusky.vercel.app/"><img alt="Vercel Live" src="https://img.shields.io/badge/Vercel-Live_Frontend-black?logo=vercel&logoColor=white" /></a>
  <a href="https://ucs503p-agriconnect.onrender.com/health"><img alt="Render Live" src="https://img.shields.io/badge/Render-Live_API-46E3B7?logo=render&logoColor=black" /></a>
  <img alt="Tests" src="https://img.shields.io/badge/Tests-421%2F421_Passing-brightgreen?logo=vitest&logoColor=white" />
  <img alt="Node 24+" src="https://img.shields.io/badge/Node-24+-339933?logo=nodedotjs&logoColor=white" />
  <img alt="Next.js 16" src="https://img.shields.io/badge/Next.js-16_App_Router-black?logo=nextdotjs" />
  <img alt="Express 5" src="https://img.shields.io/badge/Express-5.2-000000?logo=express&logoColor=white" />
  <img alt="Supabase" src="https://img.shields.io/badge/Supabase-PostgreSQL_17-3FCF8E?logo=supabase&logoColor=white" />
  <img alt="Gemini AI" src="https://img.shields.io/badge/AI-Gemini_3.6_Flash-blue?logo=google&logoColor=white" />
  <img alt="Locales" src="https://img.shields.io/badge/i18n-13_Indian_Locales-orange" />
</p>

<p align="center"><strong>Smart Farm-to-Market Marketplace, Mandi Price Intelligence & Multilingual Crop Advisory Platform</strong></p>
<p align="center">UCS503 — Software Engineering Lab · Thapar Institute of Engineering & Technology (TIET), Patiala</p>

<p align="center">
  <a href="https://ucs503p-agri-connect-dusky.vercel.app/"><strong>🌐 Live Web App</strong></a> ·
  <a href="https://ucs503p-agriconnect.onrender.com/health"><strong>⚡ Live API</strong></a> ·
  <a href="#-ucs503-end-semester-project-report--academic-deliverables"><strong>📑 Final Report</strong></a> ·
  <a href="#-key-features"><strong>⭐ Key Features</strong></a> ·
  <a href="#-architecture--data-flow"><strong>🏗️ Architecture</strong></a> ·
  <a href="#-quality-assurance--multi-layer-test-verification"><strong>🧪 QA & Tests</strong></a>
</p>

---

> 🚀 **Live Production Deployment:**  
> - **Web Application (Vercel Global Edge CDN):** [https://ucs503p-agri-connect-dusky.vercel.app](https://ucs503p-agri-connect-dusky.vercel.app/)  
> - **Backend Web Service (Render Containerized PaaS):** [https://ucs503p-agriconnect.onrender.com](https://ucs503p-agriconnect.onrender.com)  
>   - Container Health Probe: [`GET /health`](https://ucs503p-agriconnect.onrender.com/health) · Database Readiness: [`GET /ready`](https://ucs503p-agriconnect.onrender.com/ready)  
> - **Cloud Database & Object Storage (Supabase):** PostgreSQL 17 via AWS Sydney IPv4 Pooler + S3 `listings` bucket  
>  
> 📑 **UCS503 End-Semester Project Report:**  
> - **Submission-Ready Report (PDF):** [`project-report-final/AgriConnect_UCS503_Project_Report.pdf`](project-report-final/AgriConnect_UCS503_Project_Report.pdf) *(21 pages · IEEE 830 SRS · 12 B&W UML/DFD diagrams · Thapar format)*  
> - **Editable Word Source (DOCX):** [`project-report-final/AgriConnect_UCS503_Project_Report.docx`](project-report-final/AgriConnect_UCS503_Project_Report.docx)  
> - **Report Directory & Generation Scripts:** [`project-report-final/`](project-report-final/)  
>  
> 🔑 **Instant Demo Credentials:**  
> - **Farmer (Kabir):** `kabir.manchanda@demo.agriconnect.local` / `Demo@AgriConnect1`  
> - **Buyer (Aman):** `aman.singh@demo.agriconnect.local` / `Demo@AgriConnect1`  
> - **Admin:** `admin@agriconnect.local` / `Demo@AgriConnect1`  
> *(Local dev: UI → `http://localhost:3000` · API → `http://localhost:5001/health`)*

| | |
|---|---|
| **Project Name** | **AgriConnect** — Smart Farm-to-Market & Multilingual Advisory Platform |
| **Course** | UCS503 — Software Engineering Lab · Evaluated by **Mr. Hardik** |
| **Team** | **Kabir Manchanda (1024030415)** — Senior Technical, Backend & DevOps Lead<br/>**Manbhav Kumar Terry (1024030427)** — Frontend UI/UX & Quality Lead |
| **Application Code** | [`code/AgriConnect/`](code/AgriConnect/) (Backend: Express 5 · Frontend: Next.js 16) |
| **Final Report** | [`project-report-final/AgriConnect_UCS503_Project_Report.pdf`](project-report-final/AgriConnect_UCS503_Project_Report.pdf) |
| **Weekly Journals** | [Kabir Manchanda (Weeks 1–10)](journals/1024030415-Kabir%20Manchanda/) · [Manbhav Kumar Terry (Weeks 1–10)](journals/1024030427-Manbhav%20Kumar%20Terry/) |

---

## Contents

- [⭐ Key Features](#-key-features)
- [📑 UCS503 End-Semester Project Report](#-ucs503-end-semester-project-report--academic-deliverables)
- [🏗️ Architecture & Data Flow](#-architecture--data-flow)
- [👥 User Roles & Permissions](#-user-roles--permissions)
- [🧪 Quality Assurance & Multi-Layer Test Verification](#-quality-assurance--multi-layer-test-verification)
- [🚀 Quick Start & Local Setup](#-quick-start--local-setup)
- [🌐 Cloud Infrastructure & DevOps](#-cloud-infrastructure--devops)
- [📁 Repository Structure](#-repository-structure)
- [🔒 Security & Architectural Governance](#-security--architectural-governance)

---

## ⭐ Key Features

### 1. 🌾 Direct Farm-to-Buyer Marketplace
- **Produce Listings with High-Res Media:** Farmers publish crop type, variety, harvest date, location, quantity, and unit price with real-time photo uploads.
- **AI Visual Crop Photo Verification (Gemini 3.6 Flash):** Multimodal inspection engine inspects uploaded image binary buffers directly in memory before persisting to Supabase Storage. Strictly blocks cross-crop mismatches (e.g. uploading citrus fruit for green peas or wheat for dragon fruit) and non-agricultural spam with `400 PHOTO_CROP_MISMATCH`.
- **Farmer Listing Deletion & Status Filtering:** Farmers can permanently remove listings with a modal confirmation (`ConfirmDeleteModal`); dedicated inventory desk includes tab filters (`Active`, `Sold Out`, `Deleted`).
- **Automated Depleted Stock Delisting:** Backend marketplace discovery query automatically filters out depleted inventory (`quantityAvailable: { gt: 0 }` & `status: 'ACTIVE'`), preventing buyers from purchasing already exhausted crops.
- **Controlled Form Input Retention:** Form inputs are backed by controlled React state, preserving 100% of entered fields when validation errors occur and completely eliminating accidental form wiping.
- **Inventory-Safe Atomic Transactions:** Database transactions decrement available quantity atomically so concurrent buyers cannot oversell the same harvest lot.
- **Visible Order Lifecycle State Machine:** `pending → accepted → confirmed → fulfilled` (or `cancelled`) — every status transition is role-gated, audited, and logged.
- **19 Verified Seed Agricultural Crops:** Pre-seeded across all 6 major Indian agricultural categories (Grains, Pulses, Vegetables, Fruits, Spices, Oilseeds) with authentic, verified imagery.

### 2. 📈 Live Mandi Price Intelligence & Analytics
- **Live Agmarknet / data.gov.in Feed:** Farmers see official wholesale market rates across mandis on `/market-prices` before negotiating farm-gate offers.
- **Dynamic 90-Day Price History Bar Chart:** Interactive data visualization with dynamic Y-axis bounds, horizontal reference gridlines, direct bar price tags (₹/kg), 90-day trend summary stat cards (`Latest avg`, `90-day range`, `90-day trend`), and 13-locale date formatting.
- **Buyer Produce Alerts:** Automated standing crop/state notifications immediately alert interested buyers when matching produce is listed.
- **Price Transparency Metric:** Directly bridges the information asymmetry between farm-gate intermediaries and APMC wholesale price levels.

### 3. 🤝 B2B Produce Bidding Negotiation & Dedicated Desks
- **Direct Listing Bids & Counter-Offers:** Buyers submit custom price/unit bids directly on active listings; farmers review, accept, counter-offer with revised pricing, or reject.
- **Dedicated Negotiation Desks (`/buyer/bids` & `/farmer/bids`):** Role-specific workspaces with status filtering (`All`, `Action Needed`, `Under Review`, `Accepted`, `Closed`) and quick-entry dashboard summary pills.
- **Live Mandi Fairness Indicators:** Dynamic benchmark chips evaluate offers against wholesale mandi rates (`+X% above market`, `Competitive offer`, `below mandi warning`).
- **Atomic Order Conversion & Stock Reservation:** Bid acceptance automatically decrements listing inventory and generates a `pending` order in an interactive database transaction.
- **Anti-Disintermediation Contact Guard:** Bid notes, chat messages, and listing descriptions automatically scan and reject phone numbers, emails, and UPI handles (`CONTACT_INFO_BLOCKED`).

### 4. 📞 Real-Time WebRTC Voice Calling & Order Chat
- **Sub-2s WebRTC Audio Calling:** In-app peer-to-peer audio calls with pre-warmed mic hardware, standard acoustic filters (`echoCancellation`, `noiseSuppression`, `autoGainControl`), layout-rendered audio tag (`sr-only`), and `sendrecv` full-duplex transmission.
- **Clean Ringtone Teardown:** Centralized singleton `RingtoneManager` ensures instant (0ms) audio cutoff on Accept or Cancel across both caller and callee.
- **Dual-Broadcast Signaling Redundancy:** Socket.io gateway broadcasts signaling events (`call:incoming`, `call:accepted`, `call:ended`) simultaneously to the order room (`order:${id}`) and personal user rooms (`user:${id}`), ensuring calls connect even when navigating away from the order page.
- **Global Incoming Call Modal (`GlobalIncomingCall.tsx`):** Floating incoming call card mounted globally in `AppShell` with dual-tone telephone synthesis via the browser Web Audio API.
- **Missed Call Notification Engine:** Automatically records missed call alerts in the database on 30s call timeouts or caller cancellations.
- **Order-Scoped Real-Time Chat:** REST + Socket.io with live typing indicators tied directly to active orders.

### 5. 🔒 Escrow-Style Payments Buyers & Farmers Can Trust
- **Multi-Rail Indian Payment Methods:** UPI, debit/credit cards, net banking, and Cash on Delivery (COD).
- **Celebratory COD Confirmation Modal (`CodConfirmationModal.tsx`):** Explicit order confirmation, exact cash amount due, and doorstep delivery guidance (*"Please keep exact cash ready upon delivery"*).
- **Server-Verified Escrow Protection:** Gateway holds only release after Razorpay signature read-back or signed webhooks; client-side manipulation cannot mark an order paid.
- **Automated Refund Paths:** Unwinds escrow hold on cancellation and auto-releases funds upon order fulfillment.

### 6. 🌱 Grounded Kisan — Multilingual AI Advisory Engine
- **Curated Agricultural Knowledge Base with Source Citations:** Dual-mode assistant provides marketplace navigation and agronomic guidance with **explicit source citations** to prevent hallucinations.
- **Confidence-Based Refusal:** If retrieved agricultural context is insufficient, Kisan explicitly refuses to speculate rather than inventing unverified chemical or pesticide dosages.
- **Agronomist Escalation Queue:** High-stakes pesticide, toxicity, and crop disease questions automatically route to a seeded `AGRONOMIST` queue.
- **Profile-Aware Weather Context:** Live weather outlook (OpenWeatherMap API) displayed in the header and incorporated into advisory context.
- **Spoken Voice Answers (TTS):** Integrated Gemini Text-to-Speech enables farmers to listen to guidance aloud while working in the field.

### 7. 🌍 Built for Indian Agriculture (13 Indian Locales & Accessibility)
- **13 Regional Languages:** English, Hindi (हिंदी), Punjabi (ਪੰਜਾਬੀ), Bengali (বাংলা), Tamil (தமிழ்), Telugu (తెలుగు), Marathi (मराठी), Gujarati (ગુજરાતી), Kannada (ಕನ್ನಡ), Malayalam (മലയാളം), Odia (ଓଡ଼ିଆ), Assamese (অসমীয়া), and Urdu (اردو) with **full Right-to-Left (RTL) layout support**.
- **Frame-1 Synchronous Session Hydration:** Caches validated profile in client storage, eliminating the 1-second unauthenticated button flash on page refresh.
- **Optimized Google Fonts Delivery:** Migrated 10 regional fonts to CDN `@import` with `display=swap`, slashing Next.js production build time from ~2.5 minutes down to **3.7 seconds** with zero layout shift.
- **Intelligent Crop-to-Category Auto-Selection:** Word-boundary tokenized dictionary automatically categorizes vernacular crop names (e.g. `gehu` → `Grains`, `tamatar` → `Vegetables`).

---

## 📑 UCS503 End-Semester Project Report & Academic Deliverables

AgriConnect includes a complete, submission-ready academic project report prepared for the **Computer Science and Engineering Department, Thapar Institute of Engineering & Technology (TIET), Patiala**, evaluated by **Mr. Hardik** (November 2026).

The report strictly mirrors the official university syllabus template and visual design standards, containing **21 pages** with complete IEEE 830 SRS, 16 functional requirements, 6 agile story cards, 8 test cases, and **12 formal Black & White UML/DFD diagrams**:

| Section Number | Syllabus Section Name | Key Contents & Engineering Deliverables |
|---|---|---|
| **Cover & TOC** | **Cover Page & Table of Contents** | Official TIET crest, student metadata, group allocation, formal 3-column TOC with exact page numbers (Pages 1–21). |
| **1.0** | **1. Project Selection Phase** | **1.1 Software Bid:** Problem statement, target users, deliverables, COCOMO II effort estimation, risk mitigation matrix.<br/>**1.2 Project Overview:** Agricultural direct-trade architecture, APMC pipeline, Grounded Kisan AI. |
| **2.0** | **2. Analysis Phase** | **2.1 Use Cases:** 12 application use case inventories across Farmer, Buyer, Admin, Gemini AI, and APMC.<br/>**2.1.1 Use-Case Diagrams:** Unified UML Use Case Diagram (`Figure 2.1`).<br/>**2.1.2 Use Case Templates:** Detailed workflows for produce listing and B2B voice bidding.<br/>**2.2 Activity & Swimlane Diagrams:** 4 architectural swimlanes (`Figure 2.2`): Farmer, Next.js, Express, Supabase.<br/>**2.3 Data Flow Diagrams:** DFD Level 0 Context (`Figure 2.3`), DFD Level 1 System Decomposition (`Figure 2.4`), DFD Level 2 Listing Verification (`Figure 2.5`).<br/>**2.4 SRS (IEEE 830 Format):** 16 functional requirements matrix (REQ-F-01 to REQ-F-16), measurable NFRs, security constraints.<br/>**2.5 User Stories & Story Cards:** 6 agile story cards with testable acceptance criteria. |
| **3.0** | **3. Design Phase** | **3.1 Class Diagram:** Domain, controller, and service classes with attributes, methods, visibilities, and multiplicities (`Figure 3.1`).<br/>**3.2 Sequence Diagrams:** Case 1 Produce Listing & Vision Verification (`Figure 3.2`), Case 2 B2B Negotiation & Order Conversion (`Figure 3.3`).<br/>**3.3 Collaboration Diagrams:** Case 1 Dynamic Listing (`Figure 3.4`), Case 2 B2B Bidding Desk (`Figure 3.5`).<br/>**3.4 State Chart Diagrams:** Produce Listing Lifecycle and B2B Order Lifecycle state machines (`Figure 3.6`). |
| **4.0** | **4. Implementation** | **4.1 & 4.2 Component & Deployment Diagrams:** Layered component architecture and physical deployment topology (`Figure 4.1`).<br/>**4.3 Screenshots:** Landing page (`Fig 4.3`), Marketplace (`Fig 4.4`), Live Mandi Portal (`Fig 4.5`), Dynamic 90-Day Price Chart (`Fig 4.6`), B2B Bidding Desk (`Fig 4.7`). |
| **5.0** | **5. Testing** | **5.1 Test Plan:** Scope, environment, levels, defect classification.<br/>**5.2 Test Cases:** 8 comprehensive test cases across auth, vision AI, WebRTC, escrow, and auto-delisting.<br/>**5.3 Test Reports by Peers:** Remediation log covering 4 peer audit findings and quality sign-off with 323 passing automated tests. |

- **PDF Report:** [`project-report-final/AgriConnect_UCS503_Project_Report.pdf`](project-report-final/AgriConnect_UCS503_Project_Report.pdf)
- **Word Document:** [`project-report-final/AgriConnect_UCS503_Project_Report.docx`](project-report-final/AgriConnect_UCS503_Project_Report.docx)
- **Diagram Generator:** [`project-report-final/generate_report_diagrams.py`](project-report-final/generate_report_diagrams.py)
- **Report Builder:** [`project-report-final/build_agriconnect_report.py`](project-report-final/build_agriconnect_report.py)
- **PDF Exporter:** [`project-report-final/export_pdf.py`](project-report-final/export_pdf.py)

---

## 🏗️ Architecture & Data Flow

AgriConnect is designed with a strict multi-tier, decoupled architecture separating client rendering, gateway communication, domain logic, and cloud persistence.

### System Architecture Topology

```mermaid
flowchart TD
    subgraph ClientLayer["Client Tier (Vercel Global Edge CDN)"]
        UI["Next.js 16 App Router\n(React 19, Tailwind CSS, 13 Locales)"]
        WebAudio["Web Audio API\n(Dual-Tone Ringtone)"]
        WebRTCClient["WebRTC MediaStream\n(Sub-2s P2P Voice)"]
        ClientStorage["Synchronous Token Store\n(Frame-1 Hydration)"]
    end

    subgraph GatewayLayer["Gateway & Security Tier"]
        WSS["WebSocket Gateway\n(Socket.io Dual-Room Signaling)"]
        REST["Express 5.2.1 REST API\n(JWT Auth + HttpOnly Refresh)"]
        ContactGuard["Anti-Disintermediation Guard\n(Blocks PII / Phone / UPI)"]
        RateLimiter["Rate Limiter & CORS Guard\n(Vercel Edge Whitelisting)"]
    end

    subgraph ServiceLayer["Application Logic Tier"]
        ListingService["Listings Engine\n(Auto Zero-Quantity Delisting)"]
        BiddingDesk["B2B Bidding Desk\n(Fairness Chips & Counter-Offers)"]
        EscrowEngine["Escrow Payment Engine\n(Razorpay Webhooks + COD)"]
        KisanRAG["Grounded Kisan RAG Engine\n(Source Citing & Refusal)"]
    end

    subgraph ExternalServices["External APIs & AI Services"]
        GeminiVision["Google Gemini 3.6 Flash\n(Multimodal Produce Verification)"]
        Agmarknet["Agmarknet / data.gov.in\n(Live Mandi Price Pipeline)"]
        WeatherAPI["OpenWeatherMap API\n(Localized Crop Weather)"]
        TTS["Gemini Spoken TTS\n(Audio Advisory)"]
    end

    subgraph DataLayer["Cloud Persistence Tier (Supabase)"]
        Pooler["IPv4 Connection Pooler\n(AWS Sydney ap-southeast-2)"]
        Postgres[("Supabase PostgreSQL 17\n(Prisma ORM, ACID Transactions)")]
        Storage["Supabase S3 Storage\n(Verified Listings Media)"]
    end

    UI -->|REST HTTPS| REST
    UI -->|WSS Events| WSS
    WebRTCClient <-->|ICE / SDP Signaling| WSS

    REST --> RateLimiter --> ContactGuard
    ContactGuard --> ListingService
    ContactGuard --> BiddingDesk
    ContactGuard --> EscrowEngine
    ContactGuard --> KisanRAG

    ListingService -->|In-Memory Buffer| GeminiVision
    ListingService --> Storage
    ListingService --> Pooler
    BiddingDesk --> Pooler
    EscrowEngine --> Pooler
    KisanRAG --> Agmarknet
    KisanRAG --> WeatherAPI
    KisanRAG --> TTS

    Pooler --> Postgres
```

### Produce Listing & Order State Transitions

```mermaid
stateDiagram-v2
    [*] --> DRAFT: Farmer starts listing
    DRAFT --> VERIFYING: Upload photo
    VERIFYING --> DRAFT: Gemini Vision Mismatch (400)
    VERIFYING --> ACTIVE: Gemini Verified / Stock Available
    ACTIVE --> DEPLETED: Quantity reaches 0 (Auto-Delisted)
    ACTIVE --> DELETED: Farmer deletes listing (Soft Delete)
    
    state "Order Lifecycle" as Orders {
        [*] --> PENDING: Buyer places order / Accepts bid
        PENDING --> ACCEPTED: Farmer approves order
        ACCEPTED --> CONFIRMED: Escrow paid / COD verified
        CONFIRMED --> FULFILLED: Farmer delivers produce
        PENDING --> CANCELLED: Buyer / Farmer cancels
        ACCEPTED --> CANCELLED: Order cancelled (Auto-refund)
    }
```

---

## 👥 User Roles & Permissions

| Role | Interface Portal | Primary Capabilities & Invariants | Security Governance |
|---|---|---|---|
| **🌾 Farmer** | `/farmer/dashboard`<br/>`/farmer/listings`<br/>`/farmer/bids` | • Publish crop listings with photo upload<br/>• Delete listings via `ConfirmDeleteModal`<br/>• Manage inventory across `Active`, `Sold Out`, `Deleted` tabs<br/>• Review, counter-offer, accept, or reject B2B buyer bids<br/>• Accept/reject orders, approve fulfillment, inspect mandi prices | • Ownership validation (`ensureFarmerOwnsListing`)<br/>• Soft deletion preserves historical order integrity<br/>• Restricted from buying own produce |
| **🛒 Buyer** | `/marketplace`<br/>`/buyer/dashboard`<br/>`/buyer/bids` | • Discover produce listings with crop/category/state filters<br/>• Submit custom price/unit bids directly on active listings<br/>• Execute inventory-safe checkout via Escrow or COD<br/>• Engage in order-scoped chat and sub-2s WebRTC voice calls | • Stock-guarded purchases prevent overselling<br/>• Anti-disintermediation filters block external phone/email/UPI<br/>• Verified payment state machine |
| **🛡️ Admin** | `/admin/users`<br/>`/admin/listings`<br/>`/admin/audit` | • User verification, suspension, and reinstatement<br/>• Listing content moderation and manual delisting<br/>• Platform-wide GMV, revenue, and active trade analytics<br/>• Attributed security audit log inspection | • Role-gated via `ROLE_ADMIN` middleware<br/>• Suspended accounts instantly blocked (`403 ACCOUNT_SUSPENDED`) |
| **🔬 Agronomist** | `/agronomist/escalations` | • High-stakes advisory queue for toxicity, chemical dosage, and disease asks<br/>• Manual agronomic review and farmer escalation resolution | • Specialized advisory role avoiding unverified automated advice |
| **👁️ Guest** | `/`, `/marketplace` | • Browse active marketplace listings and live mandi benchmarks | • PII and farmer contact details masked<br/>• Write actions require authenticated session |

---

## 🧪 Quality Assurance & Multi-Layer Test Verification

AgriConnect has been subjected to a rigorous, full-platform quality assurance audit covering unit domain logic, AST localization compliance, strict 13-locale layout stability, REST API contracts, cloud database persistence, anti-bypass security filters, peer-to-peer WebRTC calls, B2B price negotiation edge cases, and grounded AI advisory accuracy.

> **Audit Status:** **421 / 421 Checks Passed (100% Pass Rate · 0 Failures)** across all layers.

### Empirical Test Execution Matrix

| Test Suite / Engineering Domain | Command & Tooling | Scope & Invariants Evaluated | Empirical Result |
|---|---|---|:---:|
| **Backend Unit & Domain Logic** | `npm test` (`vitest run`) | Order state machine, stock reservation, auth tokens, review scoring, TTS synthesis | **19 files · 183 / 183 passed (100%)** |
| **AI Visual Crop Photo Verification** | `npx vitest run tests/crop-photo-verification.test.ts` | Gemini Vision multimodal produce match, spam detection, offline fallback | **4 / 4 passed (100%)** |
| **Frontend Screen & Unit Tests** | `npm test` (`vitest run`) | Role dashboards, order lifecycle, listing cards, delete controls, auth context | **17 files · 140 / 140 passed (100%)** |
| **AST Hardcoded String Scanner** | `tests/no-hardcoded-strings.test.ts` | AST traversal over all TSX components; 0 untranslated Latin text or hardcoded attributes | **0 AST Violations (100% Compliant)** |
| **13-Locale Translation Parity** | `tests/i18n-parity.test.ts` | Validates identical key hierarchies and placeholder tokens across EN and 12 Indic languages | **50 / 50 passed (100%)** |
| **Text Expansion & Width Budget** | `tests/i18n-width-budget.test.ts` | Tests long Indic translations against container width budgets to prevent UI wrapping/overflow | **39 / 39 passed (100%)** |
| **B2B Negotiation Edge-Case Suite** | `npm run smoke:bids` | 10 invariant sections: boundary prices, negative bids, contact evasion, counter-offers, auto-order conversion | **40 / 40 passed (100%)** |
| **REST API Contract & RBAC Smoke** | `npx tsx scripts/api-endpoint-smoke.ts` | 32 endpoints: Public routes, Authenticated Farmer/Buyer routes, negative 401/403 RBAC checks | **32 / 32 passed (100%)** |
| **Grounded Kisan AI Evaluation** | `npm run eval:grounded` | 30 benchmark agronomy cases: citation grounding, confidence refusal, agronomist queue escalation | **30 / 30 passed (100.0% Accuracy)** |
| **Live Cloud CRUD Lifecycle** | `npx tsx scripts/integration-crud-check.ts` | Live Supabase DB: Registration → Listing → Photo Upload → Order → Chat → Logistics → Review | **100% Passed (All Assertions Green)** |
| **Anti-Bypass & Escrow Security** | `npm run smoke:antibypass` | Regex/phonetic contact leak detection in chat/order copy; escrow hold/release lifecycle | **100% Passed** |
| **WebRTC Voice Signalling Smoke** | `npm run smoke:calls` | Socket.io WebRTC handshake, ICE relays, caller identity privacy masking, concurrency locks | **100% Passed** |
| **Production Build Compilation** | `npm run build` (`next build`) | Full production compilation across 26 App Router routes (completed in 3.7s) | **26 / 26 routes compiled cleanly** |
| **Strict TypeScript Typecheck** | `npm run typecheck` (`tsc --noEmit`) | Strict compiler validation across backend Express modules and frontend Next.js App Router | **0 Diagnostics** |
| **Static Code Analysis & Lint** | `npm run lint` (`eslint .`) | Clean static analysis, React hooks rules, and security formatting | **0 Errors · 0 Warnings** |

### How to Run the Test Suites

```bash
# 1. Full Backend Verification (Unit Tests + Typecheck + Lint)
cd code/AgriConnect/backend
npm run typecheck
npm run lint
npm test

# 2. Specialized Smoke & Edge-Case Suites (Backend)
npm run smoke:bids         # B2B negotiation edge cases (40/40)
npm run smoke:antibypass   # Anti-disintermediation contact blocking
npm run smoke:calls        # WebRTC voice call signaling
npm run eval:grounded      # Grounded Kisan advisory evaluation (30/30)

# 3. Live Cloud Integration Checks (Requires running backend on port 5001)
npx tsx scripts/api-endpoint-smoke.ts
npx tsx scripts/integration-crud-check.ts

# 4. Full Frontend Verification (Screen Tests + i18n AST Linter + Typecheck + Build)
cd code/AgriConnect/frontend
npm run typecheck
npm run lint
npm test
npm run build
```

---

## 🚀 Quick Start & Local Setup

### Prerequisites

- **Node.js 24+** and **npm**
- **Git**
- Supabase Project (PostgreSQL 17 + Storage bucket `listings`), or local Docker PostgreSQL

### 1. Backend Setup

```bash
cd code/AgriConnect/backend
copy .env.example .env          # macOS/Linux: cp .env.example .env
```

Configure key environment variables in `.env` (`DATABASE_URL`, `DIRECT_URL`, `SUPABASE_*`, `JWT_SECRET`, `ENCRYPTION_KEY`, `ADMIN_SEED_EMAIL`, `ADMIN_SEED_PASSWORD`).

```bash
npm ci
npm run prisma:generate
npm run prisma:migrate          # or: npm run prisma:deploy:pooler
npm run prisma:seed
npm run dev
```

*Backend runs on `http://localhost:5001` · Health check: `http://localhost:5001/health`*

### 2. Frontend Setup

```bash
cd code/AgriConnect/frontend
copy .env.example .env.local    # macOS/Linux: cp .env.example .env.local
```

Set `NEXT_PUBLIC_API_BASE_URL=http://localhost:5001` (no trailing slash).

```bash
npm ci
npm run dev
```

*Frontend runs on `http://localhost:3000` — log in with instant demo credentials.*

---

## 🌐 Cloud Infrastructure & DevOps

AgriConnect is fully containerized and live across a production-grade cloud topology:

- 🌐 **Vercel Global Edge CDN:** Next.js 16 App Router standalone deployment with instant edge route resolution and HTTP/2 asset delivery.
- ⚡ **Render Containerized Web Service:** Express 5 backend running in a multi-stage Docker container (`Node 24 Alpine`):
  - Uses `dumb-init` for Linux process supervision and graceful `SIGTERM` signal handling.
  - Enforces non-root runtime security (`USER node`).
  - Native container health probes querying `http://localhost:5001/health` via `wget`.
- 🗄️ **Supabase Cloud Infrastructure:**
  - **Database:** Managed PostgreSQL 17 cluster accessed via Supabase IPv4 Connection Pooler (`aws-0-ap-southeast-2.pooler.supabase.com:5432`), overcoming IPv6 egress limitations on container PaaS platforms.
  - **Storage:** S3-compatible `listings` bucket storing verified agricultural produce photography.
- 🚀 **1-Click Infrastructure Blueprint:** [`render.yaml`](render.yaml) for automated infrastructure-as-code provisioning.
- 🐳 **Docker Compose Support:** `cd code/AgriConnect && docker compose up -d --build` for complete local or self-hosted deployment.

---

## 📁 Repository Structure

```
ucs503p-AgriConnect/
├── code/AgriConnect/                    # Core Application Workspace
│   ├── backend/                         # Express 5 REST API & WebSocket Gateway (Port 5001)
│   │   ├── prisma/                      # Database Schema, Migrations & Seed Scripts
│   │   ├── src/modules/                 # Domain Modules (Auth, Listings, Orders, Bids, Calls, Assistant)
│   │   ├── tests/                       # Unit, Integration & AI Verification Tests
│   │   └── Dockerfile                   # Multi-stage production container manifest
│   ├── frontend/                        # Next.js 16 App Router UI (Port 3000)
│   │   ├── src/app/                     # Pages & Routes (Marketplace, Farmer, Buyer, Admin, Prices)
│   │   ├── src/components/              # Reusable UI Components & Modals (ConfirmDeleteModal, etc.)
│   │   ├── src/lib/i18n/                # 13 Indian Language Dictionaries & Locale Providers
│   │   └── tests/                       # Screen tests, AST linter, and width budget tests
│   ├── docker-compose.yml               # Local container orchestration
│   └── scripts/                         # E2E integration & smoke testing scripts
├── journals/                            # Per-Student Weekly Progress Journals (Weeks 1–10)
│   ├── 1024030415-Kabir Manchanda/      # Weeks 1–10 (Backend & DevOps Lead)
│   └── 1024030427-Manbhav Kumar Terry/  # Weeks 1–10 (Frontend UI/UX Lead)
├── project-proposal/                    # Initial Project Proposal (PDF + LaTeX Source)
├── project-report-final/                # UCS503 End-Semester Final Project Report
│   ├── AgriConnect_UCS503_Project_Report.pdf   # 21-page official report (PDF)
│   ├── AgriConnect_UCS503_Project_Report.docx  # Editable Word document source
│   ├── report_assets/                   # 12 monochrome UML/DFD diagram PNGs + UI screenshots
│   ├── generate_report_diagrams.py       # Matplotlib diagram generation script
│   ├── build_agriconnect_report.py       # Python-docx report compiler
│   ├── export_pdf.py                     # Headless Word COM PDF exporter
│   └── README.md                        # Report documentation & syllabus mapping
├── docs/                                # Architecture guides, API contracts, deployment manual
├── render.yaml                          # Render infrastructure-as-code blueprint
├── Dockerfile                           # Root production Docker build manifest
└── .github/workflows/ci.yml             # GitHub Actions CI matrix
```

---

## 🔒 Security & Architectural Governance

- **Zero Client-Side DB Exposure:** The frontend never connects directly to Supabase with service-role keys or database URLs. All database operations route through the authenticated Express API.
- **Strict Role-Based Access Control (RBAC):** Express middleware gates routes by role (`FARMER`, `BUYER`, `ADMIN`, `AGRONOMIST`). Suspended accounts are immediately blocked from writes (`403 ACCOUNT_SUSPENDED`).
- **IDOR Protection:** Cross-user resource requests return clean **404 Not Found** errors rather than 403 Forbidden to prevent enumeration attacks.
- **Contact Leak Prevention:** Anti-bypass filters intercept phone numbers, emails, and UPI handles across chat, order notes, and listing copy (`CONTACT_INFO_BLOCKED`).
- **Cryptographic Token Rotation:** Short-lived access JWTs (15 minutes) paired with HttpOnly, Secure, SameSite refresh cookies stored as salted SHA-256 hashes in PostgreSQL with family-wide reuse revocation.
- **Financial Precision:** All monetary amounts and crop quantities are stored as PostgreSQL `NUMERIC` and serialized in JSON as fixed decimal strings (`"25.00"`), eliminating floating-point rounding errors.
