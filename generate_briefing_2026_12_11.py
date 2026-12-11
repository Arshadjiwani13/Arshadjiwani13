#!/usr/bin/env python3
"""Generate Daily Payments & Fintech Intelligence Brief – December 11, 2026."""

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

DATE   = "December 11, 2026"
OUTPUT = "/home/user/Arshadjiwani13/Daily_Payments_Fintech_Brief_2026-12-11.pdf"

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
            "headline": "Federal Reserve Finalizes FedNow Cross-Border Rule; Live January 4, 2027",
            "what": (
                "On December 1, 2026, the Federal Reserve published a final rule amending Regulation J "
                "to allow FedNow participants to use designated correspondent bank intermediaries for "
                "the international leg of a cross-border payment. The rule takes effect January 4, 2027. "
                "FedNow handles only the U.S. domestic instant settlement leg; international routing "
                "continues through existing correspondent banking arrangements. Participation in "
                "cross-border transactions remains optional for institutions through at least 2028. "
                "The Clearing House's RTP network approved a parallel rule change in 2026, with "
                "first cross-border RTP transactions expected in Q1 2027."
            ),
            "why": [
                "This is a structural milestone: for the first time, the Fed's real-time settlement "
                "rail is formally open to cross-border flows, forcing a reassessment of USD corridor "
                "architecture across correspondent banks, PSPs, and fintechs.",
                "Both major U.S. instant rails — FedNow and RTP — are moving cross-border simultaneously, "
                "creating a convergence moment that narrows SWIFT's MT-based hold on domestic USD legs "
                "and raises competitive pressure on card and stablecoin cross-border players.",
                "Optional participation through 2028 limits near-term reach, but the rule crystallises "
                "the intermediary model — designating which correspondent banks and specialist PSPs "
                "will own the cross-border infrastructure layer for instant USD.",
                "FX complexity, multi-jurisdiction compliance, and uneven FedNow adoption among smaller "
                "U.S. institutions remain execution risks. The first real transactions will reveal "
                "which corridors and intermediaries move fastest.",
            ],
            "region": "United States / Global",
            "players": "Federal Reserve, U.S. banks, TCH RTP, correspondent banks, cross-border PSPs",
            "tag": "Cross-Border / RTP / Infrastructure",
            "novelty": "New today",
        },
        {
            "num": "2.",
            "headline": "UAE Jisr CBDC Platform Expands: Azerbaijan Signs As Lead Participant",
            "what": (
                "On November 30, 2026, the Central Bank of the UAE (CBUAE) and the Central Bank of "
                "Azerbaijan signed an agreement under which Azerbaijan joins Jisr as a lead participant. "
                "Jisr — the CBUAE's wholesale CBDC-based cross-border payment platform — launched in "
                "November 2025 for a UAE-China corridor. Azerbaijan's commercial banks can now settle "
                "cross-border payments using CBDCs on the platform once individual institutions complete "
                "onboarding. The first transaction on the UAE-Azerbaijan corridor — between Azer-Turk "
                "Bank and Abu Dhabi Islamic Bank — has already been executed."
            ),
            "why": [
                "Jisr is evolving from a bilateral pilot into a multi-country CBDC infrastructure. "
                "China and Azerbaijan as early participants define the platform's initial geopolitical "
                "and trade-corridor logic — high-volume, emerging-market corridors where correspondent "
                "banking friction is costly.",
                "Azerbaijan participating in a UAE CBDC scheme without issuing its own digital currency "
                "is a notable model: domestic commercial banks transact in the digital dirham, reducing "
                "FX steps. This positions the UAE dirham as a potential regional digital settlement currency.",
                "The UAE is executing a coherent digital payment infrastructure stack: Jaywan (domestic "
                "card), Instant Payment Interface (IPI), and Jisr (wholesale CBDC cross-border). Banks "
                "and PSPs operating in the GCC must map their infrastructure readiness against each layer.",
                "As Jisr adds corridors, it will increasingly compete with SWIFT for high-value "
                "cross-border wholesale settlement flows in GCC-originated transactions.",
            ],
            "region": "UAE / GCC / Azerbaijan",
            "players": "CBUAE, Central Bank of Azerbaijan, Abu Dhabi Islamic Bank, Azer-Turk Bank, Jisr",
            "tag": "Cross-Border / Infrastructure / Stablecoins",
            "novelty": "Follow-up with material update",
        },
        {
            "num": "3.",
            "headline": "SWIFT ISO 20022 Structured Address Deadline Deferred — New Date Expected This Month",
            "what": (
                "On August 27, 2026, SWIFT announced the deferral of all payments-related changes under "
                "Standards Release 2026, including the structured postal address mandate that had been "
                "set for November 14, 2026. SWIFT committed to announcing the new payments deadline by "
                "December 2026 — meaning an announcement may be imminent. Non-payments changes (securities, "
                "trade) are decoupled and ship in Q1–June 2027. The Federal Reserve simultaneously "
                "rescheduled the Fedwire structured address requirement to late 2027. Despite the "
                "deferral, SWIFT's own data shows over 61% of cross-border payments still carry "
                "unstructured debtor postal addresses."
            ),
            "why": [
                "The deferral removes the November 2026 hard deadline but does not reduce the underlying "
                "data quality problem. The EPC, Bank of England, and SWIFT have each told institutions "
                "to continue migration regardless — the risk of stopping now is a larger remediation "
                "cost when a new hard date arrives.",
                "61%+ unstructured address rates represent a systemic sanctions screening and AML risk. "
                "Institutions relying on message translation (rather than native ISO 20022 processing) "
                "remain exposed to false negatives and false positives in real-time screening.",
                "The sunk-cost problem is real: banks that invested in structured address migration "
                "programs face competitive disadvantage if peers free-ride on repeated deferrals. "
                "SWIFT's credibility as an enforcement authority is at stake with the December announcement.",
                "Fedwire's 2027 delay creates a U.S.-specific gap in a theoretically interoperable global "
                "standard — compounding the fragmentation already visible across SEPA, SWIFT MX, Fedwire, "
                "CHIPS, and RTP implementations.",
            ],
            "region": "Global / US / Europe",
            "players": "SWIFT, Federal Reserve (Fedwire), EPC, global correspondent banks, TMS/ERP vendors",
            "tag": "Infrastructure / Regulation",
            "novelty": "Escalation / broader impact today",
        },
        {
            "num": "4.",
            "headline": "Singapore SPaN Nears Full Operational Readiness; MAS-NFRA Roundtable Signals Cross-Border Priority",
            "what": (
                "Singapore Payments Network (SPaN), the entity established by MAS and ABS to consolidate "
                "governance of Singapore's national payment schemes, has appointed its key leadership team "
                "and confirmed it is approaching operational readiness against an end-2026 target. CEO Derek "
                "Chan confirmed SPaN is assuming governance of FAST, PayNow, Interbank GIRO, SGQR, eGIRO, "
                "and SGD/USD cheque clearing. Separately, on December 7, 2026, MAS and China's National "
                "Financial Regulatory Administration (NFRA) held their 14th supervisory roundtable in "
                "Singapore, covering digital payments, fintech cooperation, and digital asset frameworks. "
                "MAS's PS Act stablecoin consultation closed October 16, 2026 — with an amendment outcome "
                "pending."
            ),
            "why": [
                "SPaN's operational handover consolidates governance of eight national schemes under one "
                "entity for the first time, creating a unified counterparty for scheme policy, pricing, "
                "rulebook management, and cross-border interoperability — including PayNow linkages to "
                "India, Thailand, Malaysia, and the emerging Project Nexus network.",
                "A single governance body for Singapore's payment infrastructure significantly de-risks "
                "bilateral linkage negotiations and positions SPaN as a coherent interlocutor for "
                "regional central banks, SWIFT, and BIS-led multilateral initiatives.",
                "The MAS-NFRA roundtable underscores Singapore-China payments dialogue at a moment when "
                "both markets are advancing CBDC infrastructure (Jisr/Digital Yuan integration). Watch "
                "for any announcement linking PayNow or SPaN to China-side payment infrastructure.",
                "The PS Act stablecoin amendment outcome — expected early 2027 — will determine whether "
                "MAS formalises stablecoin issuance as a regulated payment service, with material "
                "licensing implications for DPT providers holding or issuing stablecoins in Singapore.",
            ],
            "region": "Singapore / Asia-Pacific",
            "players": "MAS, ABS, SPaN, NFRA China, Singapore financial institutions, DPT licensees",
            "tag": "Infrastructure / Market Structure / Regulation",
            "novelty": "Follow-up with material update",
        },
        {
            "num": "5.",
            "headline": "UK Moves to Abolish PSR and Consolidate Payment Regulation Under FCA",
            "what": (
                "Legislation before the UK Parliament — the Financial Services and Markets Bill [HL] — "
                "would abolish the Payment Systems Regulator (PSR) and transfer its functions to the "
                "Financial Conduct Authority (FCA). This follows the FCA already assuming the lead "
                "regulatory role for Open Banking after the wind-down of JROC, the Joint Regulatory "
                "Oversight Committee. A July 2026 HM Treasury consultation proposes modernising the "
                "payment services framework under both the Payment Services Regulations 2017 and the "
                "Data (Use and Access) Act 2025. The FCA and PSR are jointly advancing the commercial "
                "Variable Recurring Payments (VRP) framework in parallel."
            ),
            "why": [
                "Folding the PSR into the FCA is the most significant structural change to UK payment "
                "regulation architecture since the PSR was created in 2015. It ends the dual-regulator "
                "model, reducing regulatory arbitrage but also creating a single point of accountability "
                "for both payment systems oversight and payment service provider conduct.",
                "The FCA's expanded mandate over open banking, VRPs, and payment systems oversight creates "
                "a coherent policy surface for account-to-account payments — potentially accelerating the "
                "commercial VRP rollout that has stalled under the JROC structure.",
                "The consultation on modernising the PSRs signals that the UK is rewriting its core payment "
                "services legal framework, not just patching PSD2 equivalence. Firms will need to monitor "
                "how the new framework handles SCA, liability allocation, and open banking access conditions.",
                "Post-PSR, enforcement authority over designated payment systems (Visa, Mastercard, Faster "
                "Payments, CHAPS) passes to FCA — a consolidation with significant implications for scheme "
                "fee negotiations, interchange regulation, and systemic oversight.",
            ],
            "region": "United Kingdom / Europe",
            "players": "FCA, PSR, HM Treasury, payment institutions, Open Banking Ltd, Visa, Mastercard",
            "tag": "Regulation / Open Finance / Market Structure",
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
            "headline": "US GENIUS Act Stablecoin Regime Takes Effect January 18, 2027 — OCC Rule Finalised",
            "what": (
                "The US GENIUS Act — the first comprehensive federal stablecoin law — is enacted and "
                "takes effect January 18, 2027. The OCC has finalised its implementing rule, requiring "
                "payment stablecoin issuers to maintain 100% reserves in cash, short-term US Treasuries, "
                "Treasury-backed repos, or qualifying money market funds. FDIC rules were published in "
                "April 2026; a Treasury proposal followed in August. In parallel, on December 10, 2026, "
                "the UK issued a statutory instrument carving stablecoin backing assets out of e-money "
                "and collective investment scheme rules, as a precursor to the full FCA/BoE regime "
                "launching October 2027. UAE stablecoin cross-border business payments surged nearly "
                "400% year-on-year to June 2026, per Chainalysis, with $104.8bn in total UAE "
                "cryptocurrency activity in the period."
            ),
            "why": (
                "The GENIUS Act moves the US from regulatory ambiguity to a defined payment stablecoin "
                "perimeter. For payments professionals, this is the threshold moment: stablecoins can "
                "now be treated as a credible regulated payment instrument in US-connected corridors. "
                "The convergence of US, UK, and Singapore frameworks in a 12-month window creates — "
                "for the first time — the conditions for multi-jurisdiction stablecoin payment "
                "interoperability. The UAE's 400% volume growth in crypto cross-border B2B payments "
                "signals that institutional adoption is already running ahead of regulation."
            ),
            "strategic": "2027 is the threshold year for stablecoin payment utility: three major jurisdictions align their frameworks within months of each other, opening the door to regulated cross-border stablecoin flows at institutional scale.",
        },
        {
            "num": "2.",
            "headline": "Bank of America Cross-Border RTP: Brazil Pilot Complete, Global Rollout Underway",
            "what": (
                "Bank of America completed the first pilot transaction on its cross-border real-time "
                "payment solution on September 29, 2026, with Brazil's Bradesco as the first participant. "
                "The solution connects corporate and financial institution clients to real-time payment "
                "rails in Mexico (SPEI), the United Kingdom (Faster Payments Service), and India (UPI), "
                "with inbound real-time USD receipts also supported. The service offers pre-validation "
                "of recipient account details to reduce failed payments, real-time credit confirmation, "
                "and sub-minute delivery for qualifying corridors. CashPro integration is in progress. "
                "The service is targeted at high-volume, low-value payment flows — a direct challenge "
                "to incumbent cross-border PSPs and correspondent banking for trade-settlement adjacents."
            ),
            "why": (
                "BofA's move validates the institutional bank-led model for cross-border RTP: rather "
                "than routing through a third-party PSP, the bank takes direct responsibility for "
                "real-time rail connectivity across corridors. The Brazil pilot — the first live "
                "transaction — signals that the service is past the proof-of-concept phase. For "
                "competing global transaction banks, this raises the pressure to offer equivalent "
                "real-time cross-border capability or risk losing high-frequency client flows to BofA's "
                "treasury management platform. For PSPs and fintechs, the question is now whether "
                "bank-direct real-time cross-border is a threat to their corridor economics."
            ),
            "strategic": "Global transaction banks building direct RTP corridor access — bypassing intermediary PSP layers — are creating a new competitive dynamic in the high-volume cross-border payment market.",
        },
        {
            "num": "3.",
            "headline": "GCC Fintech Resilient: Tabby Gets UAE SVF Licence; Rakbank First Jaywan-Mastercard Issuer",
            "what": (
                "The UAE Central Bank granted Tabby — the region's leading BNPL and financial services "
                "platform — a Stored Value Facilities (SVF) licence, formalising its payment infrastructure "
                "status under UAE regulatory supervision. Separately, Rakbank is set to become the first "
                "bank to issue a Jaywan-Mastercard co-branded credit card, extending the UAE's domestic "
                "card scheme into the premium card segment. Gulf News reports that GCC fintech funding "
                "remains resilient in 2026 despite a broader downturn, with investors backing payments, "
                "embedded finance, and open banking plays across the UAE, Saudi Arabia, and Bahrain."
            ),
            "why": (
                "Tabby's SVF licence transforms it from a credit product into a licensed payment platform "
                "operator — a significant regulatory and product evolution that positions it to compete "
                "directly with banks and payment gateways in the UAE consumer payment space. The "
                "Jaywan-Mastercard co-brand deepens localisation of UAE card infrastructure while "
                "maintaining global acceptance — a model the CBUAE is likely to extend to other "
                "co-branding arrangements. Together, these moves reflect the UAE executing on its "
                "Financial Infrastructure Transformation (FIT) programme across both retail and "
                "institutional payment layers simultaneously."
            ),
            "strategic": "The UAE payment ecosystem is maturing on multiple fronts simultaneously: domestic card localisation, BNPL-to-payment-platform regulatory evolution, CBDC cross-border infrastructure, and stablecoin volume growth — all in a single quarter.",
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
            "▶  Domestic instant rails are going cross-border — and the clock is now Q1 2027.",
            "FedNow and RTP both have live cross-border rules with January 2027 effective dates. "
            "Combined with Bank of America's direct RTP corridor build, Jisr's expansion, and "
            "Project Nexus approaching live implementation, the transition from domestic-only instant "
            "rails to cross-border capable infrastructure is happening in a compressed 90-day window. "
            "USD corridor strategy decisions made now will shape competitive positioning through the "
            "decade. This is not a prediction — it is a live deployment timeline."
        ),
        (
            "▶  Stablecoin payment utility is crossing the line from narrative to regulated reality.",
            "The convergence of the US GENIUS Act (effective January 2027), UK stablecoin instruments "
            "(December 2026), MAS PS Act consultation outcome (pending), and UAE corridor volume growth "
            "(400% YoY) defines a 6-month window in which stablecoins move from speculative asset to "
            "regulated payment instrument across the world's most significant payment jurisdictions. "
            "Payments product leaders who have waited for regulatory clarity now have it — the question "
            "is whether integration roadmaps are ready."
        ),
        (
            "▶  Payment infrastructure governance is centralising — and reshaping the competitive map.",
            "SPaN in Singapore, the PSR-FCA consolidation in the UK, and Jisr's expansion as a "
            "CBUAE-governed CBDC platform all reflect a deliberate move to centralise national and "
            "regional payment infrastructure under cleaner governance structures. This is positive "
            "for scheme predictability and interoperability but introduces concentration risk — and "
            "means that scheme rule changes, pricing, and access decisions now flow through fewer "
            "decision-making bodies with expanded mandates."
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
            "1.  Treat Q1 2027 as a live cross-border RTP horizon, not a future planning date.",
            "FedNow cross-border is effective January 4, 2027. RTP first transactions expected Q1 2027. "
            "If your product or infrastructure depends on USD cross-border flows — whether as an "
            "originator, intermediary, or platform — you need to know now which intermediaries are "
            "designated under the FedNow rule, whether your clearing and settlement architecture can "
            "receive RTP-originated international funds, and what your FX processing model looks like "
            "for these flows. The window for getting ahead of this is weeks, not months."
        ),
        (
            "2.  Map your stablecoin payment strategy against the January 2027 US and UK regulatory dates.",
            "GENIUS Act takes effect January 18, 2027. The UK's FCA stablecoin regime follows in October "
            "2027. MAS PS Act amendments are pending. For payments product leaders, the question is no "
            "longer 'if' but 'which corridors, which instruments, and which partners.' If your platform "
            "handles cross-border flows in US-connected, UK-connected, or Singapore-connected corridors, "
            "begin scoping now: stablecoin on-ramp/off-ramp capability, reserve transparency requirements "
            "for client-facing products, and competitive positioning against stablecoin-native fintechs."
        ),
        (
            "3.  Continue ISO 20022 structured address migration regardless of SWIFT's deadline deferral.",
            "SWIFT's December 2026 announcement on the new structured address deadline is expected imminently. "
            "Whether the new date is 2027 or 2028, the 61% unstructured address rate across the SWIFT network "
            "represents a live AML/sanctions screening risk and an STP drag. Institutions that pause "
            "migration programs in response to deferrals are accumulating technical debt and regulatory "
            "exposure. Frame the migration as a data quality investment with direct fraud and sanctions "
            "screening ROI — not just a compliance deadline exercise."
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
            "●  SWIFT December 2026 announcement on new ISO 20022 structured address deadline.",
            "SWIFT committed to announcing the new payments standards deadline by end-December 2026. "
            "This announcement will reset the compliance timeline for every bank and corporate treasury "
            "with a live ISO 20022 migration program. Expect the new date to carry a harder enforcement "
            "commitment — SWIFT's credibility now depends on not deferring again. Watch swift.com and "
            "SWIFT's Standards Release pages for the official notice."
        ),
        (
            "●  MAS PS Act stablecoin amendment outcome — Q1 2027.",
            "The MAS consultation on amending the Payment Services Act to add 'Stablecoin Issuance "
            "Service' as a regulated activity closed October 16, 2026. The outcome will define "
            "Singapore's licensing requirements for stablecoin issuers — a decision with direct "
            "implications for every DPT licensee holding, issuing, or intermediating SGD or G10-"
            "pegged stablecoins. Given the GENIUS Act and UK stablecoin instrument both moving in "
            "Q4 2026/Q1 2027, MAS's response will shape Singapore's competitive positioning as a "
            "stablecoin payment hub."
        ),
        (
            "●  UK Financial Services and Markets Bill [HL] — PSR abolition legislative progress.",
            "The bill to fold the PSR into the FCA is in Parliament but its passage timeline is "
            "unclear. Watch for Second Reading and Committee Stage dates — both will reveal the "
            "government's pace and any amendments from the PSR's existing designations (Visa, "
            "Mastercard, Faster Payments, CHAPS). Any bill committee testimony on interchange "
            "regulation and VRP commercial frameworks will be signal-rich for the UK payments market."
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
        "regulatory releases, and reputable financial media. Sources consulted: Federal Reserve "
        "(federalreserve.gov), CBUAE (centralbank.ae), MAS (mas.gov.sg), SWIFT (swift.com), "
        "ABA Banking Journal, Digital Transactions, Payments Dive, PYMNTS, Finadium, The Paypers, "
        "Zawya, GCC Business News, FF News, Trade Treasury Payments, The Industry Spread, "
        "The Payments Association, Cyclops.io, Eversheds Sutherland Global Payment Matters (Oct 2026), "
        "FXC Intelligence, fintech.global, Gulf News, Arabian Business, BankingJournal.aba.com, "
        "Business Upturn, Finexus. This briefing is for informational purposes only and does not "
        "constitute investment, legal, or regulatory advice.",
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
