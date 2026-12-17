#!/usr/bin/env python3
"""Generate Daily Payments & Fintech Intelligence Brief – December 17, 2026."""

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

DATE   = "December 17, 2026"
OUTPUT = "/home/user/Arshadjiwani13/Daily_Payments_Fintech_Brief_2026-12-17.pdf"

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
            "headline": "Federal Reserve Finalizes FedNow Cross-Border Rule — International Leg Now Unlocked",
            "what": (
                "The Federal Reserve published its final amendment to Regulation J Subpart C, allowing "
                "U.S. banks and credit unions to route FedNow instant payments through designated "
                "correspondent-bank intermediaries to handle the international leg of cross-border "
                "transfers. The rule enters effect 30 days after Federal Register publication, with "
                "the operational date expected in early January 2027. The move follows the April 2026 "
                "proposal and 35 public comments, most of which were broadly supportive."
            ),
            "why": [
                "FedNow transitions from a domestic-only instant rail to a USD settlement backbone for cross-border corridors — a structural shift that redefines competitive positioning against SWIFT, card rails, and specialist cross-border fintechs.",
                "Correspondent banks and specialist PSPs can now become designated intermediaries, creating a new competitive layer for USD-leg cross-border flows well before any CBDC alternative matures.",
                "Adoption among smaller U.S. institutions remains limited; the cross-border rule adds strategic logic for mid-tier banks to accelerate FedNow participation ahead of the 2027 operational window.",
                "FedNow active senders grew 85% year-on-year (per Federal Reserve Financial Services), pointing to a rapidly widening participant base that will make cross-border capability increasingly relevant.",
            ],
            "region": "United States / Global",
            "players": "Federal Reserve, U.S. banks, credit unions, correspondent banks, cross-border PSPs",
            "tag": "RTP / Cross-Border / Infrastructure",
            "novelty": "New today",
        },
        {
            "num": "2.",
            "headline": "FedNow Mandates ScamClassifier, Adds Net Send Limits — Risk Controls Tightened",
            "what": (
                "In a concurrent operational update, Federal Reserve Financial Services announced that "
                "all FedNow participants are now required to use the ScamClassifier model in addition "
                "to the existing FraudClassifier when reporting suspected fraud or scam payments. A "
                "new Net Send Limit feature, allowing institutions to cap total outbound payment "
                "exposure within a rolling window, has been opened to all participants. These controls "
                "follow growing regulatory and industry pressure to address authorized push payment "
                "(APP) fraud on instant rail networks."
            ),
            "why": [
                "Mandatory classifier use across all participants is a significant step toward a consistent APP fraud taxonomy on FedNow — directly relevant to future liability frameworks and interoperability with international APP fraud regimes (e.g., UK PSR mandatory reimbursement).",
                "Net Send Limits reflect demand from smaller FIs for configurable risk controls, lowering a key barrier to adoption by community banks and credit unions.",
                "Combined with the cross-border rule, these enhancements increase FedNow's credibility as a mature payment infrastructure rather than an early-stage experiment.",
                "PSPs and payment platform providers building on FedNow must integrate both classifiers into fraud reporting flows — operational readiness is now a compliance requirement.",
            ],
            "region": "United States",
            "players": "Federal Reserve Financial Services, FedNow participants, fraud analytics providers",
            "tag": "RTP / Fraud-Risk",
            "novelty": "New today",
        },
        {
            "num": "3.",
            "headline": "Singapore SPaN Goes Live — MAS Consolidates National Payment Scheme Governance",
            "what": (
                "The Singapore Payments Network (SPaN), a new central governance entity jointly "
                "established by MAS and the Association of Banks in Singapore, is in the process of "
                "completing its December 2026 scheme-governance handover. SPaN will assume oversight "
                "of PayNow, Interbank GIRO, FAST, and related national payment schemes previously "
                "managed by ABS and other industry bodies. MAS has also unveiled a 'Know Your Agent' "
                "(KYA) protocol to identity-verify AI agents operating in treasury and payments "
                "workflows, with a sandbox project planned for early 2027."
            ),
            "why": [
                "Centralizing national payment scheme governance under SPaN is a structural shift — it brings Singapore in line with how the UK (PSR/Pay.UK), Australia (NPP), and India (NPCI) govern their domestic payment infrastructure.",
                "PSPs and banks operating in Singapore must prepare for SPaN as their primary scheme-rule counterpart, anticipating potential rulebook updates, participant obligations, and dispute resolution changes.",
                "The KYA protocol signals MAS moving proactively to bring AI-driven treasury and payment automation into a regulated identity framework — a first-mover regulatory position globally.",
                "Taken together, SPaN and KYA represent MAS executing a dual-track modernization: infrastructure governance consolidation and AI-era payment risk management.",
            ],
            "region": "Singapore",
            "players": "MAS, Association of Banks in Singapore, PayNow, SPaN, AI treasury vendors",
            "tag": "Infrastructure / Regulation / Market Structure",
            "novelty": "Escalation / broader impact today",
        },
        {
            "num": "4.",
            "headline": "CBUAE Integrates Government Digital Systems with ADPF; Post-Quantum Cryptography Readiness Launched",
            "what": (
                "The Central Bank of the UAE published two significant updates in the past week. On "
                "December 15, it announced integration of government digital financial systems with "
                "the Al Etihad Payments Framework (ADPF), strengthening the backbone for UAE instant "
                "payments including the Aani platform (12.5 million registered users as of April 2026). "
                "On December 11, the CBUAE and the UAE Cyber Security Council jointly issued guidance "
                "on post-quantum cryptography (PQC) readiness for financial sector infrastructure. "
                "Separately, the Central Bank of Azerbaijan confirmed accession to the Jisr cross-border "
                "payment platform on November 30."
            ),
            "why": [
                "ADPF-government integration expands the addressable base and use cases for Aani — positioning UAE instant payments for G2B, G2P, and cross-agency payment flows in addition to retail and P2P.",
                "PQC readiness guidance is rare at a central bank level globally — the CBUAE is building long-horizon cryptographic resilience into payment infrastructure, relevant for key exchange protocols underpinning real-time and digital-asset payment systems.",
                "Jisr's addition of Azerbaijan expands the GCC cross-border corridor network, adding a new corridor that connects Gulf economies with the South Caucasus and onward to Central Asia.",
                "Combined, these moves show CBUAE operating simultaneously at the infrastructure, security, and international integration layers — a coherent modernization program, not point interventions.",
            ],
            "region": "UAE / GCC",
            "players": "CBUAE, Al Etihad Payments, Aani, UAE Cyber Security Council, Central Bank of Azerbaijan, Jisr",
            "tag": "Infrastructure / Cross-Border / Fraud-Risk",
            "novelty": "New today",
        },
        {
            "num": "5.",
            "headline": "SWIFT ISO 20022: Community Secures Structured Address Delay to November 2027",
            "what": (
                "SWIFT confirmed it has accepted a community request to extend the migration deadline "
                "for structured postal address fields in ISO 20022 cross-border payment messages from "
                "November 2026 to at least November 2027, with a confirmed new timetable to be "
                "published by SWIFT before year-end. The EPC simultaneously delayed the equivalent "
                "structured-address deadline across all five SEPA scheme rulebooks. The Federal Reserve "
                "has also deferred its Fedwire structured-address requirement to November 2027. "
                "This follows the November 2025 end of the MT/MX coexistence period."
            ),
            "why": [
                "The delay is a pragmatic community-driven response to widespread data-quality gaps — but it does not change the ultimate destination: fully structured ISO 20022 address data is mandatory.",
                "Institutions that use this window to invest in data enrichment pipelines, client outreach, and address standardization will be better positioned for November 2027 and for downstream benefits in AML screening and STP quality.",
                "The synchronized delay across SWIFT, SEPA, and Fedwire is significant: it acknowledges that the global payments community was not ready, and reduces the risk of fragmented compliance deadlines across corridors.",
                "Payment product and operations leaders should treat this as a gift of time — not an indefinite reprieve. The compliance cost of missing the revised deadline will be significantly higher than acting now.",
            ],
            "region": "Global / Europe / United States",
            "players": "SWIFT, EPC, Federal Reserve, global correspondent banks, corporate treasuries",
            "tag": "Infrastructure / Regulation",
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
            "headline": "Rain Acquires Dipocket: Stablecoin Firm Buys Cross-Border Payment Tech (Dec 16)",
            "what": (
                "Rain, a stablecoin infrastructure company, acquired Dipocket, a European payment "
                "technology firm, to deepen its embedded cross-border payment capabilities for merchants "
                "and businesses. The deal — announced December 16 — allows Rain to combine stablecoin "
                "settlement rails with Dipocket's multi-currency accounts, card issuance, and local "
                "payment method connectivity across European markets. Financial terms were not disclosed."
            ),
            "why": (
                "This is a signal-rich acquisition: a stablecoin firm is not just issuing tokens but "
                "acquiring the regulated payment-tech stack needed to make stablecoins useful at the "
                "merchant and enterprise layer. It reflects a broader pattern of stablecoin players "
                "buying or building licensed infrastructure to close the last-mile payment gap. For "
                "incumbents, it shows that well-funded stablecoin firms are now competing for the "
                "embedded cross-border B2B payments space — not just retail remittances."
            ),
            "strategic": "Stablecoin infrastructure firms are acquiring regulated payment-tech companies to close the gap from settlement rail to merchant-facing product — a competitive threat to PSPs and acquirers in cross-border B2B corridors.",
        },
        {
            "num": "2.",
            "headline": "ClearBank Acquires U.S. Payments Subsidiary for 48 Money Transmitter Licenses",
            "what": (
                "UK clearing bank ClearBank agreed to acquire a U.S. payments subsidiary in a deal "
                "that grants it 48 state money transmitter licenses — the fastest available route to "
                "pan-U.S. payment services without the multi-year state-by-state licensing process. "
                "The acquisition accelerates ClearBank's U.S. market entry as it builds out its "
                "global embedded banking and clearing proposition. This follows the PYMNTS report "
                "that U.S. MTL portfolios have become premium acquisition targets for international "
                "payments firms seeking rapid U.S. market access."
            ),
            "why": (
                "The strategic logic is clear: U.S. MTL portfolios have become a licensing shortcut "
                "worth significant acquisition premium, as state-by-state licensing takes 12–24 months "
                "and costs millions in legal and compliance overhead. ClearBank's move is part of a "
                "broader pattern of non-U.S. payment infrastructure players buying their way into the "
                "world's largest payments market. For U.S.-based PSPs, the competitive bar rises as "
                "well-capitalized foreign infrastructure players arrive with regulated market access "
                "and established technology stacks."
            ),
            "strategic": "U.S. MTL portfolios are becoming strategic acquisition targets for international PSPs; this compresses timelines for foreign market entry and intensifies competition in U.S. embedded payments and cross-border corridors.",
        },
        {
            "num": "3.",
            "headline": "Valley National Bank Acquires Bluevine (~$340M) — Bank-Fintech Consolidation Deepens",
            "what": (
                "Valley National Bancorp agreed to acquire Bluevine, a small-business digital banking "
                "fintech, for approximately $340 million (75% cash, 25% stock), with close expected "
                "in early Q1 2027. Bluevine brings approximately 175,000 active SMB customers, $2.1B "
                "in low-cost deposits, and an integrated digital banking, payments, and lending "
                "platform. The deal continues a 2026 trend of regional banks acquiring profitable, "
                "operationally mature fintechs to accelerate SMB digital capability."
            ),
            "why": (
                "This acquisition represents the maturation arc of fintech: Bluevine is not being "
                "acquired at peak hype but as a profitable, operationally established platform with "
                "proven SMB traction. For payment product leaders, it signals that SMB payment "
                "infrastructure — business accounts, card programs, bill pay, ACH — is now a bankable "
                "asset that regional banks are willing to pay material premiums for. The deal also "
                "provides Valley National with a ready-made digital-first SMB deposit franchise."
            ),
            "strategic": "Regional bank M&A of proven SMB fintechs is accelerating; payment capabilities embedded in digital banking platforms are increasingly valued as core banking assets, not standalone technology bets.",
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
            "▶  Domestic instant rails are completing their cross-border transformation.",
            "FedNow's finalized cross-border rule and Singapore's SPaN governance launch are not "
            "isolated events — they are part of the same global arc: domestic real-time payment "
            "infrastructure maturing into internationally-capable rails. Combined with Project Nexus "
            "in live-implementation phase, the competitive architecture for retail and commercial "
            "cross-border payments is being irreversibly restructured away from correspondent-only models."
        ),
        (
            "▶  Stablecoin firms are buying licensed payment infrastructure — not just issuing tokens.",
            "Rain's acquisition of Dipocket is a sharp signal that the stablecoin sector is pivoting "
            "from pure-play issuance to full-stack payment capability. The strategy of acquiring "
            "regulated payment-tech firms to access merchant, B2B, and cross-border channels suggests "
            "stablecoins are transitioning from a speculative asset narrative to a payment utility "
            "narrative — with real competitive implications for PSPs in cross-border B2B corridors."
        ),
        (
            "▶  Infrastructure governance and advanced risk readiness are the new regulatory frontier.",
            "Singapore's SPaN consolidation, CBUAE's post-quantum cryptography guidance, and FedNow's "
            "mandatory fraud classifier requirements all point in the same direction: payment "
            "infrastructure operators are being held to increasingly sophisticated governance, security, "
            "and risk management standards. The era of 'launch fast and regularize later' for payment "
            "infrastructure is closing."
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
            "1.  Build your FedNow cross-border strategy now — the January 2027 effective date is weeks away.",
            "The final Reg J rule means FedNow cross-border capability is real and imminent, not "
            "theoretical. If your firm handles U.S. dollar cross-border payments, you need an active "
            "decision on two questions: will you become a designated intermediary, and how will you "
            "position your FedNow USD settlement capability against competitors? The institutions that "
            "establish correspondent arrangements in Q1 2027 will capture first-mover share in a new "
            "structural layer of U.S. cross-border payments."
        ),
        (
            "2.  Treat the ISO 20022 structured address delay as 12 months to invest, not to defer.",
            "SWIFT's acceptance of the community delay request to November 2027 extends the runway — "
            "but the direction is unchanged. Leaders who use this period to build real data-enrichment "
            "pipelines, client remediation programs, and downstream screening improvements will "
            "outperform those who rediscover the problem in Q3 2027. The synchronized delay across "
            "SWIFT, SEPA, and Fedwire also creates a rare window for industry-wide coordinated action "
            "on address data quality — worth raising in your scheme and industry engagement."
        ),
        (
            "3.  Monitor SPaN and 'Know Your Agent' in Singapore for scheme-rule and AI-governance precedents.",
            "SPaN's scheme-governance consolidation in Singapore will produce updated rulebooks, "
            "participant requirements, and potentially revised dispute resolution frameworks for "
            "PayNow and FAST. If you operate or plan to operate in Singapore, establish a direct "
            "engagement with SPaN's governance process early. The KYA protocol for AI agents in "
            "treasury and payments is worth tracking as a potential global regulatory template — "
            "MAS has a consistent history of its frameworks becoming regional or global reference points."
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
            "●  SWIFT new structured address timetable — expected before December 31, 2026.",
            "SWIFT committed to publishing a confirmed new ISO 20022 structured address migration "
            "timetable before year-end. Watch for the official announcement from swift.com, as it "
            "will reset compliance programs across all major correspondent banking corridors and "
            "trigger a new round of client and vendor remediation planning."
        ),
        (
            "●  Nexus Global Payments first live corridor — mid-2027 target.",
            "With the BIS concluding its project phase and handing governance to Nexus Global Payments, "
            "watch for the first confirmed live corridor announcement. Indonesia, Malaysia, the "
            "Philippines, Singapore, and Thailand are the five participant markets. The first live "
            "corridor launch will trigger competitive responses across remittance corridors and "
            "regional cross-border payment players operating in ASEAN."
        ),
        (
            "●  CBUAE Aani B2B expansion and open finance licensing deadline — Q1 2027.",
            "Following the ADPF-government system integration, watch for CBUAE to push Aani into "
            "B2B and government payment use cases in early 2027. Also watch the broader open finance "
            "licensing landscape in the UAE — the September 2026 deadline for newly in-scope entities "
            "has passed, and enforcement actions or licensing grants for open finance providers in "
            "the first post-deadline cycle will signal CBUAE's regulatory tone for 2027."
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
        "Federal Reserve (federalreserve.gov), MAS (mas.gov.sg), SWIFT (swift.com), CBUAE (centralbank.ae), "
        "BIS (bis.org), Americas Credit Unions, PYMNTS, American Banker, PayTribune, Fintech.Garden, "
        "White &amp; Case M&amp;A Sector Trends December 2026, Crypto Briefing, CoinGeek.",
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
