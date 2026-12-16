#!/usr/bin/env python3
"""Generate Daily Payments & Fintech Intelligence Brief – December 16, 2026."""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether
)
from reportlab.platypus import PageBreak
from reportlab.lib.colors import HexColor

DATE = "December 16, 2026"
OUTPUT = "/home/user/Arshadjiwani13/Daily_Payments_Fintech_Brief_2026-12-16.pdf"

NAVY   = HexColor("#0F3782")
LBLUE  = HexColor("#4A90D9")
LGRAY  = HexColor("#F0F4FF")
MGRAY  = HexColor("#6E6E6E")
GREEN  = HexColor("#287840")
WHITE  = colors.white
BLACK  = colors.black
SILVER = HexColor("#DDDDDD")


def build_styles():
    base = getSampleStyleSheet()
    return {
        "cover_title": ParagraphStyle("cover_title", fontSize=26, textColor=WHITE,
                                      fontName="Helvetica-Bold", alignment=TA_CENTER,
                                      leading=32),
        "cover_sub":   ParagraphStyle("cover_sub",   fontSize=14, textColor=HexColor("#B4D2FF"),
                                      fontName="Helvetica",       alignment=TA_CENTER, leading=20),
        "sec_hdr":     ParagraphStyle("sec_hdr", fontSize=12, textColor=NAVY,
                                      fontName="Helvetica-Bold", leading=16, spaceBefore=6),
        "headline":    ParagraphStyle("headline", fontSize=10.5, textColor=NAVY,
                                      fontName="Helvetica-Bold", leading=14, spaceBefore=8),
        "sub_lbl":     ParagraphStyle("sub_lbl", fontSize=9,  textColor=HexColor("#404040"),
                                      fontName="Helvetica-Bold", leading=12, spaceBefore=4),
        "body":        ParagraphStyle("body", fontSize=9.5, textColor=BLACK,
                                      fontName="Helvetica", leading=13, alignment=TA_JUSTIFY,
                                      spaceBefore=2),
        "bullet":      ParagraphStyle("bullet", fontSize=9.5, textColor=BLACK,
                                      fontName="Helvetica", leading=13, leftIndent=12,
                                      bulletIndent=2, spaceBefore=1),
        "italic":      ParagraphStyle("italic", fontSize=9.5, textColor=HexColor("#333333"),
                                      fontName="Helvetica-Oblique", leading=13,
                                      leftIndent=8, spaceBefore=2, alignment=TA_JUSTIFY),
        "theme_title": ParagraphStyle("theme_title", fontSize=9.5, textColor=NAVY,
                                      fontName="Helvetica-Bold", leading=13, spaceBefore=6),
        "watchlbl":    ParagraphStyle("watchlbl", fontSize=9, textColor=NAVY,
                                      fontName="Helvetica-Bold", leading=13, spaceBefore=6),
        "footer_note": ParagraphStyle("footer_note", fontSize=7.5, textColor=MGRAY,
                                      fontName="Helvetica-Oblique", leading=11,
                                      alignment=TA_JUSTIFY, spaceBefore=6),
    }


def cover_block(s):
    tbl = Table(
        [[Paragraph("Daily Payments &amp; Fintech Intelligence Brief", s["cover_title"]),],
         [Paragraph(DATE, s["cover_sub"])],
         [Spacer(1, 6*mm)]],
        colWidths=[170*mm]
    )
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), NAVY),
        ("TOPPADDING",    (0,0), (-1,-1), 8),
        ("BOTTOMPADDING", (0,0), (-1,-1), 8),
    ]))
    return tbl


def section_header(number, title, s):
    tbl = Table(
        [[Paragraph(f"{number}  {title}", s["sec_hdr"])]],
        colWidths=[170*mm]
    )
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), LGRAY),
        ("TOPPADDING",    (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING",   (0,0), (-1,-1), 6),
    ]))
    return tbl


def tag_row(tag, novelty, region, players, s):
    tag_para    = Paragraph(f"<font color='white'><b> {tag} </b></font>", ParagraphStyle(
        "tag", fontSize=8, fontName="Helvetica-Bold", textColor=WHITE, backColor=NAVY,
        leading=11, borderPadding=3))
    novelty_para = Paragraph(f"<font color='white'><b> {novelty} </b></font>", ParagraphStyle(
        "nov", fontSize=8, fontName="Helvetica-Bold", textColor=WHITE, backColor=GREEN,
        leading=11, borderPadding=3))
    reg_para    = Paragraph(f"<b>Region:</b> {region}", ParagraphStyle(
        "reg", fontSize=8, fontName="Helvetica", textColor=HexColor("#333333"), leading=11))
    play_para   = Paragraph(f"<b>Players:</b> {players}", ParagraphStyle(
        "play", fontSize=8, fontName="Helvetica", textColor=HexColor("#333333"), leading=11))
    tbl = Table(
        [[tag_para, novelty_para, "", ""],
         [reg_para, "", play_para, ""]],
        colWidths=[38*mm, 40*mm, 12*mm, 80*mm]
    )
    tbl.setStyle(TableStyle([
        ("SPAN",          (2,1),(3,1)),
        ("SPAN",          (2,0),(3,0)),
        ("VALIGN",        (0,0),(-1,-1), "MIDDLE"),
        ("TOPPADDING",    (0,0),(-1,-1), 2),
        ("BOTTOMPADDING", (0,0),(-1,-1), 2),
    ]))
    return tbl


def bullets(items, s):
    return [Paragraph(f"• &nbsp; {item}", s["bullet"]) for item in items]


def build_story(s):
    story = []

    # Cover
    story.append(cover_block(s))
    story.append(Spacer(1, 8*mm))

    # ── SECTION 1 ──────────────────────────────────────────────────────────────
    story.append(section_header("1.", "TOP PAYMENTS HEADLINES", s))
    story.append(Spacer(1, 3*mm))

    headlines = [
        {
            "num": "1.",
            "headline": "G20 Doral Declaration Omits Cross-Border Payments — A Telling Policy Silence",
            "what": (
                "The G20 leaders' Doral Declaration, issued December 15, 2026 at the conclusion of "
                "the US-hosted G20 Summit in Miami, contains no mention of cross-border payments "
                "targets, stablecoins, or digital assets. This marks a sharp departure from recent "
                "G20 communiqués that explicitly reaffirmed the FSB's G20 Roadmap for Enhancing "
                "Cross-Border Payments. G20 finance ministers had restated the roadmap targets just "
                "three months prior, making the leaders-level omission a material political signal "
                "about the prioritisation of payments infrastructure at the highest level."
            ),
            "why": [
                "The FSB's 2027 targets are already off-track: only 35.4% of retail payments met "
                "the 1-hour delivery target in 2025, and the global average cost of retail "
                "cross-border payments has seen no measurable improvement since 2023.",
                "A leadership-level omission risks reducing political accountability and bilateral "
                "urgency just as the 2027 deadline approaches — weakening the governance pressure "
                "that has driven regulatory and infrastructure investment.",
                "For multilateral payment infrastructure projects (Nexus, mBridge, SWIFT CBPR+ "
                "evolution), continued G20 political endorsement is a material prerequisite for "
                "jurisdiction-level commitment and investment.",
                "The silence on digital assets and stablecoins, despite significant 2026 market "
                "developments including Mastercard/BVNK and UAE Digital Dirham, signals unresolved "
                "political consensus among leading economies.",
            ],
            "region": "Global / G20",
            "players": "G20 Finance Ministers, FSB, SWIFT, BIS, multilateral IPS projects",
            "tag": "Market Structure / Cross-Border",
            "novelty": "New today",
        },
        {
            "num": "2.",
            "headline": "SWIFT ISO 20022: Structured Address Deadline Passes Without Resolution — New Date Still Pending",
            "what": (
                "SWIFT deferred the November 2026 deadline for fully structured postal address fields "
                "in ISO 20022 payment messages following formal community requests in August 2026. "
                "The deferral removed the requirement for structured country code and town name "
                "fields that were due from all CBPR+ participants by November. SWIFT committed to "
                "providing an updated timeline by December 2026, but as of December 16, no new "
                "structured address deadline has been published. This is the second major extension "
                "to the structured address migration, following the original MT-to-MX coexistence "
                "period extension. Positively, more than 98% of payment instructions are now sent "
                "in ISO 20022 format — the coexistence migration itself is essentially complete."
            ),
            "why": [
                "The continued absence of structured address data is a residual AML/sanctions "
                "screening weakness: unstructured free-form address fields reduce the precision of "
                "automated screening tools and generate elevated false positive rates.",
                "Banks mid-way through data remediation programs face renewed timeline uncertainty, "
                "with risk of investment stalling if the new deadline is perceived as negotiable.",
                "The 98% ISO 20022 adoption milestone is genuinely significant — the format "
                "migration battle is effectively won, shifting focus to the data quality layer.",
                "SEPA is on a parallel track: the European Payments Council was similarly evaluating "
                "a new end date for structured addresses in SEPA credit transfers and direct debits "
                "as of late October 2026, with no published outcome yet.",
            ],
            "region": "Global / Europe",
            "players": "SWIFT, EPC, correspondent banks, corporate treasuries, TMS/ERP vendors",
            "tag": "Infrastructure / Regulation",
            "novelty": "Follow-up with material update",
        },
        {
            "num": "3.",
            "headline": "EPC and Alloy Reports: AI-Enabled Fraud Has Structurally Reshaped the Payment Threat Landscape",
            "what": (
                "Two major fraud research reports published in December converge on the same finding: "
                "AI-enabled fraud has moved from emerging to mainstream. The European Payments "
                "Council's 2026 Payment Threats and Fraud Trends Report (December 3) describes "
                "criminals combining AI-generated phishing, voice cloning, and deepfakes with social "
                "engineering and mobile malware — and flags digital-wallet provisioning fraud and "
                "NFC relay attacks as specific emerging vectors. Alloy's 2027 State of Fraud Report "
                "(December 14) finds account takeover has displaced synthetic identity fraud as the "
                "top concern among US financial organisations, with authorised push payment scams "
                "also in the top tier. Virtually all surveyed organisations now deploy AI/ML in "
                "fraud prevention, with 92% reporting measurable improvement."
            ),
            "why": [
                "Digital wallet provisioning fraud is a direct consequence of tokenisation at scale: "
                "as card-on-file and wallet tokens proliferate across RTP and open banking contexts, "
                "the provisioning lifecycle becomes the primary attack vector.",
                "NFC relay attack risk is growing as tap-to-pay and contactless payment volumes "
                "increase — a structural concern for proximity payment security architects.",
                "The convergence of AI fraud tools with authorised push payment mechanics creates "
                "a compound risk: victims are manipulated into initiating legitimate payment "
                "instructions, making detection and recovery harder.",
                "The near-universal AI adoption in fraud prevention closes the gap between attacker "
                "and defender sophistication — competitive advantage now lies in data depth and "
                "real-time orchestration, not just model quality.",
            ],
            "region": "Europe / United States / Global",
            "players": "EPC, Alloy, payment firms, digital wallet providers, card networks, PSPs",
            "tag": "Fraud-Risk",
            "novelty": "New today",
        },
        {
            "num": "4.",
            "headline": "UK Open Banking Reset: FCA Becomes Sole Regulator as VRPs Advance to Commercial Scheme",
            "what": (
                "The UK government is on track to lay a statutory instrument under the Data (Use "
                "and Access) Act 2025 by end-2026 to establish a long-term Open Banking regulatory "
                "framework, with the FCA replacing the Joint Regulatory Oversight Committee (JROC) "
                "as the UK's sole Open Banking regulator. Variable Recurring Payments (VRPs) have "
                "taken a material step forward: the FCA formally recognised the UK Payments "
                "Initiative scheme in June 2026, allowing commercial VRP services beyond the "
                "existing sweeping use case. The FCA also committed to consulting on a full "
                "long-term regulatory framework by end-2026. UK open banking payments reached 351 "
                "million transactions in 2025, up 57% year on year."
            ),
            "why": [
                "Single-regulator consolidation removes the ambiguity that JROC created and gives "
                "Open Banking a clearer governance home — a prerequisite for attracting ecosystem "
                "investment in infrastructure and merchant integrations.",
                "Commercial VRPs represent the most significant untapped A2A opportunity in the "
                "UK: subscription billing, utility payments, and recurring merchant use cases can "
                "now move off card rails onto bank-to-bank flows with real-time crediting.",
                "The pending fair-fee framework for enhanced Open Banking services will shape "
                "bank monetisation models and PSP pricing dynamics — material for anyone building "
                "or distributing Open Banking payment products.",
                "The 57% volume growth rate confirms structural rather than incremental adoption "
                "momentum: UK A2A is becoming mainstream payment infrastructure.",
            ],
            "region": "United Kingdom",
            "players": "FCA, UK Payments Initiative, Open Banking Limited, PSPs, neobanks, merchants",
            "tag": "Open Finance / Regulation",
            "novelty": "Escalation / broader impact today",
        },
        {
            "num": "5.",
            "headline": "Singapore: SPaN Scheme Handover Completes End-2026, PayNow Gen2 Roadmap Published",
            "what": (
                "Singapore Payments Network (SPaN), the nonprofit entity established by MAS and the "
                "Association of Banks in Singapore in 2025, is completing its full administrative "
                "handover of Singapore's eight national payment schemes by end-2026. MAS and ABS "
                "simultaneously published the PayNow Generation 2 Phase 2 implementation report "
                "(November 2026), setting out the next wave of PayNow enhancements: clearer dispute, "
                "refund, and scam-recovery rules through updated P2M scheme rules; QR interoperability "
                "via SGQR+; deep-linking for e-commerce and government payments; high-value and "
                "high-volume functions; and a micropayments rail. MAS also held its 14th supervisory "
                "roundtable with China's National Financial Regulatory Administration on December 7."
            ),
            "why": [
                "SPaN's governance consolidation transforms Singapore's payment scheme management "
                "from a bank-consortium model to a purpose-built infrastructure entity — aligning "
                "Singapore with global best practice (similar to Pay.UK, NPP Australia).",
                "PayNow Gen2's P2M scheme rules for dispute and scam recovery address a critical "
                "trust gap in A2A payments: the absence of chargeback-equivalent protections has "
                "been a barrier to merchant and consumer adoption.",
                "SGQR+ interoperability and the planned micropayments rail position Singapore's "
                "domestic RTP infrastructure for the next wave of use case expansion — from "
                "transport through micro-commerce.",
                "The MAS-China regulatory roundtable, the 14th, reflects sustained bilateral "
                "dialogue that has historically preceded fintech licensing and payment connectivity "
                "developments between both markets.",
            ],
            "region": "Singapore",
            "players": "MAS, ABS, SPaN, PayNow, Singapore banking ecosystem",
            "tag": "RTP / Infrastructure / Regulation",
            "novelty": "Escalation / broader impact today",
        },
    ]

    for h in headlines:
        block = []
        block.append(Paragraph(f"{h['num']}  {h['headline']}", s["headline"]))
        block.append(Paragraph("What happened:", s["sub_lbl"]))
        block.append(Paragraph(h["what"], s["body"]))
        block.append(Paragraph("Why it matters:", s["sub_lbl"]))
        block.extend(bullets(h["why"], s))
        block.append(Spacer(1, 2*mm))
        block.append(tag_row(h["tag"], h["novelty"], h["region"], h["players"], s))
        block.append(Spacer(1, 3*mm))
        block.append(HRFlowable(width="100%", thickness=0.5, color=SILVER))
        block.append(Spacer(1, 3*mm))
        story.append(KeepTogether(block))

    # ── SECTION 2 ──────────────────────────────────────────────────────────────
    story.append(PageBreak())
    story.append(section_header("2.", "MAJOR FINTECH HEADLINES", s))
    story.append(Spacer(1, 3*mm))

    fintech = [
        {
            "num": "1.",
            "headline": "Mastercard + BVNK: On-Chain/Off-Chain Integration Now Live Across 130+ Countries",
            "what": (
                "Mastercard completed its $1.4 billion acquisition of BVNK — a London-based "
                "stablecoin infrastructure provider — in August 2026. The White &amp; Case December "
                "2026 Financial Institutions M&amp;A report names it the defining strategic move in "
                "payments M&amp;A this year. BVNK operates across 130+ countries on major blockchain "
                "networks and provides direct connectivity between on-chain stablecoin flows and "
                "traditional fiat payment rails. Mastercard had announced the deal in March 2026 at "
                "a headline price of up to $1.8 billion including contingent consideration; the "
                "final cash consideration was $1.4 billion."
            ),
            "why": (
                "The strategic significance has not diminished since close: Mastercard now possesses "
                "the infrastructure to position itself as the settlement layer for stablecoin-to-fiat "
                "conversion at global scale — a capability that rivals Visa's USDC settlement "
                "experiments and anticipates CBDC interoperability requirements. For payment "
                "processors, PSPs, and correspondent banks, Mastercard's on-chain/off-chain "
                "integration creates a materially new competitive dynamic in treasury, B2B, and "
                "cross-border payment corridors."
            ),
            "strategic": "Mastercard has acquired the stablecoin infrastructure layer — the competitive question for 2027 is who controls the connectivity standards between on-chain and fiat settlement.",
        },
        {
            "num": "2.",
            "headline": "Chime Acquires Stride Bank for $590M — Consumer Fintech Charter-Buying Accelerates",
            "what": (
                "Chime, the largest US neobank by account volume, agreed in September 2026 to "
                "acquire Stride Bank for $590 million in cash, with the deal expected to close in "
                "H1 2027. Stride Bank is a federally chartered institution and existing Chime "
                "sponsor bank. The acquisition converts Chime's sponsor-bank relationship into "
                "direct bank ownership, eliminating sponsor-bank fees, reducing regulatory "
                "intermediation, and giving Chime direct access to Fed settlement infrastructure. "
                "GreenGrowth Partners' December 7 B2C BankTech update noted similar charter-buying "
                "strategies among other consumer fintechs navigating the post-BAAS regulatory "
                "environment."
            ),
            "why": (
                "Charter acquisition reflects the maturing of the BaaS model: as sponsor-bank "
                "regulatory costs, revenue-sharing friction, and Fed oversight expectations on "
                "sponsor banks have risen, the economic case for direct charters has strengthened "
                "for scaled fintechs. For product leaders, this means a new generation of "
                "neobanks gaining direct control over their settlement and product rails — "
                "removing the sponsor-bank intermediation layer that has constrained product "
                "velocity and margin. It also raises competitive pressure on traditional banks, "
                "who now face fintechs with both distribution scale and direct charter authority."
            ),
            "strategic": "BaaS intermediation economics are breaking down at scale — chartering is becoming a strategic necessity for fintechs above a certain size.",
        },
    ]

    for h in fintech:
        block = []
        block.append(Paragraph(f"{h['num']}  {h['headline']}", s["headline"]))
        block.append(Paragraph("What happened:", s["sub_lbl"]))
        block.append(Paragraph(h["what"], s["body"]))
        block.append(Paragraph("Why it matters to fintech / payments:", s["sub_lbl"]))
        block.append(Paragraph(h["why"], s["body"]))
        block.append(Paragraph("Strategic relevance:", s["sub_lbl"]))
        block.append(Paragraph(h["strategic"], s["italic"]))
        block.append(Spacer(1, 3*mm))
        block.append(HRFlowable(width="100%", thickness=0.5, color=SILVER))
        block.append(Spacer(1, 3*mm))
        story.append(KeepTogether(block))

    # ── SECTION 3 ──────────────────────────────────────────────────────────────
    story.append(section_header("3.", "WHAT MATTERS MOST", s))
    story.append(Spacer(1, 3*mm))

    themes = [
        (
            "▶  G20 political will on cross-border payments is wavering — just as the 2027 deadline looms.",
            "The Doral Declaration omission is not an accident; it reflects genuine political fragmentation "
            "over digital asset governance, stablecoin oversight, and the architecture of future payment "
            "infrastructure. With FSB targets materially off-track and the 2027 deadline 12 months away, "
            "the absence of leaders-level reaffirmation increases the risk of targets slipping or being "
            "quietly retired. The burden of progress shifts entirely to multilateral technical bodies "
            "and bilateral infrastructure projects."
        ),
        (
            "▶  AI-enabled fraud is not an incremental risk — it is a structural redesign of the threat model.",
            "The EPC and Alloy reports, taken together, signal that AI has democratised sophisticated fraud "
            "tooling. Digital wallet provisioning, NFC relay, and AI-driven social engineering are not "
            "separate vectors but interconnected attack chains that exploit the seams between payment "
            "channels. Fraud prevention is shifting from post-transaction detection to pre-authorisation "
            "identity and behavioural orchestration — a product and infrastructure challenge, not just an ops one."
        ),
        (
            "▶  Open Banking and A2A are maturing from experiment to regulated infrastructure.",
            "UK Open Banking's FCA consolidation, commercial VRPs, and Singapore's SPaN governance "
            "reform both represent the same underlying transition: A2A and open payment infrastructure "
            "is moving from regulatory sandbox into durable, scheme-governed, institutionally accountable "
            "payment architecture. The window for incumbents and challengers to position on the commercial "
            "VRP and A2A product layer is closing as governance frameworks solidify."
        ),
    ]

    for title, body in themes:
        story.append(Paragraph(title, s["theme_title"]))
        story.append(Paragraph(body, s["body"]))
        story.append(Spacer(1, 3*mm))

    # ── SECTION 4 ──────────────────────────────────────────────────────────────
    story.append(section_header("4.", "IMPLICATIONS FOR A PAYMENTS PRODUCT LEADER", s))
    story.append(Spacer(1, 3*mm))

    implications = [
        (
            "1.  Treat the G20 omission as a signal to strengthen your bilateral infrastructure bets.",
            "If multilateral political pressure on cross-border payment reform is weakening, the "
            "players who win will be those building bilateral interoperability (Nexus corridors, "
            "CBDC bridges, stablecoin settlement) rather than waiting for a G20-mandated global "
            "standard. Revisit your cross-border product roadmap and ask which corridors are viable "
            "on bilateral infrastructure alone — and which depend on multilateral commitment."
        ),
        (
            "2.  Reframe fraud prevention as a product design problem, not a risk operations task.",
            "AI-enabled fraud at the provisioning and authorisation layer cannot be solved by "
            "monitoring alone. Product leaders must assess whether wallet onboarding flows, "
            "payment initiation UX, and authentication design are actively reducing social "
            "engineering surface area. The 92% AI adoption in fraud prevention means the "
            "baseline is now universal — competitive differentiation is in real-time orchestration "
            "across identity, device, behavioural, and payment signals."
        ),
        (
            "3.  Map your UK and Singapore open banking product roadmap to the new governance reality.",
            "UK commercial VRPs are live as a scheme; FCA will consult on the full long-term "
            "framework by end-2026. Singapore's SPaN governance handover is complete. These are "
            "not future events — they are the new operating environment. If your product roadmap "
            "still treats A2A as an emerging channel, it needs to be updated. The real question "
            "is where you will play: infrastructure provider, scheme participant, merchant "
            "enabler, or end-to-end payment experience layer."
        ),
    ]

    for title, body in implications:
        block = []
        block.append(Paragraph(title, s["theme_title"]))
        block.append(Paragraph(body, s["body"]))
        block.append(Spacer(1, 2*mm))
        story.append(KeepTogether(block))

    # ── SECTION 5 ──────────────────────────────────────────────────────────────
    story.append(section_header("5.", "OPTIONAL WATCHLIST — Watch Next", s))
    story.append(Spacer(1, 3*mm))

    watchlist = [
        (
            "●  SWIFT structured address new deadline — expected December/January announcement.",
            "SWIFT committed to publishing a new timeline for the structured address migration by "
            "December 2026. No announcement has emerged as of today. Watch the SWIFT newsroom "
            "in coming weeks — the new deadline will restart data remediation timelines for banks "
            "and corporate clients globally and potentially trigger updated ERP/TMS vendor releases."
        ),
        (
            "●  EU PSD3 / PSR publication in Official Journal — Q1 2027 expected.",
            "Following provisional political agreement in late 2025, PSD3 and the Payment Services "
            "Regulation are approaching formal publication. Watch for the Official Journal date, "
            "which starts the applicability clock (targeted Q2/Q3 2028). The PSR's open banking "
            "and enhanced consumer protection provisions will shape platform requirements for "
            "every PSP and bank operating in the eurozone."
        ),
        (
            "●  UAE Digital Dirham — confirmation of 2026 financial institution adoption mandate.",
            "The CBUAE reportedly set a 2026 deadline for all licensed UAE financial institutions "
            "to adopt the Digital Dirham. No formal confirmation of compliance status or regulatory "
            "enforcement action has emerged. Watch for CBUAE statements in Q1 2027 on adoption "
            "metrics and any extension or enforcement mechanism — this will signal the real pace "
            "of wholesale CBDC operationalisation in the GCC."
        ),
    ]

    for title, body in watchlist:
        block = []
        block.append(Paragraph(title, s["watchlbl"]))
        block.append(Paragraph(body, s["body"]))
        block.append(Spacer(1, 2*mm))
        story.append(KeepTogether(block))

    # Disclaimer
    story.append(Spacer(1, 4*mm))
    story.append(HRFlowable(width="100%", thickness=0.3, color=SILVER))
    story.append(Paragraph(
        "This briefing is compiled from publicly available sources including central bank publications, "
        "regulatory releases, and reputable financial media. It is intended for informational purposes "
        "only and does not constitute investment, legal, or regulatory advice. Key sources: "
        "G20 / ANI News (Doral Declaration, Dec 15 2026), SWIFT (swift.com), OneSafe / FSB "
        "(cross-border payments targets), EPC (2026 Payment Threats &amp; Fraud Trends Report, Dec 3 "
        "2026), Alloy (2027 State of Fraud Report, Dec 14 2026), UK HM Treasury (Modernising Payment "
        "Services Consultation, Jul 2026), FCA, MAS (mas.gov.sg), Mastercard / BVNK investor releases "
        "(SEC filings, Aug 2026), White &amp; Case (Financial Institutions M&amp;A Dec 2026), "
        "GreenGrowth Partners (Dec 7 2026), The Paypers, PYMNTS, FFNews.",
        s["footer_note"]
    ))

    return story


def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MGRAY)
    canvas.drawCentredString(
        A4[0]/2, 12*mm,
        f"Daily Payments & Fintech Intelligence Brief  |  {DATE}  |  Page {doc.page}"
    )
    canvas.setStrokeColor(SILVER)
    canvas.setLineWidth(0.3)
    canvas.line(20*mm, 15*mm, A4[0]-20*mm, 15*mm)
    canvas.restoreState()


def main():
    doc = SimpleDocTemplate(
        OUTPUT,
        pagesize=A4,
        leftMargin=20*mm, rightMargin=20*mm,
        topMargin=18*mm,  bottomMargin=20*mm,
        title=f"Daily Payments & Fintech Intelligence Brief – {DATE}",
        author="Payments Intelligence",
        subject="Daily global payments and fintech briefing"
    )
    s = build_styles()
    story = build_story(s)
    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    print(f"PDF created: {OUTPUT}")


if __name__ == "__main__":
    main()
