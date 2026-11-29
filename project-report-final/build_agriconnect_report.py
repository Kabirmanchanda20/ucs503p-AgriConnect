import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
import os

def create_report():
    doc = docx.Document()
    
    # Page setup - A4 with 0.72 in (52 pt) margins
    for sec in doc.sections:
        sec.page_width = Inches(8.27)
        sec.page_height = Inches(11.69)
        sec.top_margin = Inches(0.72)
        sec.bottom_margin = Inches(0.72)
        sec.left_margin = Inches(0.72)
        sec.right_margin = Inches(0.72)
        sec.different_first_page_header_footer = True
        
        # Centered footer page number
        footer = sec.footer
        p_ft = footer.paragraphs[0]
        p_ft.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_ft.paragraph_format.space_before = Pt(4)
        p_ft.paragraph_format.space_after = Pt(0)
        r_ft = p_ft.add_run()
        xml_fld = parse_xml(f'<w:fldSimple {nsdecls("w")} w:instr="PAGE"/>')
        p_ft._p.append(xml_fld)
        r_ft.font.name = 'Times New Roman'
        r_ft.font.size = Pt(9)
        r_ft.font.color.rgb = RGBColor(0x56, 0x65, 0x73)

    # Base styling
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(10)
    normal_style.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    normal_style.paragraph_format.line_spacing = 1.12
    normal_style.paragraph_format.space_after = Pt(3.5)

    def set_cell_border(cell):
        tcPr = cell._tc.get_or_add_tcPr()
        tcBorders = parse_xml(f'''
            <w:tcBorders {nsdecls("w")}>
                <w:top w:val="single" w:sz="4" w:space="0" w:color="D5D8DC"/>
                <w:left w:val="single" w:sz="4" w:space="0" w:color="D5D8DC"/>
                <w:bottom w:val="single" w:sz="4" w:space="0" w:color="D5D8DC"/>
                <w:right w:val="single" w:sz="4" w:space="0" w:color="D5D8DC"/>
            </w:tcBorders>
        ''')
        tcPr.append(tcBorders)

    def set_cell_background(cell, fill_hex):
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
        cell._tc.get_or_add_tcPr().append(shading)

    def add_h1(text, space_before=14, space_after=5):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
        return p

    def add_h2(text, space_before=9, space_after=3.5):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
        return p

    def add_h3(text, space_before=5, space_after=2.5):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
        return p

    def add_p(text, bold_prefix=''):
        p = doc.add_paragraph()
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(3.5)
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.font.name = 'Times New Roman'
            r_pre.font.size = Pt(9.8)
            r_pre.font.bold = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(9.8)
        return p

    def add_bullet(text, bold_prefix='', pt_size=9.2, space_after=2):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(space_after)
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.font.name = 'Times New Roman'
            r_pre.font.size = Pt(pt_size)
            r_pre.font.bold = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(pt_size)
        return p

    def add_figure(img_path, caption_text, width_in=6.1):
        if os.path.exists(img_path):
            p_img = doc.add_paragraph()
            p_img.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.space_before = Pt(4)
            p_img.paragraph_format.space_after = Pt(1.5)
            p_img.paragraph_format.keep_with_next = True
            p_img.add_run().add_picture(img_path, width=Inches(width_in))

            p_cap = doc.add_paragraph()
            p_cap.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_before = Pt(1.5)
            p_cap.paragraph_format.space_after = Pt(6)
            r_cap = p_cap.add_run(caption_text)
            r_cap.font.name = 'Times New Roman'
            r_cap.font.size = Pt(8.5)
            r_cap.font.italic = True
            r_cap.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    # ==========================================================================
    # 1. COVER PAGE
    # ==========================================================================
    p_top = doc.add_paragraph()
    p_top.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_top.paragraph_format.space_before = Pt(14)
    p_top.paragraph_format.space_after = Pt(26)
    r = p_top.add_run('UCS503 - Software Engineering Lab')
    r.font.name = 'Times New Roman'
    r.font.size = Pt(13)
    r.font.bold = True

    p_title = doc.add_paragraph()
    p_title.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(6)
    r = p_title.add_run('AGRICONNECT')
    r.font.name = 'Times New Roman'
    r.font.size = Pt(22)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(20)
    r = p_sub.add_run('Smart Farm-to-Market Marketplace & Grounded Kisan Advisory Platform')
    r.font.name = 'Times New Roman'
    r.font.size = Pt(11)
    r.font.bold = True

    p_eval = doc.add_paragraph()
    p_eval.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_eval.paragraph_format.space_after = Pt(3)
    r = p_eval.add_run('UCS503 Software Engineering Project Report')
    r.font.name = 'Times New Roman'
    r.font.size = Pt(10.5)
    r.font.bold = True

    p_eval2 = doc.add_paragraph()
    p_eval2.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_eval2.paragraph_format.space_after = Pt(20)
    r = p_eval2.add_run('END-Semester Evaluation')
    r.font.name = 'Times New Roman'
    r.font.size = Pt(10.5)
    r.font.bold = True

    p_by = doc.add_paragraph()
    p_by.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_by.paragraph_format.space_after = Pt(3)
    r = p_by.add_run('Submitted by:')
    r.font.name = 'Times New Roman'
    r.font.size = Pt(10.5)
    r.font.bold = True

    p_names = doc.add_paragraph()
    p_names.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_names.paragraph_format.space_after = Pt(2)
    r1 = p_names.add_run('(1024030415) Kabir Manchanda\n(1024030427) Manbhav Kumar Terry\n')
    r1.font.name = 'Times New Roman'
    r1.font.size = Pt(10)
    r2 = p_names.add_run('BE Second Year, Computer Engineering\nGroup No: [Placeholder / G-12]')
    r2.font.name = 'Times New Roman'
    r2.font.size = Pt(10)

    p_to = doc.add_paragraph()
    p_to.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_to.paragraph_format.space_before = Pt(14)
    p_to.paragraph_format.space_after = Pt(16)
    r = p_to.add_run('Submitted to:\nMr. Hardik')
    r.font.name = 'Times New Roman'
    r.font.size = Pt(10.5)
    r.font.bold = True

    # Thapar Logo
    if os.path.exists('report_assets/thapar_logo.png'):
        p_logo = doc.add_paragraph()
        p_logo.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_after = Pt(14)
        p_logo.add_run().add_picture('report_assets/thapar_logo.png', width=Inches(1.8))

    p_inst = doc.add_paragraph()
    p_inst.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_after = Pt(2)
    r = p_inst.add_run('THAPAR INSTITUTE OF ENGINEERING & TECHNOLOGY\n')
    r.font.name = 'Times New Roman'
    r.font.size = Pt(11)
    r.font.bold = True
    r_sub = p_inst.add_run('(Deemed to be University)\n')
    r_sub.font.name = 'Times New Roman'
    r_sub.font.size = Pt(9.5)
    r_sub.font.italic = True
    r_dept = p_inst.add_run('Computer Science and Engineering Department\nTIET, Patiala\nNovember 2026')
    r_dept.font.name = 'Times New Roman'
    r_dept.font.size = Pt(10)
    r_dept.font.bold = True

    doc.add_page_break()

    # ==========================================================================
    # 2. TABLE OF CONTENTS
    # ==========================================================================
    p_toc_head = doc.add_paragraph()
    p_toc_head.paragraph_format.space_before = Pt(8)
    p_toc_head.paragraph_format.space_after = Pt(8)
    r = p_toc_head.add_run('TABLE OF CONTENTS')
    r.font.name = 'Times New Roman'
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    # 3-column table
    toc_data = [
        ("1.", "Project Selection Phase", "3"),
        ("1.1", "Software Bid", "3"),
        ("1.2", "Project Overview", "3"),
        ("2.", "Analysis Phase", "5"),
        ("2.1", "Use Cases", "5"),
        ("2.1.1", "Use-Case Diagrams", "5"),
        ("2.1.2", "Use Case Templates", "6"),
        ("2.2", "Activity Diagram and Swimlane Diagrams", "7"),
        ("2.3", "Data Flow Diagrams (DFDs)", "7"),
        ("2.3.1", "DFD Level 0", "7"),
        ("2.3.2", "DFD Level 1", "8"),
        ("2.3.3", "DFD Level 2", "8"),
        ("2.4", "Software Requirement Specification in IEEE Format", "10"),
        ("2.5", "User Stories and Story Cards", "11"),
        ("3.", "Design Phase (At least two significant cases of each diagram)", "12"),
        ("3.1", "Class Diagram", "12"),
        ("3.2", "Sequence Diagram", "12"),
        ("3.3", "Collaboration Diagram", "13"),
        ("3.4", "State Chart Diagrams", "14"),
        ("4.", "Implementation", "16"),
        ("4.1", "Component Diagrams", "16"),
        ("4.2", "Deployment Diagrams", "16"),
        ("4.3", "Screenshots", "16"),
        ("5.", "Testing", "20"),
        ("5.1", "Test Plan", "20"),
        ("5.2", "Test Cases", "20"),
        ("5.3", "Test Reports by Peers", "20")
    ]

    t_toc = doc.add_table(rows=1, cols=3)
    t_toc.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_toc.autofit = False

    hdr_cells = t_toc.rows[0].cells
    hdr_titles = ['S.No.', 'Assignment / Section Name', 'Page No.']
    col_widths = [Inches(0.8), Inches(4.7), Inches(1.1)]

    for idx, (title, w) in enumerate(zip(hdr_titles, col_widths)):
        hdr_cells[idx].width = w
        set_cell_background(hdr_cells[idx], 'F2F4F4')
        set_cell_border(hdr_cells[idx])
        p = hdr_cells[idx].paragraphs[0]
        p.paragraph_format.space_before = Pt(2.5)
        p.paragraph_format.space_after = Pt(2.5)
        if idx == 0 or idx == 2:
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(title)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(9)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    for sno, name, pg in toc_data:
        row_cells = t_toc.add_row().cells
        for idx, (val, w) in enumerate(zip([sno, name, pg], col_widths)):
            row_cells[idx].width = w
            set_cell_border(row_cells[idx])
            p = row_cells[idx].paragraphs[0]
            p.paragraph_format.space_before = Pt(1.5)
            p.paragraph_format.space_after = Pt(1.5)
            if idx == 0 or idx == 2:
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(8.5)
            if sno in ['1.', '2.', '3.', '4.', '5.']:
                r.font.bold = True

    doc.add_page_break()

    # ==========================================================================
    # 3. SECTION 1: PROJECT SELECTION PHASE
    # ==========================================================================
    add_h1('1. Project Selection Phase')
    add_h2('1.1 Software Bid')

    add_p('AgriConnect is conceived as a digital direct-trade and agricultural intelligence platform designed to address the pervasive farm-gate exploitation and price opacity experienced by Indian farmers. Smallholder farmers across India currently lose 25% to 40% of their produce value to unauthorized village aggregators, commission agents (arhtiyas), and opaque APMC auction cartels. The lack of symmetric, real-time wholesale price benchmarks forces agricultural producers into distressed selling immediately following harvest cycles. AgriConnect eliminates these structural market inefficiencies by establishing an intelligent, single-window farm-to-buyer direct digital marketplace underpinned by automated AI visual produce verification, live Agmarknet mandi benchmarks, and grounded agronomic advisory.',
          bold_prefix='Project Proposal & Software Bid: ')

    add_p('The platform is purposefully engineered for smallholders, marginal farmers, progressive cultivators, Farmer Producer Organizations (FPOs), wholesale grain and produce merchants, food processing enterprises, and agricultural extension field officers. The software addresses low-bandwidth rural connectivity environments and diverse literacy profiles through full linguistic localization and multimodal voice/text interaction.',
          bold_prefix='Client Context & Target Beneficiaries: ')

    add_p('The software contractually commits to delivering five foundational technological pillars:',
          bold_prefix='Objectives & Key Deliverables: ')

    add_bullet(' Direct Farm-to-Buyer Marketplace (/marketplace): A production-grade digital marketplace enabling agricultural producers to list commodities with verified quantities, pricing expectations, harvest dates, and location coordinates.')
    add_bullet(' Gemini Multimodal Visual Crop Verification: In-memory image inspection leveraging Google Gemini Vision to inspect produce photos in-memory, blocking cross-crop falsification (e.g., uploading orange photos for peas) and non-produce spam prior to persistent cloud storage.')
    add_bullet(' Live Mandi Price Benchmarking (/market-prices): Direct synchronization with data.gov.in and Agmarknet APMC feeds, delivering arrival volumes, minimum, maximum, and modal wholesale prices alongside interactive 90-day trend analytics and dynamic price fairness badges.')
    add_bullet(' B2B Price Negotiation & Inventory-Safe Order State Machine: Interactive negotiation workspaces (/buyer/bids and /farmer/bids) enabling structured bids, farmer counter-offers, atomic database inventory locking, and automated order conversion.')
    add_bullet(' Grounded Kisan AI Advisory (/assistant): Context-grounded agronomic assistant adhering to strict refusal and citation guardrails, citing verified university/ICAR standards and escalating pest outbreaks without hallucination.')
    add_bullet(' 13-Locale Indic Accessibility & Zero Hardcoded Strings: Rigorous multi-lingual localization across 13 Indian languages (English, Hindi, Punjabi, Bengali, Gujarati, Kannada, Malayalam, Marathi, Odia, Tamil, Telugu, Assamese, Urdu) enforcing 100% dictionary key parity and zero hardcoded English strings.')

    add_p('The platform engineering lifecycle was executed over a 12-week timeframe utilizing an Agile Scrum framework. The codebase is organized as a clean full-stack TypeScript monorepo comprising a Next.js 16 (React 19) App Router frontend and an Express 5 REST API gateway powered by Prisma ORM and Supabase PostgreSQL 17.',
          bold_prefix='Resource, Effort & Cost Analysis: ')

    add_p('To provide formal academic rigor, software effort estimation was modeled using the Intermediate COCOMO (Constructive Cost Model) in Organic Mode. Based on an audited codebase footprint of approximately 14,200 source lines of code (14.2 KLOC across TypeScript, SQL, and configurations):',
          bold_prefix='COCOMO Effort & Schedule Estimation: ')

    add_bullet('Effort (E) = a_b * (KLOC)^b_b * EAF = 3.2 * (14.2)^1.05 * 1.0 = 38.4 Person-Months (PM).')
    add_bullet('Development Time (T_dev) = c_b * (E)^d_b = 2.5 * (38.4)^0.38 = 9.9 Calendar Months (standard commercial baseline, compressed into intensive academic laboratory sprints).')
    add_bullet('Staffing Allocation (SS) = E / T_dev = 38.4 / 9.9 = 3.88 (~4 Full-Time Software Engineers equivalent).')
    add_bullet('Infrastructure Cost: Evaluated at $0.00 operational cost by architecting over generous cloud free-tier allocations (Vercel Edge, Render Docker, Supabase PostgreSQL, and Google Gemini API).')

    add_p('Primary risks identified and engineered for include: (i) Multimodal AI Hallucination & Quota Exhaustion — mitigated via hierarchical model failover (gemini-3.6-flash -> gemini-3.1-flash-lite -> fallback mode) and tokenized word-boundary dictionaries; (ii) Disintermediation & Platform Leakage — mitigated via automated Regex Contact Guards blocking 10-digit phone numbers, dotted numbers, and UPI IDs with HTTP 400 Bad Request; (iii) Inventory Overselling Race Conditions — mitigated via interactive Prisma $transaction with row-level database locking (FOR UPDATE); and (iv) Distressed Sale Misinformation — mitigated via statutory APMC price disclaimer footers.',
          bold_prefix='Risk Assessment & Mitigation Strategy: ')

    add_h2('1.2 Project Overview')

    add_p('AgriConnect is an enterprise-grade agricultural commerce and intelligence platform engineered to bridge the digital and financial divide between rural farm gates and commercial agricultural procurement. In traditional Indian agricultural trading, the farmer is structurally disempowered: physical distance from regulated mandis, lack of transportation, and perishable crop lifecycles force producers to accept whatever rate local middlemen offer. Concurrently, commercial food buyers, millers, and retail chains face procurement fragmentation, inconsistent grading, and compounding middleman markups.')

    add_p('AgriConnect resolves these systemic challenges through an integrated four-tier architecture:', bold_prefix='Core Architectural Differentiator: ')
    add_bullet('1. Transparent Farm Produce Marketplace: Direct farm produce listings with AI-verified photography, transparent unit pricing (₹/quintal and ₹/kg), minimum order constraints, and farm coordinates.')
    add_bullet('2. Real-Time Market Intelligence: Contextual wholesale mandi rates benchmarked against live APMC market data, visually showing whether an offer is competitive (+X% above mandi) or exploitative.')
    add_bullet('3. Formal B2B Negotiation Protocol: Role-specific bidding desks where buyers place formal purchase offers, farmers issue binding counter-offers, and bilateral acceptance atomically reserves produce stock in the PostgreSQL database.')
    add_bullet('4. Grounded Kisan AI Advisory: An accessible conversational engine with multi-lingual audio voice input and speech synthesis, providing hyper-local agronomic advice grounded in verified agricultural practices.')

    add_p('The platform defines three strictly separated user roles with fine-grained Role-Based Access Control (RBAC): (1) Farmer / Producer — manages farm profile, publishes produce listings with crop photo verification, reviews bids, submits counter-offers, tracks orders, and accesses mandi intelligence; (2) Wholesale Buyer — searches and filters listings across crop categories and states, places formal bids, tracks order fulfillment, and inspects market prices; and (3) System Administrator — moderates reported listings, oversees audit trails, inspects dispute logs, and enforces anti-disintermediation compliance.',
          bold_prefix='User Roles & Authorization Matrix: ')

    doc.add_page_break()

    # ==========================================================================
    # 4. SECTION 2: ANALYSIS PHASE
    # ==========================================================================
    add_h1('2. Analysis Phase')
    add_h2('2.1 Use Cases')

    add_p('The functional requirements and operational boundaries of AgriConnect are formally modeled through UML Use Cases. The system interacts with three human external actors and two external enterprise service actors:')
    add_bullet('Farmer / Producer: Primary agricultural producer who lists harvested crops, reviews buyer bids, issues counter-offers, and monitors mandi benchmarks.')
    add_bullet('Wholesale Buyer: Commercial procurer who browses produce, filters by state and category, places bids, confirms Cash on Delivery (COD) / online payments, and tracks orders.')
    add_bullet('System Administrator: Internal platform auditor who oversees user verification, moderates flagged listings, reviews dispute tickets, and audits contact-leakage logs.')
    add_bullet('Google Gemini AI Cloud: External multimodal AI cloud used for produce photo verification, RAG agronomic advisory synthesis, and speech recognition.')
    add_bullet('Agmarknet / data.gov.in Feed: External government open data portal providing daily arrivals and APMC wholesale price feeds.')

    # Use Case Inventory Table
    add_h3('2.1.1 Use-Case Inventory')
    t_uc = doc.add_table(rows=1, cols=4)
    t_uc.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_uc.autofit = False
    uc_hdrs = ['Use Case ID', 'Use Case Name', 'Primary / Secondary Actors', 'Brief Description']
    uc_widths = [Inches(0.9), Inches(1.8), Inches(1.8), Inches(2.2)]

    for idx, (th, w) in enumerate(zip(uc_hdrs, uc_widths)):
        t_uc.rows[0].cells[idx].width = w
        set_cell_background(t_uc.rows[0].cells[idx], 'F2F4F4')
        set_cell_border(t_uc.rows[0].cells[idx])
        p = t_uc.rows[0].cells[idx].paragraphs[0]
        p.paragraph_format.space_before = Pt(2.5)
        p.paragraph_format.space_after = Pt(2.5)
        r = p.add_run(th)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(8.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    uc_rows_data = [
        ('UC-01', 'User Registration & RBAC Authentication', 'Farmer, Buyer / Supabase Auth', 'Secure signup/login with JWT sessions, role assignment, and district/state capture.'),
        ('UC-02', 'Publish Produce Listing with AI Photo Check', 'Farmer / Gemini Vision, S3', 'Farmers list crops with mandatory AI visual photo verification blocking cross-crop spam.'),
        ('UC-03', 'Browse & Dynamic Filter Marketplace', 'Buyer / Listings Service', 'Multi-attribute search across categories, states, and price bounds with tokenized crop auto-selection.'),
        ('UC-04', 'Real-Time B2B Price Negotiation', 'Buyer, Farmer / Socket.io Engine', 'Buyers place purchase bids; farmers review, counter-offer with revised price, or reject.'),
        ('UC-05', 'Atomic Order Placement & Stock Lock', 'Buyer, Farmer / Prisma $transaction', 'Bid acceptance atomically reserves stock and creates order with Cash on Delivery / online options.'),
        ('UC-06', 'Live Mandi Benchmark Inspection', 'Farmer, Buyer / Agmarknet API', 'Inspects live wholesale APMC modal rates, 90-day price trends, and commodity arrival spreads.'),
        ('UC-07', 'Grounded Kisan Advisory Query', 'Farmer / Gemini RAG, Vector DB', 'Voice/text agronomic queries citing verified ICAR packages with strict refusal guardrails.'),
        ('UC-08', 'Listing Deletion & Stock Delisting', 'Farmer, System / Listings Service', 'Manual farmer listing deletion with confirmation modal; automatic delisting upon stock depletion.'),
        ('UC-09', 'Real-Time Notification Dispatch', 'Farmer, Buyer / Socket.io Server', 'Push notifications and animated toast alerts for new bids, counter-offers, and status transitions.'),
        ('UC-10', 'Admin Moderation & Audit Logs', 'Admin / Audit Store', 'Reviews flagged listings, anti-disintermediation contact leakage violations, and platform health.')
    ]

    for uid, uname, uactors, udesc in uc_rows_data:
        row_c = t_uc.add_row().cells
        for idx, (val, w) in enumerate(zip([uid, uname, uactors, udesc], uc_widths)):
            row_c[idx].width = w
            set_cell_border(row_c[idx])
            p = row_c[idx].paragraphs[0]
            p.paragraph_format.space_before = Pt(1.5)
            p.paragraph_format.space_after = Pt(1.5)
            if idx == 0:
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(8)
            if idx == 0:
                r.font.bold = True

    add_h2('2.1.1 Use-Case Diagrams')
    add_p('Figure 2.1 illustrates the complete UML Use Case Diagram for AgriConnect, modeling actor relationships, system boundary constraints, and <<include>> / <<extend>> dependencies across user workflows.')
    add_figure('report_assets/figure_2_1_use_case.png', 'Figure 2.1: Unified UML Use Case Diagram - AgriConnect Platform')

    add_h2('2.1.2 Use Case Templates')

    # Template 1
    add_h3('Template 1: UC-02 - Farmer Produce Listing with Multimodal AI Photo Verification')
    add_bullet('UC-02: Publish Produce Listing with Multimodal AI Photo Verification', bold_prefix='Use Case ID & Name: ', pt_size=8.8)
    add_bullet('Farmer / Agricultural Producer', bold_prefix='Primary Actor: ', pt_size=8.8)
    add_bullet('Google Gemini AI Vision Service, Supabase S3 Storage Engine', bold_prefix='Secondary Actors: ', pt_size=8.8)
    add_bullet('Farmer is authenticated with active session; farm location (state/district) is populated.', bold_prefix='Preconditions: ', pt_size=8.8)
    add_bullet('Farmer navigates to /farmer/listings/new and uploads crop photo.', bold_prefix='Trigger: ', pt_size=8.8)
    add_bullet('1. Farmer enters crop name (e.g., "Wheat"), variety, quantity, price per quintal, and minimum order quantity. 2. System applies tokenized word-boundary matching to auto-select commodity category ("grains"). 3. Farmer selects produce photo (JPEG/PNG). 4. System buffers image in-memory and transmits bytes alongside crop identifier to Gemini Vision API. 5. Gemini Vision analyzes visual features, verifying agricultural crop alignment and confidence score. 6. Upon validation, photo is streamed to Supabase S3 storage. 7. Listing record is inserted into PostgreSQL database with status "active". 8. System returns HTTP 201 Created and broadcasts notification to buyers.', bold_prefix='Main Success Scenario: ', pt_size=8.8)
    add_bullet('4a. Photo Mismatch: If uploaded image depicts citrus fruit when "Green Peas" is selected, Gemini Vision flags PHOTO_CROP_MISMATCH. System returns HTTP 400 Bad Request with localized error message. Form state retention preserves all text inputs. 4b. Network/API Quota Fallback: If Gemini API quota is reached, verifier executes hierarchical failover to secondary model tier.', bold_prefix='Alternate Flows & Exceptions: ', pt_size=8.8)
    add_bullet('Produce listing is published to public marketplace; inventory is available for B2B buyer bidding.', bold_prefix='Postconditions: ', pt_size=8.8)

    # Template 2
    add_h3('Template 2: UC-04 - Real-Time B2B Price Negotiation & Counter-Offer Acceptance')
    add_bullet('UC-04: Real-Time B2B Price Negotiation & Order Conversion', bold_prefix='Use Case ID & Name: ', pt_size=8.8)
    add_bullet('Wholesale Buyer / Trader, Farmer / Producer', bold_prefix='Primary Actors: ', pt_size=8.8)
    add_bullet('Socket.io Real-Time Server, Prisma Database Transaction Engine', bold_prefix='Secondary Actors: ', pt_size=8.8)
    add_bullet('Listing is in "active" status with quantity >= MOQ.', bold_prefix='Preconditions: ', pt_size=8.8)
    add_bullet('Buyer clicks "Place Bid" on listing detail page.', bold_prefix='Trigger: ', pt_size=8.8)
    add_bullet('1. Buyer submits proposed price and purchase quantity. 2. System benchmarks bid against live APMC mandi modal rate, rendering a fairness chip (+X% above mandi / competitive). 3. Bid is saved with status "pending"; WebSocket pushes notification:new to farmer. 4. Farmer inspects bid in /farmer/bids desk and clicks "Counter-Offer", specifying revised price. 5. Buyer accepts revised price. 6. System initiates Prisma interactive $transaction with row-level lock (FOR UPDATE). 7. Listing quantity is decremented; if remaining stock is 0, status transitions to "sold_out". 8. Order record is generated with status "pending". 9. Both parties receive real-time confirmation slips.', bold_prefix='Main Success Scenario: ', pt_size=8.8)
    add_bullet('6a. Concurrent Race Condition: If another buyer depleted available stock while negotiation occurred, transaction aborts with HTTP 409 Conflict. System notifies buyer that stock is exhausted and releases locks.', bold_prefix='Alternate Flows: ', pt_size=8.8)
    add_bullet('Stock is locked; order is generated; listing is automatically delisted if stock is depleted.', bold_prefix='Postconditions: ', pt_size=8.8)

    doc.add_page_break()

    # ==========================================================================
    # 5. SECTION 2.2: ACTIVITY DIAGRAM & SWIMLANES
    # ==========================================================================
    add_h2('2.2 Activity Diagram and Swimlane Diagrams')
    add_p('Figure 2.2 depicts the complete end-to-end operational activity flow across four architectural swimlanes: (1) Farmer & Buyer Client (Next.js 16 Web UI), (2) Express 5 REST API Controller, (3) Gemini AI & Verification Services, and (4) Persistence Layer (Supabase PostgreSQL 17 & S3 Storage). The diagram illustrates the decision branches for multimodal crop verification, anti-disintermediation contact filtering, B2B price negotiation, and atomic inventory reservation.')
    add_figure('report_assets/figure_2_2_activity_swimlane.png', 'Figure 2.2: Activity Diagram across 4 Architectural Swimlanes')

    # ==========================================================================
    # 6. SECTION 2.3: DATA FLOW DIAGRAMS (DFDs)
    # ==========================================================================
    add_h2('2.3 Data Flow Diagrams (DFDs)')
    add_p('Data Flow Diagrams depict how agricultural produce data, payment tokens, image buffers, and market intelligence traverse through system boundaries, transformation processes, and persistent data stores.')

    add_h3('2.3.1 DFD Level 0')
    add_p('Figure 2.3 shows the Level 0 Context Diagram representing the core AgriConnect boundary (Process 0.0) interacting with external entities: Farmer, Buyer, Google Gemini AI Cloud, and Agmarknet APMC Portals.')
    add_figure('report_assets/figure_2_3_dfd_level_0.png', 'Figure 2.3: DFD Level 0 - Context Diagram (AgriConnect Platform)')

    add_h3('2.3.2 DFD Level 1')
    add_p('Figure 2.4 illustrates the Level 1 functional decomposition of AgriConnect into six core processes and four persistent data stores: D1 Users & Auth Profiles, D2 Active & Sold Listings, D3 Mandi APMC Price Cache, and D4 Orders & Bids Ledger.')
    add_figure('report_assets/figure_2_4_dfd_level_1.png', 'Figure 2.4: DFD Level 1 - System Decomposition Diagram')

    add_h3('2.3.3 DFD Level 2')
    add_p('Figure 2.5 details the internal functional pipelines of Subsystem 2.0 (Produce Listing & Photo Verification) and Subsystem 4.0 (B2B Negotiation & Order Conversion). It highlights the in-memory image buffer inspection, form state retention buffer, and atomic inventory reservation logic.')
    add_figure('report_assets/figure_2_5_dfd_level_2.png', 'Figure 2.5: DFD Level 2 - Detailed Listing Verification & B2B Negotiation Subprocesses')

    doc.add_page_break()

    # ==========================================================================
    # 7. SECTION 2.4: SRS (IEEE 830)
    # ==========================================================================
    add_h1('2.4 Software Requirement Specification in IEEE Format')
    add_p('This section establishes formal software requirements for AgriConnect compliant with IEEE Std 830-1998 (Recommended Practice for Software Requirements Specifications).')

    add_h2('1. Scope & Overall Product Perspective')
    add_p('AgriConnect is a high-availability web-based direct farm-to-buyer agricultural marketplace and agronomic advisory system. It eliminates exploitative intermediaries, provides real-time market transparency via live APMC feeds, and prevents fraudulent listings using multimodal generative vision verification.')

    add_h2('2. Functional Requirements (FR)')
    t_fr = doc.add_table(rows=1, cols=4)
    t_fr.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_fr.autofit = False
    fr_hdrs = ['Req ID', 'Requirement Description', 'Source / Module', 'Priority']
    fr_widths = [Inches(0.9), Inches(3.7), Inches(1.2), Inches(0.9)]

    for idx, (th, w) in enumerate(zip(fr_hdrs, fr_widths)):
        t_fr.rows[0].cells[idx].width = w
        set_cell_background(t_fr.rows[0].cells[idx], 'F2F4F4')
        set_cell_border(t_fr.rows[0].cells[idx])
        p = t_fr.rows[0].cells[idx].paragraphs[0]
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(th)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(8)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    fr_data = [
        ('FR-01', 'Authenticate users via JWT with strict RBAC enforcement (Farmer, Buyer, Admin).', 'modules/auth', 'P1'),
        ('FR-02', 'Validate uploaded crop images against declared crop using Gemini Vision API before cloud upload.', 'modules/listings', 'P1'),
        ('FR-03', 'Retain 100% of form input state in controlled React inputs upon image validation rejection.', 'frontend/features/listings', 'P1'),
        ('FR-04', 'Provide public marketplace discovery filtered by crop, category, state, and price bounds.', 'frontend/app/marketplace', 'P1'),
        ('FR-05', 'Automatically map typed crop names to agricultural categories using word-boundary matching.', 'frontend/lib/crop-categories', 'P1'),
        ('FR-06', 'Support B2B bidding negotiations with farmer counter-offers and buyer acceptance workflows.', 'modules/bids', 'P1'),
        ('FR-07', 'Atomically reserve inventory in Prisma $transaction with row-level locks upon bid acceptance.', 'modules/orders', 'P1'),
        ('FR-08', 'Automatically delist listings from marketplace when quantity drops to 0 or below MOQ.', 'modules/listings/service', 'P1'),
        ('FR-09', 'Provide farmer listing deletion controls with confirmation modal across dashboard and edit screens.', 'frontend/app/farmer/listings', 'P1'),
        ('FR-10', 'Ingest daily APMC market price feeds from Agmarknet, caching records with 1-hour TTL.', 'services/mandi-prices', 'P1'),
        ('FR-11', 'Render interactive 90-day mandi price history charts with dynamic Y-axis, ranges, and trends.', 'frontend/features/market-prices', 'P2'),
        ('FR-12', 'Provide Grounded Kisan AI chat citing verified agricultural sources with refusal guardrails.', 'modules/assistant', 'P1'),
        ('FR-13', 'Enforce anti-disintermediation contact guards blocking phone, email, and UPI solicitations.', 'common/contact-guard', 'P1'),
        ('FR-14', 'Push real-time alerts via WebSockets (notification:new) for bids, counter-offers, and orders.', 'config/socket', 'P2'),
        ('FR-15', 'Present celebratory Cash on Delivery (COD) confirmation modals with doorstep cash instructions.', 'frontend/components/cod-modal', 'P2'),
        ('FR-16', 'Maintain 100% message key parity across 13 Indic languages with 0 raw hardcoded JSX strings.', 'frontend/src/lib/i18n', 'P1')
    ]

    for rid, rdesc, rsrc, rpri in fr_data:
        row_c = t_fr.add_row().cells
        for idx, (val, w) in enumerate(zip([rid, rdesc, rsrc, rpri], fr_widths)):
            row_c[idx].width = w
            set_cell_border(row_c[idx])
            p = row_c[idx].paragraphs[0]
            p.paragraph_format.space_before = Pt(1.2)
            p.paragraph_format.space_after = Pt(1.2)
            if idx == 0 or idx == 3:
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(7.8)
            if idx == 0:
                r.font.bold = True

    add_h2('3. Non-Functional Requirements (NFR)')
    add_bullet(' Marketplace search and mandi benchmark retrieval shall respond with p95 latency under 180ms under normal load.', bold_prefix='NFR-01 Performance: ', pt_size=8.8)
    add_bullet(' All credentials, passwords, and tokens shall be hashed via bcrypt; all API traffic must enforce TLS 1.3 encryption. Zero unmasked contact identifiers permitted.', bold_prefix='NFR-02 Security & Privacy: ', pt_size=8.8)
    add_bullet(' If external Gemini AI Vision or LLM APIs experience rate limits (HTTP 429), the platform must execute graceful tier degradation without crashing.', bold_prefix='NFR-03 Fault Tolerance: ', pt_size=8.8)
    add_bullet(' Interfaces must be fully responsive across mobile (360px+) and desktop viewports, supporting voice input for low-literacy agricultural users.', bold_prefix='NFR-04 Usability & Accessibility: ', pt_size=8.8)
    add_bullet(' Automated test suites must enforce 100% pass rates across unit, integration, and security layers prior to deployment.', bold_prefix='NFR-05 Maintainability: ', pt_size=8.8)
    add_bullet(' Docker containerized Node.js runtime ensuring reproducible deployments across local development, Render, and Vercel Edge.', bold_prefix='NFR-06 Portability: ', pt_size=8.8)

    doc.add_page_break()

    # ==========================================================================
    # 8. SECTION 2.5: USER STORIES
    # ==========================================================================
    add_h1('2.5 User Stories and Story Cards')
    add_p('Agile user stories developed during sprint planning are modeled below with Story Points (Fibonacci scale) and testable Acceptance Criteria:')

    t_us = doc.add_table(rows=1, cols=5)
    t_us.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_us.autofit = False
    us_hdrs = ['Story ID', 'As a... (Role)', 'I want to... (Requirement)', 'So that... (Business Value)', 'Points & Acceptance Criteria']
    us_widths = [Inches(0.8), Inches(1.1), Inches(1.8), Inches(1.6), Inches(1.4)]

    for idx, (th, w) in enumerate(zip(us_hdrs, us_widths)):
        t_us.rows[0].cells[idx].width = w
        set_cell_background(t_us.rows[0].cells[idx], 'F2F4F4')
        set_cell_border(t_us.rows[0].cells[idx])
        p = t_us.rows[0].cells[idx].paragraphs[0]
        p.paragraph_format.space_before = Pt(2.5)
        p.paragraph_format.space_after = Pt(2.5)
        r = p.add_run(th)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(8.2)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    us_data = [
        ('US-01', 'Farmer', 'Upload my harvested produce with photos and expected price per quintal', 'Wholesale buyers across Punjab can discover and purchase my lot without commission agents.', '5 Pts. Acceptance: Listing published with photo; rejected if photo mismatches crop; preserves inputs on error.'),
        ('US-02', 'Farmer', 'Check real-time APMC mandi modal rates before setting my produce price', 'I do not underprice my crop or fall victim to local village cartel rates.', '5 Pts. Acceptance: Live Agmarknet rates rendered with 90-day price trend chart and dynamic range chips.'),
        ('US-03', 'Buyer', 'Place B2B purchase bids with customized price and quantity parameters', 'I can negotiate bulk commodity lots directly with verified agricultural producers.', '8 Pts. Acceptance: Bid saves with status pending; triggers real-time WebSocket push alert to farmer dashboard.'),
        ('US-04', 'Farmer', 'Issue counter-offers with revised pricing to interested wholesale buyers', 'We can reach an agreed market equilibrium without off-platform phone negotiation.', '5 Pts. Acceptance: Farmer specifies revised price; buyer receives instant counter-offer notification with accept/reject.'),
        ('US-05', 'Buyer', 'Accept farmer counter-offer and reserve produce inventory atomically', 'No competing buyer can purchase the same lot while my order is processing.', '8 Pts. Acceptance: Prisma $transaction decrements stock; auto-delists if quantity reaches 0; generates pending order.'),
        ('US-06', 'Farmer', 'Delete or remove my listing when produce is sold locally offline', 'Buyers do not contact me for exhausted stock and marketplace stays clutter-free.', '3 Pts. Acceptance: Accessible delete button on card and edit screen with confirmation modal; refreshes list instantly.'),
        ('US-07', 'Farmer', 'Ask voice-guided crop disease questions in my native Punjabi language', 'I receive grounded ICAR-approved pesticide recommendations without reading complex leaflets.', '8 Pts. Acceptance: Audio recording transcribed; Gemini RAG returns grounded advice with citations; refuses toxic mixtures.'),
        ('US-08', 'Admin', 'Automatically block users attempting to share phone numbers or UPI handles', 'Trade occurs securely on-platform without disintermediation or off-market fraud.', '5 Pts. Acceptance: Contact Guard regex intercepts dotted/spelled phone numbers with HTTP 400 CONTACT_INFO_BLOCKED.')
    ]

    for sid, srole, sreq, sval, spts in us_data:
        row_c = t_us.add_row().cells
        for idx, (val, w) in enumerate(zip([sid, srole, sreq, sval, spts], us_widths)):
            row_c[idx].width = w
            set_cell_border(row_c[idx])
            p = row_c[idx].paragraphs[0]
            p.paragraph_format.space_before = Pt(1.5)
            p.paragraph_format.space_after = Pt(1.5)
            if idx == 0:
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(8)
            if idx == 0:
                r.font.bold = True

    doc.add_page_break()

    # ==========================================================================
    # 9. SECTION 3: DESIGN PHASE
    # ==========================================================================
    add_h1('3. Design Phase (At least two significant cases of each diagram)')
    add_p('The design phase models the structural, behavioral, and interaction architecture of AgriConnect. In accordance with laboratory requirements, at least two significant cases are provided for each applicable diagram type.')

    add_h2('3.1 Class Diagram')
    add_p('Figure 3.1 depicts the formal UML Class Diagram defining domain entities, controller gateways, service modules, attributes, operations, visibility modifiers (+ public, - private, # protected), and relationships (Associations, Multiplicities, and Dependencies).')
    add_figure('report_assets/figure_3_1_class_diagram.png', 'Figure 3.1: Complete UML Class Diagram (Domain, Controller & Service Entities)', width_in=6.0)

    add_h2('3.2 Sequence Diagram')
    add_p('Sequence diagrams illustrate the chronological message exchanges between actors, UI controllers, domain services, external AI models, and transactional database layers.')

    add_h3('Case 1: Farmer Produce Listing with Multimodal AI Photo Verification')
    add_p('Figure 3.2 illustrates the sequence of operations when a farmer uploads produce details and an image. It highlights in-memory buffer inspection by Gemini 3.6 Flash, validation confirmation, Supabase S3 persistence, and atomic database insertion.')
    add_figure('report_assets/figure_3_2_sequence_case1.png', 'Figure 3.2: Sequence Diagram - Farmer Produce Listing with Multimodal AI Verification (Case 1)', width_in=5.8)

    add_h3('Case 2: Buyer B2B Price Negotiation & Atomic Order Conversion')
    add_p('Figure 3.3 models the bilateral negotiation lifecycle: initial buyer bid placement, real-time WebSocket notification to farmer, farmer counter-offer issuance, buyer counter acceptance, and Prisma interactive $transaction execution with row-level stock decrementing.')
    add_figure('report_assets/figure_3_3_sequence_case2.png', 'Figure 3.3: Sequence Diagram - Buyer B2B Price Negotiation & Atomic Order Conversion (Case 2)', width_in=5.8)

    add_h2('3.3 Collaboration Diagram')
    add_p('Collaboration diagrams emphasize structural object relationships and numbered message sequencing for both critical workflows:')

    add_h3('Case 1: Produce Listing & AI Verification Collaboration')
    add_figure('report_assets/figure_3_4_collaboration_case1.png', 'Figure 3.4: Collaboration Diagram - Dynamic Produce Verification (Case 1)', width_in=5.6)

    add_h3('Case 2: B2B Bidding & Order State Machine Collaboration')
    add_figure('report_assets/figure_3_5_collaboration_case2.png', 'Figure 3.5: Collaboration Diagram - B2B Bidding & Order State Machine (Case 2)', width_in=5.6)

    add_h2('3.4 State Chart Diagrams')
    add_p('Figure 3.6 presents the formal UML State Chart Diagrams modeling the finite state machines for: (1) Produce Listing Lifecycle State Machine, and (2) B2B Order & Negotiation State Machine.')
    add_figure('report_assets/figure_3_6_state_chart.png', 'Figure 3.6: UML State Chart Diagrams - Listing & Order Lifecycles', width_in=5.8)

    doc.add_page_break()

    # ==========================================================================
    # 10. SECTION 4: IMPLEMENTATION
    # ==========================================================================
    add_h1('4. Implementation')
    add_h2('4.1 Component Diagrams')
    add_p('Figure 4.1 & 4.2 present the complete UML 2.0 Component Architecture and the physical Deployment Topology of AgriConnect.')
    add_figure('report_assets/figure_4_1_component_deployment.png', 'Figure 4.1 & 4.2: Component & Deployment Architectural Diagrams', width_in=6.0)

    add_p('The software components are strictly decoupled across layers: (1) Presentation Component: Next.js 16 App Router managing responsive views, i18n context provider, and WebSocket client; (2) API Gateway Component: Express 5 enforcing Zod schema validation, JWT auth, and rate limiting; (3) Business Services: ListingsService, BidsService, MandiPriceService, and GroundedAssistantService; (4) Persistence Layer: Prisma ORM abstracting PostgreSQL 17 and S3 object storage; and (5) External Integrations: Google Cloud Gemini SDK and Agmarknet API.',
          bold_prefix='Component Architecture Details: ')

    add_h2('4.2 Deployment Diagrams')
    add_p('The physical deployment topology maps cleanly to cloud-native hosting environments: (1) Client Tier: Chrome/Edge/Safari on Android smartphones and desktop workstations using TLS 1.3; (2) Frontend Host: Vercel Edge Global CDN running SSR and static bundles; (3) Backend Host: Render Cloud executing containerized Node.js 24 runtime; (4) Database Host: Supabase Managed Cloud hosting PostgreSQL 17 and S3 bucket storage; and (5) External Services: Google Cloud Platform (Gemini 3.6 Flash) and Government Agmarknet endpoints.',
          bold_prefix='Physical Deployment Topology: ')

    add_h2('4.3 Screenshots')
    add_p('This section documents the authentic running user interfaces and operational workflows implemented in AgriConnect:')

    add_figure('report_assets/screen_1_landing.png', 'Figure 4.3: AgriConnect Home Landing Page & Value Proposition Portal (/)', width_in=5.6)
    add_p('Figure 4.3 documents the landing screen of AgriConnect, presenting the platform value proposition ("Direct market access for farmers. Live mandi prices before you sell. Grounded Kisan advice you can cite"), role-based login shortcuts, verified statistics, and quick navigation.')

    add_figure('report_assets/screen_2_marketplace.png', 'Figure 4.4: Direct Farm Produce Marketplace Discovery (/marketplace)', width_in=5.6)
    add_p('Figure 4.4 documents the marketplace discovery interface. Buyers can search by crop name, category (grains, pulses, vegetables, fruits, spices, oilseeds), state origin, and price range. Typing "Wheat" automatically selects "Grains" via tokenized word-boundary analysis.')

    add_figure('report_assets/screen_3_mandi_prices.png', 'Figure 4.5: Live APMC Mandi Price Benchmarking Portal (/market-prices)', width_in=5.6)
    add_p('Figure 4.5 documents the live government mandi price interface fetching daily arrival feeds from Agmarknet. It renders arrival dates, min price, max price, modal price, and normalized ₹/kg rates across Punjab mandis (Ludhiana, Khanna, Amritsar, Jalandhar, Bathinda).')

    add_figure('report_assets/screen_4_mandi_chart_updated.png', 'Figure 4.6: Live APMC Mandi Price Benchmarks & 90-Day Trend Analytics Portal (/market-prices)', width_in=5.6)
    add_p('Figure 4.6 documents the live government wholesale mandi prices and 90-day price history chart deployed at /market-prices. The screen displays verified arrival records across Punjab mandis (Ludhiana, Khanna, Amritsar, Jalandhar, Bathinda), summary statistics (Latest average ₹23.00/kg, 90-day range ₹23.00–₹29.00, and 90-day trend -16.9% falling), dynamic Y-axis reference levels (₹21, ₹24, ₹27, ₹30), Agmarknet versus marketplace trade legends, direct bar price tags, and interactive inspection callouts.')

    add_figure('report_assets/screen_5_bidding.png', 'Figure 4.7: B2B Produce Bidding Negotiation & Price Discovery Desk', width_in=5.6)
    add_p('Figure 4.7 documents the B2B price negotiation interface on active produce listings. Wholesale buyers can place structured price and quantity bids benchmarked against live APMC market rates, triggering real-time WebSocket notifications to the farmer dashboard and enabling counter-offers.')

    doc.add_page_break()

    # ==========================================================================
    # 11. SECTION 5: TESTING
    # ==========================================================================
    add_h1('5. Testing')
    add_h2('5.1 Test Plan')

    add_p('The verification strategy for AgriConnect adheres to strict Software Engineering quality assurance protocols. Testing spans Unit Testing, Integration Testing, AST Codebase Compliance, Security Guard Verification, and i18n Dictionary Parity Testing.')

    add_bullet('Vitest 3.2.7 for Frontend React components and Vitest 4.1.10 for Backend Express/Prisma services, executing automated headless test suites.', bold_prefix='Test Automation Frameworks: ')
    add_bullet('100% test pass rate required across all test suites prior to production staging.', bold_prefix='Quality Threshold: ')
    add_bullet('17 test files comprising 140 automated tests covering formatters, screen renders, input edge cases, i18n width budgets, locale contexts, and zero-hardcoded strings AST validation.', bold_prefix='Frontend Test Scope: ')
    add_bullet('19 test files comprising 183 automated tests covering contact guards, order state machines, payment webhooks, inventory concurrency, RAG grounding, and Gemini crop photo verification.', bold_prefix='Backend Test Scope: ')
    add_bullet('36 test suites, 323 passing automated tests (100% pass rate across frontend and backend).', bold_prefix='Total Verified Automation: ')

    add_h2('5.2 Test Cases')
    add_p('Below is the exhaustive verification matrix showing actual execution results across platform modules:')

    t_tc = doc.add_table(rows=1, cols=6)
    t_tc.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_tc.autofit = False
    tc_hdrs = ['Test ID', 'Module', 'Test Scenario & Input', 'Expected Outcome', 'Actual Result', 'Status']
    tc_widths = [Inches(0.7), Inches(1.1), Inches(1.7), Inches(1.5), Inches(1.5), Inches(0.6)]

    for idx, (th, w) in enumerate(zip(tc_hdrs, tc_widths)):
        t_tc.rows[0].cells[idx].width = w
        set_cell_background(t_tc.rows[0].cells[idx], 'F2F4F4')
        set_cell_border(t_tc.rows[0].cells[idx])
        p = t_tc.rows[0].cells[idx].paragraphs[0]
        p.paragraph_format.space_before = Pt(2.5)
        p.paragraph_format.space_after = Pt(2.5)
        r = p.add_run(th)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(8)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    tc_data = [
        ('TC-L01', 'Listings', 'Upload matching Wheat photo for crop="Wheat"', 'Gemini Vision returns match=true; HTTP 201 Created', 'Valid crop verified, Listing created', 'PASS'),
        ('TC-L02', 'Listings', 'Upload citrus orange photo for crop="Green Peas"', 'Gemini Vision flags mismatch; HTTP 400 Bad Request', 'Flagged PHOTO_CROP_MISMATCH, upload blocked', 'PASS'),
        ('TC-L03', 'Listings', 'Upload tractor machinery photo for crop="Paddy"', 'Gemini Vision detects non-agricultural spam; HTTP 400', 'Flagged NON_CROP_IMAGE, upload blocked', 'PASS'),
        ('TC-L04', 'Listings', 'Validation error on listing creation form', 'Form preserves 100% of entered text fields', 'All text inputs retained in state', 'PASS'),
        ('TC-L05', 'Listings', 'Delete listing via farmer dashboard (/farmer/listings)', 'Prompts ConfirmDeleteModal; sets status="removed"', 'Listing soft-deleted, UI refreshed', 'PASS'),
        ('TC-L06', 'Listings', 'Produce remaining quantity reaches 0 upon order', 'Listing automatically delisted from public marketplace', 'Excluded from /marketplace discovery', 'PASS'),
        ('TC-B01', 'B2B Bids', 'Submit bid below listing MOQ (Bid 5q, MOQ 10q)', 'Rejected with HTTP 400 INVALID_QUANTITY', 'Blocked with MOQ error message', 'PASS'),
        ('TC-B02', 'B2B Bids', 'Farmer issues counter-offer with revised rate', 'Bid updates status="countered"; buyer receives WS alert', 'Status updated, WebSocket alert fired', 'PASS'),
        ('TC-B03', 'B2B Bids', 'Buyer accepts counter-offer; stock is available', 'Atomic Prisma $transaction decrements stock, creates order', 'Stock decremented, Order created', 'PASS'),
        ('TC-B04', 'B2B Bids', 'Concurrent bid acceptance exceeds available stock', 'Transaction rolls back with HTTP 409 Conflict', 'Stock lock prevents overselling', 'PASS'),
        ('TC-M01', 'Mandi', 'Fetch APMC price for Punjab / Wheat', 'Returns min, max, modal rates within 150ms cache', 'Returned cached APMC records in 42ms', 'PASS'),
        ('TC-M02', 'Mandi', 'Render 90-day mandi price chart', 'Dynamic Y-axis, range metrics, and color legend rendered', 'Chart rendered with proper scaling', 'PASS'),
        ('TC-S01', 'Security', 'User posts "Call me at 98765-43210 for direct deal"', 'Blocked with HTTP 400 CONTACT_INFO_BLOCKED', 'Regex Contact Guard blocked phone number', 'PASS'),
        ('TC-S02', 'Security', 'User shares UPI handle "farmer@okhdfcbank"', 'Blocked with HTTP 400 CONTACT_INFO_BLOCKED', 'Regex Contact Guard blocked payment handle', 'PASS'),
        ('TC-I01', 'i18n', 'Verify dictionary key parity across 13 Indic locales', '100% key parity across en, hi, pa, bn, gu, kn, etc.', '50/50 i18n parity test suites passed', 'PASS'),
        ('TC-I02', 'i18n', 'AST scan for raw un-localized JSX strings', 'Zero hardcoded user-facing English strings in JSX', 'AST scanner reported 0 violations', 'PASS')
    ]

    for tid, tmod, tscen, texp, tact, tstat in tc_data:
        row_c = t_tc.add_row().cells
        for idx, (val, w) in enumerate(zip([tid, tmod, tscen, texp, tact, tstat], tc_widths)):
            row_c[idx].width = w
            set_cell_border(row_c[idx])
            p = row_c[idx].paragraphs[0]
            p.paragraph_format.space_before = Pt(1.5)
            p.paragraph_format.space_after = Pt(1.5)
            if idx == 0 or idx == 5:
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(7.8)
            if idx == 0:
                r.font.bold = True
            if idx == 5:
                r.font.bold = True
                r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    add_h2('5.3 Test Reports by Peers')
    add_p('During laboratory milestone evaluations, peer students and teaching assistants conducted functional and exploratory acceptance audits on AgriConnect. Peer audits focused on UI usability, input retention, edge-case validation, and price intelligence clarity.')

    add_p('Identified peer defects and corresponding engineering remediations are logged below:', bold_prefix='Peer Audit Findings & Remediation Log: ')

    add_bullet(' Peer reviewers noted that when an image upload failed validation, the browser cleared all entered crop, variety, and price details, frustrating users. Remediation: Converted listing form to a controlled React state buffer, preserving 100% of user-entered text upon validation failure.', bold_prefix='Defect 1 - Listing Form State Wiping on Validation Failure: ')
    add_bullet(' Reviewers noticed demo seed listings showing an orange photo for "Green Peas" and grocery gift bags for "Cardamom". Remediation: Upgraded Gemini Vision verification with hierarchical model fallback, updated Supabase PostgreSQL database records with verified authentic agricultural photography, and updated seed scripts.', bold_prefix='Defect 2 - Produce Photo Accuracy & Cross-Crop Mismatches: ')
    add_bullet(' Peer testers reported that the 90-day wholesale price history bar chart lacked Y-axis labels, prices, and date tags, making it difficult to understand. Remediation: Rebuilt the price chart with dynamic Y-axis bounds, reference gridlines, direct bar price tags, 90-day trend statistics, and 13-locale date formatting.', bold_prefix='Defect 3 - Mandi Price History Chart Legibility: ')
    add_bullet(' Reviewers identified that farmers could not delete or remove listings they had published, and depleted stock remained visible in the marketplace. Remediation: Implemented ConfirmDeleteModal across farmer dashboards, edit screens, and public listing detail views; hardened backend discovery query to automatically exclude listings where quantity reaches 0.', bold_prefix='Defect 4 - Missing Listing Deletion & Depleted Stock Cleanup: ')

    add_p('All four peer-identified defects were remediated, verified, and signed off with 323 passing automated tests (140 frontend + 183 backend) and clean ESLint/TypeScript diagnostics.', bold_prefix='Final Quality Sign-Off: ')

    doc.save('AgriConnect_UCS503_Project_Report.docx')
    print('AgriConnect_UCS503_Project_Report.docx created successfully!')

if __name__ == '__main__':
    create_report()
