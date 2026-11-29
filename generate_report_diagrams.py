import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
import numpy as np
import os

os.makedirs('report_assets', exist_ok=True)

# Formal Academic White & Black / Monochrome Palette
BANNER_BG = '#000000'       # Solid Black Header Banner
BANNER_TEXT = '#FFFFFF'     # Crisp White Text
BORDER_BLACK = '#000000'    # Solid Black Borders
BORDER_DARK = '#222222'     # Dark Charcoal Borders
COLOR_WHITE = '#FFFFFF'     # Pure White
COLOR_LIGHT_GRAY = '#F8F9FA'# Subtle Off-White / Light Gray
COLOR_GRAY = '#EAECEE'      # Neutral Light Gray
BORDER_GRAY = '#5D6D7E'     # Medium Slate Gray
TEXT_BLACK = '#000000'      # Solid Black Text
TEXT_DARK = '#1C2833'       # Dark Charcoal Text

def create_base_canvas(title, w=10, h=6.25, dpi=150):
    fig, ax = plt.subplots(figsize=(w, h), dpi=dpi)
    ax.set_xlim(0, 100)
    ax.set_ylim(100)
    ax.axis('off')
    
    # Solid Black Header Banner
    banner = patches.Rectangle((0, 93), 100, 7, facecolor=BANNER_BG, edgecolor='none')
    ax.add_patch(banner)
    ax.text(2, 96.5, title, color=BANNER_TEXT, fontsize=11, fontweight='bold', va='center', fontfamily='sans-serif')
    
    # Pure White Canvas Background
    bg = patches.Rectangle((0, 0), 100, 93, facecolor='#FFFFFF', edgecolor='none')
    ax.add_patch(bg)
    return fig, ax

def draw_actor(ax, x, y, label, scale=1.0):
    c = Circle((x, y + 5 * scale), 1.8 * scale, facecolor='#FFFFFF', edgecolor=BORDER_BLACK, linewidth=1.5)
    ax.add_patch(c)
    ax.plot([x, x], [y + 3.2 * scale, y - 2 * scale], color=BORDER_BLACK, linewidth=1.5)
    ax.plot([x - 3 * scale, x + 3 * scale], [y + 1.5 * scale, y + 1.5 * scale], color=BORDER_BLACK, linewidth=1.5)
    ax.plot([x, x - 2.5 * scale], [y - 2 * scale, y - 6.5 * scale], color=BORDER_BLACK, linewidth=1.5)
    ax.plot([x, x + 2.5 * scale], [y - 2 * scale, y - 6.5 * scale], color=BORDER_BLACK, linewidth=1.5)
    ax.text(x, y - 9 * scale, label, ha='center', va='top', fontsize=8.5, fontweight='bold', color=TEXT_BLACK)

def draw_use_case(ax, x, y, w, h, text, subtext=''):
    ellipse = patches.Ellipse((x, y), w, h, facecolor='#FFFFFF', edgecolor=BORDER_BLACK, linewidth=1.3)
    ax.add_patch(ellipse)
    if subtext:
        ax.text(x, y + 0.8, text, ha='center', va='center', fontsize=7.8, fontweight='bold', color=TEXT_BLACK)
        ax.text(x, y - 1.2, subtext, ha='center', va='center', fontsize=6.8, fontstyle='italic', color='#555555')
    else:
        ax.text(x, y, text, ha='center', va='center', fontsize=8, fontweight='bold', color=TEXT_BLACK)

# ==============================================================================
# 1. FIGURE 2.1: Unified UML Use Case Diagram
# ==============================================================================
def gen_figure_2_1():
    fig, ax = create_base_canvas('Figure 2.1: Unified UML Use Case Diagram - AgriConnect Platform')
    
    boundary = FancyBboxPatch((24, 6), 56, 82, boxstyle="round,pad=0.5,rounding_size=1.0",
                             facecolor='#FAFAFA', edgecolor=BORDER_BLACK, linewidth=1.6, linestyle='--')
    ax.add_patch(boundary)
    ax.text(26, 85.5, 'System Boundary: AgriConnect Farm-to-Market Platform', fontsize=8.5, fontweight='bold', color=TEXT_BLACK)
    
    draw_actor(ax, 11, 68, 'Farmer / Producer', scale=1.0)
    draw_actor(ax, 11, 26, 'Wholesale Buyer / Trader', scale=1.0)
    
    draw_actor(ax, 90, 68, 'Google Gemini AI\n& Vision API', scale=0.95)
    draw_actor(ax, 90, 26, 'Government Mandi\n(Agmarknet Feed)', scale=0.95)
    
    cases = [
        (52, 80, 32, 7.5, 'UC-01: User Auth & Verification', '<<include>> Profile Guard'),
        (52, 70, 32, 7.5, 'UC-02: Publish Produce Listing', 'with Gemini Multimodal Verification'),
        (52, 60, 32, 7.5, 'UC-03: Browse & Search Marketplace', 'Categorization & State Filters'),
        (52, 50, 32, 7.5, 'UC-04: B2B Price Negotiation', 'Direct Bids & Counter-Offers'),
        (52, 40, 32, 7.5, 'UC-05: Atomic Order Lifecycle', 'Inventory Lock & COD / Online'),
        (52, 30, 32, 7.5, 'UC-06: Live Mandi Price Benchmark', '90-Day Trend & Arrival Rates'),
        (52, 20, 32, 7.5, 'UC-07: Grounded Kisan Advisory', 'Multi-lingual Voice & Text Q&A'),
        (52, 10, 32, 7.5, 'UC-08: Admin Moderation & Audit', 'Disintermediation Guard')
    ]
    
    for cx, cy, cw, ch, title, sub in cases:
        draw_use_case(ax, cx, cy, cw, ch, title, sub)
        
    for cy in [80, 70, 50, 40, 30, 20]:
        ax.plot([14, 36], [68, cy], color=BORDER_DARK, linewidth=1.1)
        
    for cy in [80, 60, 50, 40, 30, 20]:
        ax.plot([14, 36], [26, cy], color=BORDER_DARK, linewidth=1.1)
        
    ax.annotate('', xy=(68, 70), xytext=(84, 68), arrowprops=dict(arrowstyle='->', color=BORDER_BLACK, lw=1.3, ls=':'))
    ax.text(76, 72, '<<validates>>', fontsize=7, color=TEXT_BLACK, ha='center', fontweight='bold')
    
    ax.annotate('', xy=(68, 20), xytext=(84, 68), arrowprops=dict(arrowstyle='->', color=BORDER_BLACK, lw=1.3, ls=':'))
    ax.text(78, 44, '<<cites RAG>>', fontsize=7, color=TEXT_BLACK, ha='center', fontweight='bold')
    
    ax.annotate('', xy=(68, 30), xytext=(84, 26), arrowprops=dict(arrowstyle='->', color=BORDER_BLACK, lw=1.3, ls=':'))
    ax.text(76, 28, '<<fetches modal>>', fontsize=7, color=TEXT_BLACK, ha='center', fontweight='bold')
    
    plt.tight_layout(pad=0)
    fig.savefig('report_assets/figure_2_1_use_case.png', dpi=150)
    plt.close()
    print('Generated B&W figure_2_1_use_case.png')

# ==============================================================================
# 2. FIGURE 2.2: Activity Diagram with 4 Architectural Swimlanes
# ==============================================================================
def gen_figure_2_2():
    fig, ax = create_base_canvas('Figure 2.2: Activity Diagram across 4 Architectural Swimlanes')
    
    lanes = [
        ('Farmer & Buyer Client (Next.js 16 UI)', 0, 25),
        ('Express 5 REST API Controller', 25, 25),
        ('Gemini AI & Verification Services', 50, 25),
        ('Persistence (Supabase PG 17 & S3)', 75, 25)
    ]
    
    for title, x, w in lanes:
        lane_hdr = patches.Rectangle((x, 88), w, 5, facecolor='#EAECEE', edgecolor=BORDER_BLACK, linewidth=1.2)
        ax.add_patch(lane_hdr)
        ax.text(x + w/2, 90.5, title, ha='center', va='center', fontsize=7.8, fontweight='bold', color=TEXT_BLACK)
        
        lane_body = patches.Rectangle((x, 2), w, 86, facecolor='#FFFFFF', edgecolor='#BBBBBB', linewidth=0.8, linestyle=':')
        ax.add_patch(lane_body)

    # Activity nodes
    c_start = Circle((12.5, 83), 1.6, facecolor=BORDER_BLACK, edgecolor='none')
    ax.add_patch(c_start)
    ax.text(12.5, 85.5, 'Start / Authenticate', ha='center', fontsize=7.5, fontweight='bold', color=TEXT_BLACK)
    
    def node_box(x, y, text):
        b = FancyBboxPatch((x-9.5, y-3.75), 19, 7.5, boxstyle="round,pad=0.3", facecolor='#FFFFFF', edgecolor=BORDER_BLACK, lw=1.2)
        ax.add_patch(b)
        ax.text(x, y, text, ha='center', va='center', fontsize=7.2, fontweight='bold', color=TEXT_BLACK)

    node_box(12.5, 75.7, '1. Fill Produce Details\n& Select Crop Photo')
    node_box(37.5, 75.7, '2. Zod Schema Guard &\nAnti-Contact Blocker')
    node_box(62.5, 75.7, '3. Multimodal Crop\nVisual Inspection')

    # Decision diamond
    d1 = patches.Polygon([[62.5, 66], [67.5, 62], [62.5, 58], [57.5, 62]], facecolor='#F2F4F4', edgecolor=BORDER_BLACK, lw=1.2)
    ax.add_patch(d1)
    ax.text(62.5, 62, 'Crop\nMatches?', ha='center', va='center', fontsize=6.8, fontweight='bold', color=TEXT_BLACK)

    node_box(87.5, 62, '3b. Upload to Supabase S3\n& Insert Listing Record')
    node_box(12.5, 47.7, '4. Buyer Browses Marketplace\n& Submits B2B Bid')
    node_box(37.5, 47.7, '5. Farmer Counter-Offers\nor Accepts Price')
    node_box(87.5, 34, '6. Execute Prisma $transaction:\nLock Stock & Create Order')
    node_box(37.5, 19.7, '7. WebSocket Event Dispatch\n(notification:new)')
    node_box(12.5, 19.7, '8. Order Confirmed & COD /\nPayment Tracking')

    # Final Node
    c_end1 = Circle((12.5, 6), 1.6, facecolor=BORDER_BLACK, edgecolor='none')
    c_end2 = Circle((12.5, 6), 2.2, facecolor='none', edgecolor=BORDER_BLACK, lw=1.2)
    ax.add_patch(c_end1)
    ax.add_patch(c_end2)
    ax.text(12.5, 2.2, 'Order Fulfilled', ha='center', fontsize=7.2, fontweight='bold', color=TEXT_BLACK)

    def arrow(x1, y1, x2, y2, label=''):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle='->', color=BORDER_BLACK, lw=1.3))
        if label:
            ax.text((x1+x2)/2, (y1+y2)/2 + 1.2, label, fontsize=6.8, fontweight='bold', color=TEXT_BLACK, ha='center')

    arrow(12.5, 81.4, 12.5, 79.5)
    arrow(22, 75.7, 28, 75.7)
    arrow(47, 75.7, 53, 75.7)
    arrow(62.5, 72, 62.5, 66)
    arrow(67.5, 62, 78, 62, '[Yes: Valid]')

    ax.annotate('', xy=(12.5, 72), xytext=(62.5, 58),
                arrowprops=dict(arrowstyle='->', color=BORDER_BLACK, lw=1.2, connectionstyle="angle,angleA=0,angleB=90,rad=3"))
    ax.text(40, 56.5, '[No: Photo Mismatch / 400 Bad Request]', fontsize=6.5, color=TEXT_BLACK, fontweight='bold')

    arrow(87.5, 58, 87.5, 51)
    ax.annotate('', xy=(12.5, 51.5), xytext=(87.5, 51),
                arrowprops=dict(arrowstyle='->', color=BORDER_BLACK, lw=1.3))
    
    arrow(12.5, 44, 28, 47.7)
    arrow(37.5, 44, 78, 34)
    arrow(87.5, 30, 47, 19.7)
    arrow(28, 19.7, 22, 19.7)
    arrow(12.5, 16, 12.5, 8.5)

    plt.tight_layout(pad=0)
    fig.savefig('report_assets/figure_2_2_activity_swimlane.png', dpi=150)
    plt.close()
    print('Generated B&W figure_2_2_activity_swimlane.png')

# ==============================================================================
# 3. FIGURE 2.3: DFD Level 0 - Context Diagram
# ==============================================================================
def gen_figure_2_3():
    fig, ax = create_base_canvas('Figure 2.3: DFD Level 0 - Context Diagram (AgriConnect Platform)')
    
    c0 = Circle((50, 48), 16, facecolor='#FFFFFF', edgecolor=BORDER_BLACK, linewidth=2.0)
    ax.add_patch(c0)
    ax.text(50, 52, 'PROCESS 0.0', ha='center', va='center', fontsize=9.5, fontweight='bold', color=TEXT_BLACK)
    ax.text(50, 48, 'AGRICONNECT', ha='center', va='center', fontsize=12, fontweight='bold', color=TEXT_BLACK)
    ax.text(50, 43.5, 'Smart Farm-to-Market &\nCrop Advisory Platform', ha='center', va='center', fontsize=8, color='#333333')

    def entity_box(x, y, title, bullets):
        b = FancyBboxPatch((x, y), 22, 18, boxstyle="square,pad=0", facecolor='#F8F9FA', edgecolor=BORDER_BLACK, lw=1.5)
        ax.add_patch(b)
        ax.text(x+11, y+11, title, ha='center', fontsize=9, fontweight='bold', color=TEXT_BLACK)
        ax.text(x+11, y+4, bullets, ha='center', fontsize=6.8, color='#222222')

    entity_box(5, 64, 'Farmer / Producer', '- Crop Listing & Photos\n- Reserve Price & MOQ\n- B2B Bid Acceptance')
    entity_box(5, 16, 'Buyer / Trader', '- Search & Filter Crops\n- Submit Price Bids\n- Order Placement / COD')
    entity_box(73, 64, 'Google Gemini AI Cloud', '- Gemini Vision Crop Check\n- Grounded Kisan LLM RAG\n- Multilingual Advisory')
    entity_box(73, 16, 'Agmarknet / data.gov.in', '- Daily APMC Modal Prices\n- 90-Day Historical Trends\n- Commodity Arrival Feeds')

    def dflow(x1, y1, x2, y2, label, offset_y=1.2):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle='->', color=BORDER_BLACK, lw=1.3))
        ax.text((x1+x2)/2, (y1+y2)/2 + offset_y, label, fontsize=6.8, fontweight='bold', color=TEXT_BLACK, ha='center')

    dflow(27, 74, 38, 58, 'Produce Listing, Photos & Offers', 1.0)
    dflow(36, 52, 27, 66, 'Mandi Benchmarks & Bid Alerts', -2.2)

    dflow(27, 26, 38, 40, 'Filter Query, Bids & Orders', 1.2)
    dflow(36, 44, 27, 20, 'Verified Produce & Order Slips', -2.2)

    dflow(62, 58, 73, 74, 'Image Buffer & Kisan Prompts', 1.2)
    dflow(73, 66, 64, 52, 'Crop Match Status & Citations', -2.2)

    dflow(62, 40, 73, 26, 'APMC Commodity Query', 1.2)
    dflow(73, 20, 64, 44, 'Wholesale Modal Price Records', -2.2)

    plt.tight_layout(pad=0)
    fig.savefig('report_assets/figure_2_3_dfd_level_0.png', dpi=150)
    plt.close()
    print('Generated B&W figure_2_3_dfd_level_0.png')

# ==============================================================================
# 4. FIGURE 2.4: DFD Level 1 - System Decomposition Diagram
# ==============================================================================
def gen_figure_2_4():
    fig, ax = create_base_canvas('Figure 2.4: DFD Level 1 - System Decomposition Diagram (AgriConnect)')

    procs = [
        ('1.0 Auth & RBAC Profile Engine', 22, 78),
        ('2.0 Listing & Photo Verification', 64, 78),
        ('3.0 Mandi Intelligence & Cache', 22, 48),
        ('4.0 B2B Bidding & Negotiation Desk', 64, 48),
        ('5.0 Inventory State Machine & Orders', 22, 18),
        ('6.0 Grounded Kisan AI Advisory', 64, 18),
    ]

    for title, x, y in procs:
        box = FancyBboxPatch((x-15, y-5), 30, 10, boxstyle="round,pad=0.3", facecolor='#FFFFFF', edgecolor=BORDER_BLACK, lw=1.4)
        ax.add_patch(box)
        ax.text(x, y, title, ha='center', va='center', fontsize=7.8, fontweight='bold', color=TEXT_BLACK)

    stores = [
        ('D1: Users & Auth Profiles', 43, 88),
        ('D2: Active & Sold Listings', 88, 63),
        ('D3: Mandi APMC Price Cache', 2, 48),
        ('D4: Orders & Bids Ledger', 43, 33),
    ]

    for title, x, y in stores:
        ax.plot([x-7, x+7], [y+3, y+3], color=BORDER_BLACK, lw=1.3)
        ax.plot([x-7, x+7], [y-3, y-3], color=BORDER_BLACK, lw=1.3)
        ax.plot([x-7, x-7], [y-3, y+3], color=BORDER_BLACK, lw=1.3)
        ax.text(x, y, title, ha='center', va='center', fontsize=6.8, fontweight='bold', color=TEXT_BLACK)

    def flow(x1, y1, x2, y2, label=''):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle='->', color=BORDER_BLACK, lw=1.2))
        if label:
            ax.text((x1+x2)/2, (y1+y2)/2 + 1.2, label, fontsize=6.3, fontweight='bold', color=TEXT_BLACK, ha='center')

    flow(22, 73, 22, 53, 'User Role')
    flow(37, 78, 49, 78, 'Auth Tokens')
    flow(64, 73, 64, 53, 'Listing Ref')
    flow(49, 48, 37, 48, 'Rate Check')
    flow(64, 43, 37, 23, 'Bid Accepted')
    flow(22, 43, 22, 23, 'Fair Price')
    flow(37, 18, 49, 18, 'Crop Context')

    ax.annotate('', xy=(36, 88), xytext=(22, 83), arrowprops=dict(arrowstyle='<->', color=BORDER_DARK, lw=1.1))
    ax.annotate('', xy=(81, 78), xytext=(88, 66), arrowprops=dict(arrowstyle='<->', color=BORDER_DARK, lw=1.1))
    ax.annotate('', xy=(9, 48), xytext=(7, 48), arrowprops=dict(arrowstyle='<->', color=BORDER_DARK, lw=1.1))
    ax.annotate('', xy=(43, 36), xytext=(32, 23), arrowprops=dict(arrowstyle='<->', color=BORDER_DARK, lw=1.1))
    ax.annotate('', xy=(43, 36), xytext=(54, 43), arrowprops=dict(arrowstyle='<->', color=BORDER_DARK, lw=1.1))

    plt.tight_layout(pad=0)
    fig.savefig('report_assets/figure_2_4_dfd_level_1.png', dpi=150)
    plt.close()
    print('Generated B&W figure_2_4_dfd_level_1.png')

# ==============================================================================
# 5. FIGURE 2.5: DFD Level 2 - Sub-Module Data Flows
# ==============================================================================
def gen_figure_2_5():
    fig, ax = create_base_canvas('Figure 2.5: DFD Level 2 - Detailed Listing Verification & B2B Negotiation Subprocesses')

    c_left = FancyBboxPatch((3, 4), 45, 86, boxstyle="round,pad=0.5", facecolor='#FFFFFF', edgecolor=BORDER_BLACK, lw=1.5)
    ax.add_patch(c_left)
    ax.text(25.5, 87, 'Subsystem 2.0: Produce Listing & Photo Verification', ha='center', fontsize=8.5, fontweight='bold', color=TEXT_BLACK)

    steps_left = [
        ('2.1 Form Retention Buffer\nPreserves form state on error', 25.5, 76),
        ('2.2 In-Memory Image Parser\nValidates MIME & 10MB limits', 25.5, 60),
        ('2.3 Gemini Multimodal Verifier\nChecks crop against photo bytes', 25.5, 44),
        ('2.4 Supabase Storage Uploader\nPersists approved photo to S3', 25.5, 28),
        ('2.5 Database Record Committer\nCreates Listing with active status', 25.5, 12)
    ]

    for title, x, y in steps_left:
        b = FancyBboxPatch((x-18, y-5), 36, 10, boxstyle="round,pad=0.3", facecolor='#F8F9FA', edgecolor=BORDER_BLACK, lw=1.2)
        ax.add_patch(b)
        ax.text(x, y, title, ha='center', va='center', fontsize=7.2, fontweight='bold', color=TEXT_BLACK)

    c_right = FancyBboxPatch((52, 4), 45, 86, boxstyle="round,pad=0.5", facecolor='#FFFFFF', edgecolor=BORDER_BLACK, lw=1.5)
    ax.add_patch(c_right)
    ax.text(74.5, 87, 'Subsystem 4.0: B2B Negotiation & Order Conversion', ha='center', fontsize=8.5, fontweight='bold', color=TEXT_BLACK)

    steps_right = [
        ('4.1 Bid Submission & Rate Filter\nValidates bid qty >= MOQ', 74.5, 76),
        ('4.2 Mandi Fairness Calculator\nBenchmarks bid against live APMC', 74.5, 60),
        ('4.3 Counter-Offer Dispatcher\nFarmer counters with revised price', 74.5, 44),
        ('4.4 Atomic Inventory Lock\nPrisma $transaction stock decrement', 74.5, 28),
        ('4.5 Order Record Generator\nCreates pending order & triggers WS', 74.5, 12)
    ]

    for title, x, y in steps_right:
        b = FancyBboxPatch((x-18, y-5), 36, 10, boxstyle="round,pad=0.3", facecolor='#F8F9FA', edgecolor=BORDER_BLACK, lw=1.2)
        ax.add_patch(b)
        ax.text(x, y, title, ha='center', va='center', fontsize=7.2, fontweight='bold', color=TEXT_BLACK)

    for y_top in [71, 55, 39, 23]:
        ax.annotate('', xy=(25.5, y_top-2), xytext=(25.5, y_top),
                    arrowprops=dict(arrowstyle='->', color=BORDER_BLACK, lw=1.3))
        ax.annotate('', xy=(74.5, y_top-2), xytext=(74.5, y_top),
                    arrowprops=dict(arrowstyle='->', color=BORDER_BLACK, lw=1.3))

    plt.tight_layout(pad=0)
    fig.savefig('report_assets/figure_2_5_dfd_level_2.png', dpi=150)
    plt.close()
    print('Generated B&W figure_2_5_dfd_level_2.png')

# ==============================================================================
# 6. FIGURE 3.1: Complete UML Class Diagram
# ==============================================================================
def gen_figure_3_1():
    fig, ax = create_base_canvas('Figure 3.1: Complete UML Class Diagram (Domain, Controller & Service Entities)', h=6.5)

    def draw_class(x, y, w, h_head, h_body, name, attrs, methods):
        box_hdr = patches.Rectangle((x, y + h_body), w, h_head, facecolor='#000000', edgecolor='#000000')
        ax.add_patch(box_hdr)
        ax.text(x + w/2, y + h_body + h_head/2, name, ha='center', va='center', fontsize=7.8, fontweight='bold', color='#FFFFFF')

        box_body = patches.Rectangle((x, y), w, h_body, facecolor='#FFFFFF', edgecolor='#000000', lw=1.2)
        ax.add_patch(box_body)

        line_y = y + h_body * 0.55
        ax.plot([x, x + w], [line_y, line_y], color='#000000', lw=0.8, linestyle='--')

        attr_text = '\n'.join(attrs)
        ax.text(x + 1, y + h_body * 0.76, attr_text, va='center', fontsize=6.2, color='#000000', fontfamily='monospace')

        meth_text = '\n'.join(methods)
        ax.text(x + 1, y + h_body * 0.27, meth_text, va='center', fontsize=6.2, color='#000000', fontfamily='monospace')

    draw_class(2, 54, 28, 4, 30, 'User (Domain Model)',
               ['+ id: UUID', '+ email: string', '+ phone: string', '+ role: UserRole', '+ district: string', '+ state: string'],
               ['+ validateCredentials()', '+ getActiveListings()', '+ canBid(): boolean'])

    draw_class(36, 54, 28, 4, 30, 'Listing (Domain Model)',
               ['+ id: UUID', '+ crop: string', '+ category: CropCategory', '+ quantity: Decimal', '+ pricePerQuintal: Decimal', '+ status: ListingStatus'],
               ['+ verifyPhoto(buffer)', '+ reserveStock(qty)', '+ softDelete()'])

    draw_class(70, 54, 28, 4, 30, 'Bid (B2B Negotiation)',
               ['+ id: UUID', '+ listingId: UUID', '+ buyerId: UUID', '+ proposedPrice: Decimal', '+ proposedQuantity: Decimal', '+ status: BidStatus'],
               ['+ accept(): Order', '+ counter(price)', '+ reject(reason)'])

    draw_class(2, 6, 28, 4, 36, 'Order (Inventory Ledger)',
               ['+ id: UUID', '+ listingId: UUID', '+ buyerId: UUID', '+ agreedPrice: Decimal', '+ quantity: Decimal', '+ paymentMode: COD | ONLINE', '+ status: OrderStatus'],
               ['+ markConfirmed()', '+ markFulfilled()', '+ cancel(reason)'])

    draw_class(36, 6, 28, 4, 36, 'CropPhotoVerifier (AI Service)',
               ['- apiKey: string', '- modelHierarchy: list', '- cropDictionary: map', '+ fallbackAllowed: bool'],
               ['+ verifyCropPhoto(buffer, crop)', '+ testCropMismatch()', '+ matchCropCategory()'])

    draw_class(70, 6, 28, 4, 36, 'MandiPriceService (APMC Feed)',
               ['- cacheMap: Map', '- ttlMinutes: number', '+ agmarknetApiUrl: string'],
               ['+ fetchModalPrice(crop, state)', '+ get90DayHistory(crop)', '+ calculateFairness(bidPrice)'])

    ax.annotate('', xy=(36, 69), xytext=(30, 69), arrowprops=dict(arrowstyle='->', color='#000000', lw=1.2))
    ax.text(31, 70.5, '1', fontsize=7, fontweight='bold', color=TEXT_BLACK)
    ax.text(34.5, 70.5, '0..*', fontsize=7, fontweight='bold', color=TEXT_BLACK)

    ax.annotate('', xy=(70, 69), xytext=(64, 69), arrowprops=dict(arrowstyle='->', color='#000000', lw=1.2))
    ax.text(65, 70.5, '1', fontsize=7, fontweight='bold', color=TEXT_BLACK)
    ax.text(68.5, 70.5, '0..*', fontsize=7, fontweight='bold', color=TEXT_BLACK)

    ax.annotate('', xy=(16, 46), xytext=(40, 54), arrowprops=dict(arrowstyle='->', color='#000000', lw=1.2))
    ax.text(38, 51, '1', fontsize=7, fontweight='bold', color=TEXT_BLACK)
    ax.text(18, 48, '0..*', fontsize=7, fontweight='bold', color=TEXT_BLACK)

    ax.annotate('', xy=(50, 46), xytext=(50, 54), arrowprops=dict(arrowstyle='->', color='#000000', lw=1.2, ls='--'))
    ax.text(51, 49, '<<verifies>>', fontsize=6.5, color=TEXT_BLACK, fontweight='bold')

    ax.annotate('', xy=(84, 46), xytext=(84, 54), arrowprops=dict(arrowstyle='->', color='#000000', lw=1.2, ls='--'))
    ax.text(85, 49, '<<benchmarks>>', fontsize=6.5, color=TEXT_BLACK, fontweight='bold')

    plt.tight_layout(pad=0)
    fig.savefig('report_assets/figure_3_1_class_diagram.png', dpi=150)
    plt.close()
    print('Generated B&W figure_3_1_class_diagram.png')

# ==============================================================================
# 7. FIGURE 3.2: Sequence Diagram - Case 1
# ==============================================================================
def gen_figure_3_2():
    fig, ax = create_base_canvas('Figure 3.2: Sequence Diagram - Farmer Produce Listing with Multimodal AI Verification (Case 1)')

    lifelines = [
        ('Farmer (User)', 12),
        ('ListingForm (UI)', 30),
        ('ListingsService', 50),
        ('CropPhotoVerifier', 70),
        ('Supabase DB / S3', 90)
    ]

    for title, x in lifelines:
        box = FancyBboxPatch((x-9, 84), 18, 6, boxstyle="round,pad=0.2", facecolor='#FFFFFF', edgecolor=BORDER_BLACK, lw=1.2)
        ax.add_patch(box)
        ax.text(x, 87, title, ha='center', va='center', fontsize=7.2, fontweight='bold', color=TEXT_BLACK)
        ax.plot([x, x], [84, 6], color='#888888', lw=1.2, linestyle='--')

    def msg(y, x1, x2, text, is_return=False):
        ls = '--' if is_return else '-'
        ax.annotate('', xy=(x2, y), xytext=(x1, y),
                    arrowprops=dict(arrowstyle='->', color=BORDER_BLACK, lw=1.2, linestyle=ls))
        ax.text((x1+x2)/2, y + 1.2, text, fontsize=6.8, fontweight='bold', color=TEXT_BLACK, ha='center')

    def act(x, y_top, y_bot):
        bar = patches.Rectangle((x-1, y_bot), 2, y_top - y_bot, facecolor='#EAECEE', edgecolor=BORDER_BLACK, lw=1)
        ax.add_patch(bar)

    act(30, 80, 10)
    act(50, 76, 12)
    act(70, 72, 40)
    act(90, 36, 16)

    msg(80, 12, 30, '1: Select crop "Wheat" & upload JPEG')
    msg(76, 30, 50, '2: POST /api/v1/listings (multipart payload)')
    msg(72, 50, 70, '3: verifyCropPhoto(buffer, "wheat")')
    msg(64, 70, 70, '4: Invoke Gemini 3.6 Flash Vision API')
    msg(56, 70, 70, '5: [Model returns { match: true, confidence: 0.94 }]')
    msg(48, 70, 50, '6: Verification Result: VALID_CROP', is_return=True)
    msg(40, 50, 90, '7: uploadFileToS3(buffer, "wheat-102.jpg")')
    msg(32, 90, 50, '8: S3 Public URL generated', is_return=True)
    msg(24, 50, 90, '9: INSERT INTO "Listing" (status: ACTIVE)')
    msg(18, 90, 50, '10: Listing record created', is_return=True)
    msg(14, 50, 30, '11: HTTP 201 Created { listingId }', is_return=True)
    msg(10, 30, 12, '12: Render Success Banner & Redirect', is_return=True)

    plt.tight_layout(pad=0)
    fig.savefig('report_assets/figure_3_2_sequence_case1.png', dpi=150)
    plt.close()
    print('Generated B&W figure_3_2_sequence_case1.png')

# ==============================================================================
# 8. FIGURE 3.3: Sequence Diagram - Case 2
# ==============================================================================
def gen_figure_3_3():
    fig, ax = create_base_canvas('Figure 3.3: Sequence Diagram - Buyer B2B Price Negotiation & Atomic Order Conversion (Case 2)')

    lifelines = [
        ('Buyer UI', 12),
        ('Farmer UI', 32),
        ('BidsController', 52),
        ('OrdersService', 72),
        ('Prisma $transaction', 92)
    ]

    for title, x in lifelines:
        box = FancyBboxPatch((x-9, 84), 18, 6, boxstyle="round,pad=0.2", facecolor='#FFFFFF', edgecolor=BORDER_BLACK, lw=1.2)
        ax.add_patch(box)
        ax.text(x, 87, title, ha='center', va='center', fontsize=7.2, fontweight='bold', color=TEXT_BLACK)
        ax.plot([x, x], [84, 6], color='#888888', lw=1.2, linestyle='--')

    def msg(y, x1, x2, text, is_return=False):
        ls = '--' if is_return else '-'
        ax.annotate('', xy=(x2, y), xytext=(x1, y),
                    arrowprops=dict(arrowstyle='->', color=BORDER_BLACK, lw=1.2, linestyle=ls))
        ax.text((x1+x2)/2, y + 1.2, text, fontsize=6.6, fontweight='bold', color=TEXT_BLACK, ha='center')

    def act(x, y_top, y_bot):
        bar = patches.Rectangle((x-1, y_bot), 2, y_top - y_bot, facecolor='#EAECEE', edgecolor=BORDER_BLACK, lw=1)
        ax.add_patch(bar)

    act(12, 80, 70)
    act(52, 78, 14)
    act(32, 68, 48)
    act(72, 44, 18)
    act(92, 36, 22)

    msg(78, 12, 52, '1: POST /api/v1/bids (offer: ₹2200/q, qty: 50)')
    msg(72, 52, 32, '2: WebSocket notification:new (Bid received)')
    msg(64, 32, 52, '3: PATCH /api/v1/bids/:id (action: COUNTER, price: ₹2250)')
    msg(56, 52, 12, '4: WebSocket notification:new (Counter-offer: ₹2250)')
    msg(48, 12, 52, '5: PATCH /api/v1/bids/:id (action: ACCEPT)')
    msg(42, 52, 72, '6: convertBidToOrder(bidId, buyerId)')
    msg(36, 72, 92, '7: BEGIN $transaction (lock row FOR UPDATE)')
    msg(30, 92, 92, '8: Decrement Listing quantity (100 -> 50)')
    msg(24, 92, 72, '9: INSERT INTO "Order" (status: PENDING)', is_return=True)
    msg(18, 72, 52, '10: Order #ORD-8491 created', is_return=True)
    msg(14, 52, 12, '11: HTTP 200 OK { orderId, newStatus }', is_return=True)
    msg(10, 52, 32, '12: HTTP 200 Stock Decremented & Notified', is_return=True)

    plt.tight_layout(pad=0)
    fig.savefig('report_assets/figure_3_3_sequence_case2.png', dpi=150)
    plt.close()
    print('Generated B&W figure_3_3_sequence_case2.png')

# ==============================================================================
# 9. FIGURE 3.4 & 3.5: Collaboration Diagrams
# ==============================================================================
def gen_figure_3_4_and_3_5():
    fig, ax = create_base_canvas('Figure 3.4: Collaboration Diagram - Dynamic Produce Verification (Case 1)')
    
    nodes1 = [
        (':FarmerUI', 18, 70),
        (':ListingsController', 50, 70),
        (':CropPhotoVerifier', 82, 70),
        (':ListingRepository', 50, 25),
        (':GeminiVisionAPI', 82, 25)
    ]
    for name, x, y in nodes1:
        box = FancyBboxPatch((x-14, y-7), 28, 14, boxstyle="round,pad=0.3", facecolor='#FFFFFF', edgecolor=BORDER_BLACK, lw=1.4)
        ax.add_patch(box)
        ax.text(x, y, name, ha='center', va='center', fontsize=8.2, fontweight='bold', color=TEXT_BLACK)

    def link_msg(x1, y1, x2, y2, msg_list, is_vert=False):
        ax.plot([x1, x2], [y1, y2], color='#000000', lw=1.2)
        mid_x, mid_y = (x1+x2)/2, (y1+y2)/2
        for idx, (m_text, m_dir) in enumerate(msg_list):
            offset = (idx - 0.5) * 3.5
            sym = ' -> ' if m_dir else ' <- '
            if is_vert:
                ax.text(mid_x + 1.5, mid_y + offset, m_text + sym, fontsize=6.8, fontweight='bold', color=TEXT_BLACK, va='center')
            else:
                ax.text(mid_x, mid_y + 2.5 + offset, m_text + sym, fontsize=6.8, fontweight='bold', color=TEXT_BLACK, ha='center')

    link_msg(32, 70, 36, 70, [('1: submitListing(data)', True), ('6: returnSuccess(201)', False)])
    link_msg(64, 70, 68, 70, [('2: verifyPhoto(buf)', True), ('5: photoValid()', False)])
    link_msg(82, 63, 82, 32, [('3: invokeVisionModel()', True), ('4: returnMatchLabel()', False)], is_vert=True)
    link_msg(50, 63, 50, 32, [('7: insertListingRecord()', True), ('8: returnCreatedRow()', False)], is_vert=True)

    plt.tight_layout(pad=0)
    fig.savefig('report_assets/figure_3_4_collaboration_case1.png', dpi=150)
    plt.close()
    print('Generated B&W figure_3_4_collaboration_case1.png')

    fig, ax = create_base_canvas('Figure 3.5: Collaboration Diagram - B2B Bidding & Order State Machine (Case 2)')
    
    nodes2 = [
        (':BuyerUI', 18, 70),
        (':BidsController', 50, 70),
        (':FarmerUI', 82, 70),
        (':DatabaseTx', 50, 25),
        (':SocketNotifier', 82, 25)
    ]
    for name, x, y in nodes2:
        box = FancyBboxPatch((x-14, y-7), 28, 14, boxstyle="round,pad=0.3", facecolor='#FFFFFF', edgecolor=BORDER_BLACK, lw=1.4)
        ax.add_patch(box)
        ax.text(x, y, name, ha='center', va='center', fontsize=8.2, fontweight='bold', color=TEXT_BLACK)

    link_msg(32, 70, 36, 70, [('1: createBid(offer)', True), ('6: notifyOrderAccepted()', False)])
    link_msg(64, 70, 68, 70, [('2: alertBidOffer()', True), ('3: acceptBidAction()', False)])
    link_msg(50, 63, 50, 32, [('4: runTransaction()', True), ('5: commitStockDeduction()', False)], is_vert=True)
    link_msg(82, 63, 82, 32, [('7: emitNotification()', True)], is_vert=True)

    plt.tight_layout(pad=0)
    fig.savefig('report_assets/figure_3_5_collaboration_case2.png', dpi=150)
    plt.close()
    print('Generated B&W figure_3_5_collaboration_case2.png')

# ==============================================================================
# 10. FIGURE 3.6: UML State Chart Diagrams
# ==============================================================================
def gen_figure_3_6():
    fig, ax = create_base_canvas('Figure 3.6: UML State Chart Diagrams - Listing & Order Lifecycles')

    c1 = FancyBboxPatch((3, 4), 45, 86, boxstyle="round,pad=0.5", facecolor='#FFFFFF', edgecolor=BORDER_BLACK, lw=1.4)
    ax.add_patch(c1)
    ax.text(25.5, 87, 'Case 1: Produce Listing State Machine', ha='center', fontsize=8.2, fontweight='bold', color=TEXT_BLACK)

    c_s1 = Circle((25.5, 80), 1.6, facecolor=BORDER_BLACK)
    ax.add_patch(c_s1)

    states1 = [
        ('Draft Listing', 25.5, 68),
        ('Active (Public Marketplace)', 25.5, 50),
        ('Sold Out (Quantity = 0)', 25.5, 30),
        ('Removed / Soft-Deleted', 25.5, 12)
    ]
    for name, x, y in states1:
        box = FancyBboxPatch((x-18, y-5), 36, 10, boxstyle="round,pad=0.4", facecolor='#F8F9FA', edgecolor=BORDER_BLACK, lw=1.2)
        ax.add_patch(box)
        ax.text(x, y, name, ha='center', va='center', fontsize=7.5, fontweight='bold', color=TEXT_BLACK)

    def trans(x1, y1, x2, y2, label=''):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle='->', color=BORDER_BLACK, lw=1.2))
        if label:
            ax.text((x1+x2)/2 + 1, (y1+y2)/2, label, fontsize=6.2, fontweight='bold', color=TEXT_BLACK, va='center')

    trans(25.5, 78.4, 25.5, 73, 'init()')
    trans(25.5, 63, 25.5, 55, 'publish() [Photo Verified]')
    trans(25.5, 45, 25.5, 35, 'orderPlaced() [Stock == 0]')
    trans(25.5, 25, 25.5, 17, 'farmerDelete() / adminModerate()')

    c2 = FancyBboxPatch((52, 4), 45, 86, boxstyle="round,pad=0.5", facecolor='#FFFFFF', edgecolor=BORDER_BLACK, lw=1.4)
    ax.add_patch(c2)
    ax.text(74.5, 87, 'Case 2: B2B Order & Negotiation State Machine', ha='center', fontsize=8.2, fontweight='bold', color=TEXT_BLACK)

    c_s2 = Circle((74.5, 80), 1.6, facecolor=BORDER_BLACK)
    ax.add_patch(c_s2)

    states2 = [
        ('Bid Submitted / Under Review', 74.5, 68),
        ('Order Pending (Stock Locked)', 74.5, 50),
        ('Order Confirmed (COD / Paid)', 74.5, 32),
        ('Fulfilled / Closed', 74.5, 14)
    ]
    for name, x, y in states2:
        box = FancyBboxPatch((x-18, y-5), 36, 10, boxstyle="round,pad=0.4", facecolor='#F8F9FA', edgecolor=BORDER_BLACK, lw=1.2)
        ax.add_patch(box)
        ax.text(x, y, name, ha='center', va='center', fontsize=7.5, fontweight='bold', color=TEXT_BLACK)

    trans(74.5, 78.4, 74.5, 73, 'submitBid()')
    trans(74.5, 63, 74.5, 55, 'acceptBid() [atomic lock]')
    trans(74.5, 45, 74.5, 37, 'confirmPayment() / COD Select')
    trans(74.5, 27, 74.5, 19, 'deliveryReceiptVerified()')

    ax.annotate('', xy=(93, 20), xytext=(93, 68),
                arrowprops=dict(arrowstyle='->', color=BORDER_BLACK, lw=1.2, connectionstyle="arc3,rad=0.4"))
    ax.text(97, 44, 'cancel()\n[Stock\nRestored]', fontsize=6.2, color=TEXT_BLACK, fontweight='bold', ha='center')

    plt.tight_layout(pad=0)
    fig.savefig('report_assets/figure_3_6_state_chart.png', dpi=150)
    plt.close()
    print('Generated B&W figure_3_6_state_chart.png')

# ==============================================================================
# 11. FIGURE 4.1 & 4.2: Component & Deployment Architectural Diagrams
# ==============================================================================
def gen_figure_4_1_and_4_2():
    fig, ax = create_base_canvas('Figure 4.1 & 4.2: Component & Deployment Architectural Diagrams')

    c1 = FancyBboxPatch((3, 4), 45, 86, boxstyle="round,pad=0.5", facecolor='#FFFFFF', edgecolor=BORDER_BLACK, lw=1.4)
    ax.add_patch(c1)
    ax.text(25.5, 87, 'Figure 4.1: Component Diagram (UML 2.0)', ha='center', fontsize=8.2, fontweight='bold', color=TEXT_BLACK)

    comps = [
        ('<<component>>\nNext.js 16 Web UI (App Router)', 25.5, 76),
        ('<<component>>\nExpress 5 REST API Gateway', 25.5, 61),
        ('<<component>>\nListings & CropVerifier Service', 15.5, 45),
        ('<<component>>\nBids & Orders State Machine', 35.5, 45),
        ('<<component>>\nMandi Benchmark & Cache Engine', 15.5, 28),
        ('<<component>>\nGrounded Kisan AI RAG Service', 35.5, 28),
        ('<<component>>\nPrisma ORM Data Access Layer', 25.5, 12)
    ]

    for title, x, y in comps:
        w = 17 if x != 25.5 else 36
        box = FancyBboxPatch((x - w/2, y-5), w, 10, boxstyle="round,pad=0.3", facecolor='#F8F9FA', edgecolor=BORDER_BLACK, lw=1.1)
        ax.add_patch(box)
        ax.text(x, y, title, ha='center', va='center', fontsize=6.6, fontweight='bold', color=TEXT_BLACK)

    ax.annotate('', xy=(25.5, 66), xytext=(25.5, 71), arrowprops=dict(arrowstyle='->', color=BORDER_BLACK, lw=1.1))
    ax.annotate('', xy=(15.5, 50), xytext=(22, 56), arrowprops=dict(arrowstyle='->', color=BORDER_BLACK, lw=1.1))
    ax.annotate('', xy=(35.5, 50), xytext=(29, 56), arrowprops=dict(arrowstyle='->', color=BORDER_BLACK, lw=1.1))
    ax.annotate('', xy=(25.5, 17), xytext=(25.5, 23), arrowprops=dict(arrowstyle='->', color=BORDER_BLACK, lw=1.1))

    c2 = FancyBboxPatch((52, 4), 45, 86, boxstyle="round,pad=0.5", facecolor='#FFFFFF', edgecolor=BORDER_BLACK, lw=1.4)
    ax.add_patch(c2)
    ax.text(74.5, 87, 'Figure 4.2: Deployment Diagram (Physical Topology)', ha='center', fontsize=8.2, fontweight='bold', color=TEXT_BLACK)

    deploy_nodes = [
        ('<<device>> Client Smartphone / Workstation\n[Browser: Chrome / Edge / Safari | TLS 1.3]', 74.5, 75),
        ('<<execution environment>> Vercel Edge CDN\n[Next.js SSR & Static Assets Host]', 74.5, 58),
        ('<<execution environment>> Render Cloud Host\n[Docker Container: Node.js 24 + Express 5]', 74.5, 41),
        ('<<cloud database>> Supabase Cloud Platform\n[PostgreSQL 17 DB + S3 Object Storage]', 74.5, 24),
        ('<<cloud service>> Google Cloud Platform\n[Gemini 3.6 Flash & Multimodal Vision API]', 74.5, 10)
    ]

    for title, x, y in deploy_nodes:
        box = FancyBboxPatch((x - 19, y-5), 38, 10, boxstyle="round,pad=0.3", facecolor='#F8F9FA', edgecolor=BORDER_BLACK, lw=1.1)
        ax.add_patch(box)
        ax.text(x, y, title, ha='center', va='center', fontsize=6.6, fontweight='bold', color=TEXT_BLACK)

    ax.annotate('', xy=(74.5, 63), xytext=(74.5, 70), arrowprops=dict(arrowstyle='<->', color=BORDER_BLACK, lw=1.1))
    ax.text(75.5, 66.5, 'HTTPS / WSS', fontsize=6, fontweight='bold', color=TEXT_BLACK)

    ax.annotate('', xy=(74.5, 46), xytext=(74.5, 53), arrowprops=dict(arrowstyle='<->', color=BORDER_BLACK, lw=1.1))
    ax.text(75.5, 49.5, 'REST API / JSON', fontsize=6, fontweight='bold', color=TEXT_BLACK)

    ax.annotate('', xy=(74.5, 29), xytext=(74.5, 36), arrowprops=dict(arrowstyle='<->', color=BORDER_BLACK, lw=1.1))
    ax.text(75.5, 32.5, 'TCP / PGSSL', fontsize=6, fontweight='bold', color=TEXT_BLACK)

    ax.annotate('', xy=(74.5, 15), xytext=(74.5, 19), arrowprops=dict(arrowstyle='<->', color=BORDER_BLACK, lw=1.1))
    ax.text(75.5, 17, 'HTTPS REST', fontsize=6, fontweight='bold', color=TEXT_BLACK)

    plt.tight_layout(pad=0)
    fig.savefig('report_assets/figure_4_1_component_deployment.png', dpi=150)
    plt.close()
    print('Generated B&W figure_4_1_component_deployment.png')

if __name__ == '__main__':
    gen_figure_2_1()
    gen_figure_2_2()
    gen_figure_2_3()
    gen_figure_2_4()
    gen_figure_2_5()
    gen_figure_3_1()
    gen_figure_3_2()
    gen_figure_3_3()
    gen_figure_3_4_and_3_5()
    gen_figure_3_6()
    gen_figure_4_1_and_4_2()
    print('All B&W diagrams generated successfully!')
