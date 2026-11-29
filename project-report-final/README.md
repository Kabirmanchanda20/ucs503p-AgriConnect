# Final Project Report — AgriConnect

UCS503 Software Engineering Lab End-Semester Project Report for **AgriConnect — Smart Farm-to-Market & Multilingual Crop Advisory Platform**.

**Institution:** Thapar Institute of Engineering & Technology (TIET), Patiala  
**Department:** Computer Science and Engineering Department  
**Course:** UCS503 – Software Engineering Lab (BE Second Year, Computer Engineering)  
**Evaluation:** End-Semester Evaluation (November 2026)  
**Evaluator:** Mr. Hardik  

---

## Authors & Group Information

- **Kabir Manchanda** — Roll No. `1024030415`
- **Manbhav Kumar Terry** — Roll No. `1024030427`

---

## File Manifest

| File / Folder | Description |
|---|---|
| [`AgriConnect_UCS503_Project_Report.pdf`](./AgriConnect_UCS503_Project_Report.pdf) | Complete submission-ready 21-page End-Semester Project Report (academic White & Black styling, verified IEEE 830 SRS, UML diagrams, test suite sign-offs). |
| [`AgriConnect_UCS503_Project_Report.docx`](./AgriConnect_UCS503_Project_Report.docx) | Source editable Microsoft Word document formatted to exact UCS503 syllabus margins and typography. |
| [`report_assets/`](./report_assets/) | High-resolution monochrome UML/DFD diagram PNGs, updated UI screenshots, and official Thapar crest. |
| [`generate_report_diagrams.py`](./generate_report_diagrams.py) | Python script generating all 12 academic White & Black UML/DFD diagrams with Matplotlib. |
| [`build_agriconnect_report.py`](./build_agriconnect_report.py) | Python docx compiler synthesizing all 5 UCS503 report sections, tables, user stories, and test cases. |
| [`export_pdf.py`](./export_pdf.py) | Headless Microsoft Word COM automation script exporting the DOCX document to PDF. |

---

## Report Structure (Official UCS503 Syllabus)

1. **Cover Page & Compulsory Table of Contents** (Pages 1–2)
2. **1. Project Selection Phase** (Pages 3–4)
   - 1.1 Software Bid (Problem statement, functional & non-functional scope, COCOMO II effort estimation, risk mitigation matrix)
   - 1.2 Project Overview (Multi-role agricultural marketplace, voice AI architecture, APMC data pipeline)
3. **2. Analysis Phase** (Pages 5–11)
   - 2.1 Use Cases (12 formal use case inventories)
   - 2.1.1 Use-Case Diagrams (Unified UML Use Case Diagram)
   - 2.1.2 Use Case Templates (Detailed templates for produce listing & voice bidding)
   - 2.2 Activity Diagram and Swimlane Diagrams (4 Architectural Swimlanes: Farmer, Next.js Frontend, Node/Express Backend, Supabase PostgreSQL)
   - 2.3 Data Flow Diagrams (DFDs)
     - 2.3.1 DFD Level 0 (Context Diagram)
     - 2.3.2 DFD Level 1 (5 Main Core Processes)
     - 2.3.3 DFD Level 2 (Listing Creation & Gemini Vision Validation Sub-Process)
   - 2.4 Software Requirement Specification in IEEE Format (IEEE 830-style specification with 16 functional requirements table and measurable NFRs)
   - 2.5 User Stories and Story Cards (6 detailed agile story cards with testable acceptance criteria)
3. **3. Design Phase** (Pages 12–16)
   - 3.1 Class Diagram (Domain, Controller & Service classes with attributes, methods, visibilities, and multiplicities)
   - 3.2 Sequence Diagrams (Case 1: Produce Listing & Vision Verification; Case 2: B2B Negotiation & Order Conversion)
   - 3.3 Collaboration Diagrams (Case 1: Dynamic Produce Listing; Case 2: B2B Bidding Desk)
   - 3.4 State Chart Diagrams (Produce Listing Lifecycle & B2B Order Lifecycle)
4. **4. Implementation** (Pages 17–19)
   - 4.1 Component Diagrams & 4.2 Deployment Diagrams (Physical topology and layered component architecture)
   - 4.3 Screenshots (Landing page, marketplace filters, live mandi price portal, dynamic 90-day price trend chart, B2B bidding desk)
5. **5. Testing** (Pages 20–21)
   - 5.1 Test Plan (Scope, environment, test levels, defect classification)
   - 5.2 Test Cases (8 comprehensive test cases across auth, vision AI, WebRTC voice negotiation, and automated delisting)
   - 5.3 Test Reports by Peers (Remediation log covering peer audit findings and 323 passing automated tests sign-off)

---

## How to Rebuild the Report

From inside this directory (`project-report-final/`):

1. **Regenerate Diagrams (Optional):**
   ```bash
   python generate_report_diagrams.py
   ```

2. **Compile the Word Document (`.docx`):**
   ```bash
   python build_agriconnect_report.py
   ```

3. **Export to PDF (`.pdf`):**
   ```bash
   python export_pdf.py
   ```
