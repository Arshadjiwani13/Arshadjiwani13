#!/usr/bin/env python3
"""Generate Daily Payments & Fintech Intelligence Brief – December 14, 2026."""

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

DATE   = "December 14, 2026"
OUTPUT = "/home/user/Arshadjiwani13/Daily_Payments_Fintech_Brief_2026-12-14.pdf"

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
        [[Paragraph("Daily Payments &amp; Fintech Intelligence Brief", s["cover_title"])],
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
    tag_para     = Paragraph(f"<font color='white'><b> {tag} </b></font>", ParagraphStyle(
        "tag", fontSize=8, fontName="Helvetica-Bold", textColor=WHITE, backColor=NAVY,
        leading=11, borderPadding=3))
    novelty_para = Paragraph(f"<font color='white'><b> {novelty} </b></font>", ParagraphStyle(
        "nov", fontSize=8, fontName="Helvetica-Bold", textColor=WHITE, backColor=GREEN,
        leading=11, borderPadding=3))
    reg_para     = Paragraph(f"<b>Region:</b> {region}", ParagraphStyle(
        "reg", fontSize=8, fontName="Helvetica", textColor=HexColor("#333333"), leading=11))
    play_para    = Paragraph(f"<b>Players:</b> {players}", ParagraphStyle(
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
            "headline": "FedNow Cross-Border Capability Confirmed for January 2027 — Fed Sets Go-Live Date",
            "what": (
                "The Federal Reserve Financial Services published its implementation date on December 4, 2026, "
                "confirming that FedNow's cross-border capability will go live in January 2027. Under the "
                "framework, FedNow will process the U.S. domestic leg of an international payment while "
                "designated intermediary banks handle the international portion through established "
                "correspondent banking arrangements. The Clearing House's RTP network approved a parallel "
                "rule change earlier in 2026 for cross-border flows, meaning both major U.S. real-time "
                "rails will support international payments simultaneously from early 2027."
            ),
            "why": [
                "Both FedNow and RTP enabling cross-border use cases simultaneously creates a structural "
                "shift in USD corridor infrastructure — PSPs and corporate banks must decide quickly "
                "which rail to position on for intermediary and correspondent roles.",
                "FedNow's domestic-leg model preserves correspondent banking for the international leg, "
                "avoiding direct competition with SWIFT while expanding instant USD settlement access "
                "for use cases including international payroll, property transfers, and treasury flows.",
                "Early adopter Payall and others testing new message formats in Q4 2026 will have a "
                "first-mover advantage when volume opens in January — a compressed competitive window.",
                "USD dollar network effects strengthen: FedNow's global access reinforces USD as the "
                "dominant settlement currency for international real-time flows, with geopolitical "
                "implications for alternative currency corridors.",
            ],
            "region": "United States / Global",
            "players": "Federal Reserve, U.S. banks, Payall, correspondent banks, cross-border PSPs, TCH/RTP",
            "tag": "RTP / Cross-Border / Infrastructure",
            "novelty": "New today",
        },
        {
            "num": "2.",
            "headline": "SWIFT Defers ISO 20022 Structured Address Deadline — New Target June 2027",
            "what": (
                "SWIFT accepted a community request on August 27, 2026 to postpone the November 2026 "
                "mandatory structured-address deadline under CBPR+ (the cross-border ISO 20022 ruleset). "
                "The network validation that would have rejected fully unstructured postal addresses "
                "from November 14, 2026 has been deferred. SWIFT confirmed a new target of June 12, 2027 "
                "for Standards Release 2026, with the structured address migration now embedded in that "
                "cycle. The European Payments Council mirrored the move by removing the November 2026 "
                "unstructured address end-date from SEPA scheme milestones pending a new date."
            ),
            "why": [
                "The deferral reflects systemic data quality gaps across the global banking network — "
                "a significant proportion of institutions have not completed postal address enrichment "
                "programs for their corporate client base.",
                "June 2027 is a hard backstop: the deferral buys six months but compresses an already "
                "tight runway for institutions still running legacy unstructured address data pipelines.",
                "AML and sanctions screening efficacy is directly tied to structured address data quality; "
                "the delay perpetuates a systemic risk gap in cross-border payment oversight.",
                "Corporate treasury and ERP/TMS vendors now have a revised integration target, but those "
                "who treated the November 2026 date as the planning horizon will need to recalibrate "
                "roadmaps without losing momentum.",
            ],
            "region": "Global / Europe",
            "players": "SWIFT, CBPR+ community, EPC/SEPA, correspondent banks, TMS/ERP vendors, corporate treasuries",
            "tag": "Infrastructure / Regulation",
            "novelty": "Follow-up with material update",
        },
        {
            "num": "3.",
            "headline": "MAS Launches SG Digital Ledger and Know Your Agent Protocol — Tokenized Settlement Goes Operational",
            "what": (
                "At the Singapore FinTech Festival in November 2026, MAS announced it would rename the "
                "Singapore Dollar Test Network (SDTN) to SG Digital Ledger as it transitions from "
                "testing to operational use for tokenized asset settlement. MAS also issued S$100 million "
                "in tokenized bills settled in wholesale CBDC — the first live government securities "
                "issuance on the platform. Concurrently, MAS unveiled a Know Your Agent (KYA) protocol "
                "framework for financial institutions to exchange verified information about AI agents "
                "acting on behalf of customers — covering agent identity, authority, mandate scope, and "
                "provenance — ahead of an Agentic Money Sandbox planned for 2027."
            ),
            "why": [
                "SG Digital Ledger's move from test to operational marks a milestone: Singapore now "
                "has live government securities settlement on tokenized infrastructure, anchoring "
                "institutional credibility for tokenized money as a settlement medium.",
                "The KYA protocol addresses a critical governance gap as AI agents begin initiating "
                "financial transactions — establishing Singapore as the first jurisdiction to publish "
                "a structured framework for agent-to-institution trust.",
                "Agentic finance is not theoretical: the Agentic Money Sandbox signals MAS expects "
                "autonomous AI agents moving tokenized deposits to become a production reality within "
                "12–18 months.",
                "Combined, these moves position Singapore as the global frontier jurisdiction for "
                "programmable, tokenized, and AI-enabled payment infrastructure — with material "
                "implications for institutions building next-generation treasury and payment products.",
            ],
            "region": "Singapore / Asia-Pacific",
            "players": "MAS, Singapore banks, Association of Banks in Singapore, wholesale CBDC participants, AI agent developers",
            "tag": "Infrastructure / RTP / Market Structure",
            "novelty": "Escalation / broader impact today",
        },
        {
            "num": "4.",
            "headline": "Thunes and Hecto Financial Launch Instant Cross-Border Payout Network Across Asia and Europe",
            "what": (
                "Singapore-based Thunes and South Korea's Hecto Financial announced a strategic "
                "partnership on December 8, 2026 to deliver instant consumer-to-consumer payouts "
                "via bank accounts and mobile wallets. The combined network covers Bangladesh, "
                "Japan, the Philippines, the United Kingdom, and the EU — targeting high-volume "
                "remittance corridors that remain dependent on slow and expensive traditional "
                "rails. Thunes simultaneously announced it had agreed to acquire Januar, a Danish "
                "MiCA-licensed digital-asset and payments firm, to bring stablecoin custody, "
                "conversion, and payout capabilities in-house."
            ),
            "why": [
                "Combining Hecto Financial's South Korean banking connectivity with Thunes's "
                "global payout network creates a materially stronger corridor offering for "
                "high-volume Asia-Pacific remittance flows — particularly Korea-to-ASEAN and "
                "Korea-to-UK worker remittance corridors.",
                "The Januar acquisition signals that Thunes is building a stablecoin-native "
                "payout layer alongside its fiat rails — a strategic hedge against stablecoin "
                "disruption of traditional remittance infrastructure.",
                "This deal type — instant network + regulated digital asset license — is becoming "
                "a template: Rain's acquisition of DiPocket (EMI license + Visa/Mastercard "
                "membership) reflects the same pattern of stablecoin infrastructure firms "
                "acquiring regulated payment licenses for real-world distribution.",
                "FSB data showing 43% of wholesale cross-border payments still take over an hour "
                "confirms the market gap these partnerships are targeting.",
            ],
            "region": "Asia-Pacific / Europe",
            "players": "Thunes, Hecto Financial, Januar (Denmark), Stripe Bridge, Rain, DiPocket",
            "tag": "Cross-Border / Wallets / M&A",
            "novelty": "New today",
        },
        {
            "num": "5.",
            "headline": "Stripe Bridge Expands Stablecoin Payouts to 30+ Countries — Corridor Scale Becomes Real",
            "what": (
                "On December 9, 2026, Stripe announced that its Bridge stablecoin infrastructure "
                "had expanded payouts to more than 30 countries. The expansion covers emerging "
                "market corridors where stablecoin-to-local-currency conversion provides a "
                "material speed and cost advantage over correspondent banking. The announcement "
                "comes weeks after Allium data showed stablecoin payment volumes reached $482 "
                "billion in the first nine months of 2026, up 45% year-on-year — with USDC and "
                "USDT dominant in cross-border B2B and consumer remittance flows."
            ),
            "why": [
                "Stripe's global distribution reach combined with Bridge's stablecoin infrastructure "
                "positions it as a credible competitor to traditional cross-border payment providers "
                "in emerging markets — particularly in corridors with USD stablecoin liquidity depth.",
                "The 45% year-on-year growth in stablecoin payment volume ($482bn in 9M 2026) is "
                "no longer a speculative trend: it is a structurally significant flow that banks "
                "and PSPs must address in their product and treasury strategies.",
                "Mastercard's $1.8bn acquisition of BVNK (closed August 2026) and Stripe's Bridge "
                "expansion signal that the two dominant card networks are both building stablecoin "
                "settlement infrastructure — compressing the window for independent stablecoin "
                "payment infrastructure to remain differentiated.",
                "For corridor-specific PSPs and remittance operators, stablecoin payout capability "
                "is transitioning from a differentiator to a table-stakes capability by mid-2027.",
            ],
            "region": "Global / Emerging Markets",
            "players": "Stripe, Bridge, USDC (Circle), USDT (Tether), Mastercard, BVNK, Allium",
            "tag": "Stablecoins / Cross-Border / Product Launch",
            "novelty": "New today",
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
            "headline": "Rain Acquires DiPocket: Stablecoin Infrastructure Firm Gains EMI License and Card Network Access",
            "what": (
                "Rain, a stablecoin payments infrastructure provider, acquired DiPocket, a licensed "
                "e-money institution holding Visa and Mastercard principal memberships across the UK "
                "and EEA. The acquisition gives Rain a regulated payment institution license and "
                "direct access to Visa and Mastercard card networks without a sponsor bank dependency — "
                "a critical structural upgrade enabling Rain to offer stablecoin-funded debit and "
                "prepaid card products at scale across Europe."
            ),
            "why": (
                "This acquisition follows the same strategic logic as Stripe's Bridge and Mastercard's "
                "BVNK deals: stablecoin infrastructure firms are acquiring EMI licenses and card "
                "network memberships to close the last mile from blockchain rails to real-world payment "
                "acceptance. Rain's move gives it a regulated wrapper that dramatically expands product "
                "scope — bridging stablecoin wallets directly into Visa/Mastercard acceptance networks "
                "without requiring a sponsoring bank."
            ),
            "strategic": "Stablecoin-to-card infrastructure consolidation is accelerating — independent EMI licenses are becoming the scarce asset that unlocks full-stack payout capability.",
        },
        {
            "num": "2.",
            "headline": "Pave Bank Receives ADGM In-Principle Approval — Digital Banking Footprint Expands in UAE",
            "what": (
                "On December 10, 2026, Pave Bank received in-principle approval from the Abu Dhabi "
                "Global Market (ADGM) Financial Services Regulatory Authority to establish a bank "
                "branch in the UAE. Pave Bank focuses on digital-native banking for businesses, with "
                "an emphasis on cross-border payment flows and treasury services. The ADGM approval "
                "marks an expansion of digital banking infrastructure in Abu Dhabi's international "
                "financial centre — a jurisdiction that has significantly accelerated fintech licensing "
                "activity through 2026."
            ),
            "why": (
                "ADGM's growing roster of digital-first bank approvals signals Abu Dhabi's intent to "
                "build a fintech banking hub that complements the broader UAE Central Bank licensing "
                "regime. For payments professionals, ADGM-licensed digital banks offer an alternative "
                "regulatory pathway for cross-border product origination that sits outside CBUAE's "
                "direct perimeter — with implications for how payment infrastructure firms structure "
                "their UAE operating models."
            ),
            "strategic": "ADGM is emerging as a preferred licensing venue for digital-native banks targeting UAE cross-border and treasury payment flows — watch for increased ADGM activity through H1 2027.",
        },
        {
            "num": "3.",
            "headline": "FSB Report: 43% of Wholesale Cross-Border Payments Still Take More Than One Hour",
            "what": (
                "The Financial Stability Board's 2026 progress report on cross-border payments found "
                "that 43% of wholesale cross-border payments still take more than one hour to reach "
                "recipients, despite the G20 roadmap targets calling for near-real-time settlement by "
                "2027. The FSB identified persistent bottlenecks including time-zone fragmentation, "
                "compliance hold queues, liquidity management constraints at correspondent banks, "
                "and uneven ISO 20022 adoption across jurisdictions as the primary drag factors."
            ),
            "why": (
                "With the G20 cross-border payments targets midpoint approaching in 2027, the FSB's "
                "data confirms that headline ambition is running ahead of operational reality. The "
                "43% figure provides a meaningful baseline against which FedNow's January cross-border "
                "launch, Nexus's live rollout, and stablecoin corridor expansion should be measured. "
                "For product leaders, this underscores that speed improvements in cross-border "
                "payments are still a credible competitive differentiator — not yet commoditized."
            ),
            "strategic": "The FSB's 43% figure is a benchmark, not just a datapoint — use it to frame the addressable market for real-time cross-border product positioning heading into 2027.",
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
            "▶  Both major U.S. real-time rails go cross-border in January — USD settlement infrastructure is being redrawn.",
            "FedNow and RTP enabling cross-border use cases simultaneously from January 2027 is a "
            "structural inflection point for USD corridor architecture. The question is no longer "
            "whether domestic instant rails will reach international flows — it is which intermediaries "
            "and PSPs will capture the new correspondent, liquidity, and technology layer that this "
            "model requires. First-mover positioning over the next 60 days matters."
        ),
        (
            "▶  Stablecoin infrastructure is consolidating around regulated payment licenses — not competing with them.",
            "Mastercard/BVNK, Rain/DiPocket, Thunes/Januar, and Stripe/Bridge all reflect the same "
            "strategic logic: stablecoin payment infrastructure needs a regulated payment license and "
            "card network access to close the last mile. The era of stablecoin firms operating purely "
            "on-chain is ending. EMI licenses, scheme memberships, and regulated payout rails are "
            "the scarce assets being acquired at premium. This consolidation will compress the number "
            "of credible independent stablecoin payment infrastructure providers within 12–18 months."
        ),
        (
            "▶  Singapore is building the global template for tokenized + AI-agentic payment infrastructure.",
            "MAS's SG Digital Ledger, the KYA protocol, and the upcoming Agentic Money Sandbox are "
            "not isolated initiatives — they form a coherent stack for programmable, AI-enabled, "
            "tokenized payments. No other jurisdiction has published a formal agent-to-institution "
            "trust framework. This positions Singapore as the jurisdiction where next-generation "
            "payment infrastructure standards will be prototyped before global adoption."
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
            "1.  Act on FedNow cross-border positioning now — the January 2027 window is 6 weeks away.",
            "With both FedNow and RTP enabling cross-border functionality from January 2027, the "
            "competitive race to position as a designated intermediary or preferred correspondent "
            "for the international leg has begun. Product leaders should identify whether their "
            "institutions are eligible and motivated to become designated intermediaries, begin "
            "technical integration planning for the new ISO 20022 message formats, and assess "
            "which corporate client segments (international payroll, treasury, insurance, property) "
            "represent the highest-value early-mover use cases."
        ),
        (
            "2.  Treat the SWIFT structured address deferral as a 6-month reprieve, not a reset.",
            "The June 2027 deadline is firm. Institutions that use the deferral to slow-roll "
            "their ISO 20022 address enrichment programs risk hitting the June wall with the "
            "same data quality gaps that caused the November deferral. Product and operations "
            "leaders should use the additional six months to accelerate — not pause — structured "
            "address enrichment programs, with a secondary benefit of improving AML screening "
            "precision and reducing sanctions false-positive rates as a measurable return."
        ),
        (
            "3.  Stablecoin payout corridors are a live product decision in 2027 — assess your exposure.",
            "With Stripe Bridge in 30+ countries, stablecoin volume growing at 45% year-on-year, "
            "and Mastercard embedding BVNK infrastructure, stablecoin payout capability is "
            "transitioning from fintech differentiator to mainstream expectation for cross-border "
            "PSPs. Product leaders should assess which of their current corridors face margin "
            "compression from stablecoin alternatives by mid-2027, and whether a stablecoin "
            "payout capability belongs in the 2027 product roadmap as a defensive or offensive position."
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
            "●  Philippines BSP Non-Bank Payment Initiation Rules — Implementation Details Imminent.",
            "BSP's public consultation on payment initiation rules for non-banks closed December 11, "
            "2026. Final rules are expected in Q1 2027. This will define whether non-bank PSPs and "
            "fintech platforms can initiate account-to-account payments from Philippine bank accounts "
            "without a sponsoring bank — a material open banking milestone for a remittance-heavy "
            "market with strong inbound corridor flows from the UAE, Singapore, and the UK."
        ),
        (
            "●  MAS Agentic Money Sandbox — Governance Precedent for AI-Initiated Payments.",
            "MAS's planned Agentic Money Sandbox (2027) will allow banks to test AI agents moving "
            "tokenized deposits within defined mandates before live deployment. The sandbox's rules "
            "and safeguard model will set international precedent for how AI-initiated payments are "
            "governed. Any institution building AI agent capabilities for treasury, collections, or "
            "disbursements should track this closely — it may define the global standard for agentic "
            "payment authorization and liability."
        ),
        (
            "●  G20 Cross-Border Payments Roadmap — 2027 Midpoint Review Approaches.",
            "The G20 cross-border payments roadmap targets a cost ceiling of 3% and near-real-time "
            "settlement for retail transfers by end-2027. With FedNow/RTP going cross-border, Nexus "
            "in live implementation, and stablecoin volumes growing at 45%, the FSB's 2027 midpoint "
            "review will assess whether the five target pillars are on track. The review will likely "
            "also address the role of regulated stablecoins and tokenized deposits in the roadmap — "
            "a potential policy catalyst for how stablecoin payment infrastructure is regulated globally."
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
        "Federal Reserve (federalreserve.gov), MAS (mas.gov.sg), SWIFT (swift.com), BIS (bis.org), "
        "FSB (fsb.org), Stripe, Mastercard, Thunes, Rain, Allium, ADGM/FSRA, "
        "American Banker, PYMNTS, The Paypers, The Block, Crypto Briefing, "
        "FT Partners, White &amp; Case, Behind Fintech, TN Global.",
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
