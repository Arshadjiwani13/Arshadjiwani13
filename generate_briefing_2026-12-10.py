#!/usr/bin/env python3
"""Generate Daily Payments & Fintech Intelligence Brief PDF — December 10, 2026."""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether, PageBreak
)
from reportlab.lib.colors import HexColor

DATE   = "December 10, 2026"
OUTPUT = "/home/user/Arshadjiwani13/Daily_Payments_Fintech_Brief_2026-12-10.pdf"

NAVY   = HexColor("#0F3782")
LBLUE  = HexColor("#4A90D9")
LGRAY  = HexColor("#F0F4FF")
MGRAY  = HexColor("#6E6E6E")
GREEN  = HexColor("#287840")
AMBER  = HexColor("#B05E00")
WHITE  = colors.white
BLACK  = colors.black
SILVER = HexColor("#DDDDDD")


def build_styles():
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
        ("BACKGROUND",    (0, 0), (-1, -1), NAVY),
        ("TOPPADDING",    (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    return tbl


def section_header(number, title, s):
    tbl = Table(
        [[Paragraph(f"{number}  {title}", s["sec_hdr"])]],
        colWidths=[170*mm]
    )
    tbl.setStyle(TableStyle([
        ("BACKGROUND",    (0, 0), (-1, -1), LGRAY),
        ("TOPPADDING",    (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING",   (0, 0), (-1, -1), 6),
    ]))
    return tbl


def tag_row(tag, novelty, region, players, s):
    novelty_color = GREEN if novelty.lower().startswith("new") else AMBER
    tag_para = Paragraph(
        f"<font color='white'><b> {tag} </b></font>",
        ParagraphStyle("tag", fontSize=8, fontName="Helvetica-Bold",
                       textColor=WHITE, backColor=NAVY, leading=11, borderPadding=3)
    )
    novelty_para = Paragraph(
        f"<font color='white'><b> {novelty} </b></font>",
        ParagraphStyle("nov", fontSize=8, fontName="Helvetica-Bold",
                       textColor=WHITE, backColor=novelty_color, leading=11, borderPadding=3)
    )
    reg_para  = Paragraph(
        f"<b>Region:</b> {region}",
        ParagraphStyle("reg", fontSize=8, fontName="Helvetica",
                       textColor=HexColor("#333333"), leading=11)
    )
    play_para = Paragraph(
        f"<b>Players:</b> {players}",
        ParagraphStyle("play", fontSize=8, fontName="Helvetica",
                       textColor=HexColor("#333333"), leading=11)
    )
    tbl = Table(
        [[tag_para, novelty_para, "", ""],
         [reg_para, "", play_para, ""]],
        colWidths=[40*mm, 50*mm, 8*mm, 72*mm]
    )
    tbl.setStyle(TableStyle([
        ("SPAN",          (2, 1), (3, 1)),
        ("SPAN",          (2, 0), (3, 0)),
        ("VALIGN",        (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING",    (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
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
            "headline": "Federal Reserve Finalizes FedNow Cross-Border Rule — Effective January 4, 2027",
            "what": (
                "On December 1, 2026, the Federal Reserve Board finalized amendments to Regulation J "
                "Subpart C, enabling FedNow participants to route the U.S. domestic leg of cross-border "
                "payments through the system. The rule, published in the Federal Register on December 4, "
                "takes effect January 4, 2027. Participation is optional. The international leg of "
                "transactions will continue to flow through existing correspondent banking arrangements. "
                "All transfers will use ISO 20022 message formats. FedNow's cross-border capability "
                "has been in proposal since April 2026; this confirms the final architecture."
            ),
            "why": [
                "FedNow transitions from a domestic-only rail to a cross-border-capable settlement "
                "system in 25 days — a structurally significant shift for USD corridor payment strategy.",
                "The optional model means early adopters (banks and PSPs that enroll) gain first-mover "
                "access; laggards risk ceding corridor business to competitors by mid-2027.",
                "Correspondent banks and specialist PSPs can position as designated intermediaries for "
                "the international leg — a new competitive layer emerging within the USD ecosystem.",
                "ISO 20022 messaging across FedNow cross-border flows raises data quality expectations "
                "for all participants, reinforcing the broader structured-data direction of travel.",
            ],
            "region": "United States / Global",
            "players": "Federal Reserve, U.S. banks, credit unions, Payall, correspondent banks, cross-border PSPs",
            "tag": "RTP / Cross-Border / Infrastructure",
            "novelty": "New today",
        },
        {
            "num": "2.",
            "headline": "KBank and Ant International Expand 24/7 Real-Time Cross-Border USD Payments via Blockchain",
            "what": (
                "Kasikornbank (KBank) and Ant International announced an expansion of their blockchain "
                "partnership for round-the-clock, near real-time U.S. dollar cross-border transfers. "
                "The arrangement uses J.P. Morgan's blockchain infrastructure to facilitate USD liquidity "
                "transfers between KBank and Ant International's treasury operations. The initiative "
                "builds on a 2024 pilot that reduced cross-border transaction processing time to "
                "approximately five minutes, and the expansion signals increased transaction volume "
                "and corridor depth."
            ),
            "why": [
                "Institutional blockchain rails are maturing beyond pilots — this is an expansion of a "
                "live production system, not a proof of concept, with named JP Morgan infrastructure underpinning it.",
                "The 24/7 settlement model directly challenges the batch-window and cut-off constraints "
                "of traditional correspondent banking for USD corridors serving Southeast Asia.",
                "Ant International's treasury model (using its own balance sheet and liquidity) differs "
                "from traditional FX correspondent flows — an emerging 'platform treasury' archetype with "
                "structural implications for bank liquidity management.",
                "Thailand-Singapore-global corridors handled through this architecture reduce friction "
                "for ASEAN exporters and businesses dependent on USD working capital.",
            ],
            "region": "Thailand / Singapore / Asia-Pacific",
            "players": "KBank, Ant International, J.P. Morgan, Southeast Asian corporates",
            "tag": "Cross-Border / Infrastructure / RTP",
            "novelty": "New today",
        },
        {
            "num": "3.",
            "headline": "SWIFT ISO 20022: December Update on Structured Address Timeline Due — Industry on Hold",
            "what": (
                "SWIFT deferred the structured address mandate for ISO 20022 payment messages that was "
                "originally scheduled for November 2026, citing community readiness concerns. SWIFT "
                "committed to publishing a revised timeline 'by December 2026 at the latest' as part "
                "of its governance cycle. As of today, over 98% of SWIFT payment instructions are "
                "already transmitted in ISO 20022 format, and Standards Release 2026 payments changes "
                "were moved to June 12, 2027. The December announcement — covering the new structured "
                "address deadline — has not yet been published."
            ),
            "why": [
                "The structured address mandate is the final major ISO 20022 quality gate: its rescheduling "
                "signals that address data remediation across the global banking community is not yet "
                "at the threshold SWIFT requires for a hard enforcement date.",
                "Until the new date is confirmed, payment operations and technology teams cannot finalize "
                "their structured data enrichment roadmaps — a live operational planning dependency.",
                "Banks that have already invested in structured address compliance are operationally "
                "ahead; the deferral effectively subsidises laggards at the expense of early movers.",
                "The December governance announcement is the most time-sensitive SWIFT infrastructure "
                "event of the month — watch swift.com and payment operations channels for publication.",
            ],
            "region": "Global",
            "players": "SWIFT, correspondent banks, payment operations teams, TMS/ERP vendors, SEB, corporates",
            "tag": "Infrastructure / Regulation",
            "novelty": "Follow-up with material update",
        },
        {
            "num": "4.",
            "headline": "MAS Places Financial Sector on Heightened Cyber Alert; Orders Nium Investigation Over Instarem Outage",
            "what": (
                "The Monetary Authority of Singapore placed Singapore's financial sector on heightened "
                "cybersecurity alert following incidents at Azalea Asset Management and UOB Kay Hian. "
                "In a parallel development, MAS directed Nium to conduct a formal investigation into a "
                "service disruption affecting its Instarem consumer remittance platform, which had "
                "extended into its fifth consecutive day as of December 7. The incidents together "
                "indicate a tightening of MAS's operational resilience enforcement stance heading "
                "into year-end."
            ),
            "why": [
                "MAS's simultaneous sector-wide alert and directed investigation signals that operational "
                "resilience is now an active supervisory priority — not just a regulatory obligation on paper.",
                "A five-day remittance platform outage directly harms migrant workers and cross-border "
                "payment users; MAS's intervention reflects growing regulatory sensitivity to consumer "
                "impact of fintech service failures.",
                "PSPs and payment platform operators in Singapore should treat this as a leading indicator "
                "of heightened MAS scrutiny — expect increased inspection frequency and operational "
                "resilience disclosure requirements in 2027.",
                "Nium's situation also highlights concentration risk in the global remittance infrastructure "
                "where a single platform services significant cross-border volumes.",
            ],
            "region": "Singapore",
            "players": "MAS, Nium, Instarem, Azalea Asset Management, UOB Kay Hian, Singapore PSPs",
            "tag": "Fraud-Risk / Regulation / Infrastructure",
            "novelty": "New today",
        },
        {
            "num": "5.",
            "headline": "MAS Stablecoin Regulatory Framework: PSA Amendment Consultation Closed, Legislation Forthcoming",
            "what": (
                "MAS closed its public consultation on amendments to the Payment Services Act 2019 "
                "on October 16, 2026 (opened September 1). The proposed amendments would embed the "
                "stablecoin regulatory framework — finalised in 2023 — into primary legislation. "
                "Key provisions include: a licensed 'MAS-regulated stablecoin' label distinct from "
                "ordinary digital payment tokens; MAS power to designate systemic stablecoins based "
                "on circulation size and systemic interconnectedness; a prohibition on interest payments "
                "by regulated issuers; mandatory stress testing and recovery/wind-down plans; and "
                "restrictions on issuers conducting other regulated activities. Final legislation "
                "is expected in Q1 2027."
            ),
            "why": [
                "Moving from supervisory guidance to primary legislation significantly hardens the "
                "stablecoin operating perimeter — enforcement powers, licensing obligations, and "
                "capital requirements become legally enforceable rather than guidance-based.",
                "The systemic stablecoin designation power gives MAS a macro-prudential lever over "
                "large-scale payment-use stablecoins — a template other regulators globally are "
                "watching closely as they design their own frameworks.",
                "The 'MAS-regulated stablecoin' label creates meaningful regulatory distinction in "
                "the market, with competitive implications for issuers seeking institutional or "
                "enterprise payment use cases.",
                "PSPs and banks building stablecoin payment overlays in Singapore must now align "
                "product and compliance architectures to the forthcoming legislative perimeter.",
            ],
            "region": "Singapore / Global",
            "players": "MAS, stablecoin issuers, digital payment token service providers, banks, PSPs",
            "tag": "Stablecoins / Regulation / Market Structure",
            "novelty": "Follow-up with material update",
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
            "headline": "ISX Financial PaidBy + Mastercard Launch Cross-Border A2A Payments Across 60+ Countries",
            "what": (
                "ISX Financial's PaidBy platform and Mastercard announced a partnership enabling "
                "account-to-account (A2A) cross-border payments for merchants across more than "
                "60 countries, with local currency settlement. The arrangement leverages Mastercard's "
                "open banking infrastructure to extend A2A reach beyond domestic open banking corridors "
                "into international merchant acceptance — a significant expansion of the A2A use case "
                "from domestic bill payment into cross-border e-commerce and B2B settlement."
            ),
            "why": (
                "Cross-border A2A at scale — with local currency settlement — directly challenges "
                "card network economics on international merchant transactions. This is not a "
                "domestic instant payment extension; it is a genuine attempt to displace card "
                "interchange on international e-commerce flows. The Mastercard involvement confirms "
                "that card networks are building cannibalisation hedges into their own portfolio "
                "rather than ceding A2A to independent fintechs."
            ),
            "strategic": "Card networks are now leading cross-border A2A — a defensive move that reshapes who controls the alternative-to-card narrative.",
        },
        {
            "num": "2.",
            "headline": "Bill Acquisition by TPG and Corpay for $6 Billion Signals B2B Payments Consolidation Continues",
            "what": (
                "TPG and Corpay agreed to acquire Bill Holdings for approximately $6 billion in "
                "November 2026. The deal combines Bill's accounts payable and receivable automation "
                "platform — serving over 460,000 small and mid-sized businesses — with Corpay's "
                "corporate payments and cross-border B2B capabilities. This represents one of the "
                "largest B2B payments M&A transactions of 2026 and continues the consolidation "
                "trend in SME-focused payment automation."
            ),
            "why": (
                "The acquisition reflects strategic logic that is now well-established in B2B "
                "payments: scale in SME payment automation drives data network effects, cross-sell "
                "opportunities in FX/treasury, and defensible recurring revenue. For banks and "
                "payment platforms competing in the SME segment, the consolidation of specialists "
                "into well-capitalised acquirers raises the competitive bar and reduces the "
                "addressable standalone partnership universe."
            ),
            "strategic": "B2B payment automation is consolidating around scale platforms; standalone AP/AR specialists face diminishing strategic independence as buyers consolidate the category.",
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
            "▶  Domestic instant rails are crossing borders — the correspondent banking model faces "
            "structural competition on multiple fronts simultaneously.",
            "FedNow's January 4 cross-border capability, KBank/Ant's live blockchain USD transfers, "
            "and Mastercard's cross-border A2A product are three distinct vectors attacking the same "
            "correspondent banking incumbent position. No single development is decisive alone, but "
            "their convergence in December 2026 marks a qualitative shift: instant, 24/7, low-cost "
            "cross-border payments are no longer theoretical — they are live product launches."
        ),
        (
            "▶  Singapore's regulatory perimeter is tightening on two dimensions at once: "
            "stablecoins and operational resilience.",
            "MAS's stablecoin PSA amendments and its simultaneous cyber-alert/Nium enforcement action "
            "reflect a regulator moving from framework design to live enforcement. The message to "
            "Singapore-based PSPs is clear: 2027 will bring greater scrutiny, higher operational "
            "resilience expectations, and legally binding stablecoin obligations. Building to MAS "
            "standards is no longer optional for firms with regional ambitions."
        ),
        (
            "▶  SWIFT's structured address deferral leaves the final ISO 20022 quality gate unscheduled — "
            "creating operational planning uncertainty for global payment operations teams.",
            "With the November 2026 mandate deferred and a December announcement still pending, "
            "payment operations and technology leaders cannot lock down their address data roadmaps. "
            "Teams should use this window to accelerate voluntary compliance — both to avoid future "
            "cost penalties and to capture the downstream benefits in sanctions screening and "
            "straight-through processing that structured address data enables."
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
            "1.  Act on FedNow cross-border strategy now — the January 4 effective date is 25 days away.",
            "If your firm is a U.S. bank or cross-border PSP, determine whether to enroll as an early "
            "FedNow cross-border participant before January 4 or wait to observe market adoption. "
            "The 'wait and see' default carries real cost: early-mover PSPs will position as preferred "
            "USD corridor partners for FedNow participants. At minimum, brief your BD and product "
            "teams on what the rule enables and which existing customer flows could migrate to it."
        ),
        (
            "2.  Treat the SWIFT December address announcement as an immediate planning trigger — "
            "not a reason to delay.",
            "When SWIFT publishes the revised structured address timeline this month, it will likely "
            "set a 2027 date. Teams should not wait for that date to restart enrichment programs. "
            "ISO 20022 address data quality is now a cross-cutting input to fraud detection, "
            "sanctions screening STP, and downstream analytics. Structuring it as an ongoing "
            "data product — not a one-time migration — delivers compounding returns regardless "
            "of the enforcement deadline."
        ),
        (
            "3.  Review operational resilience exposure if you operate in Singapore — "
            "MAS enforcement posture has shifted.",
            "The Nium/Instarem investigation and sector-wide cyber alert together signal that MAS "
            "is moving into active operational resilience enforcement. Singapore-regulated PSPs "
            "should audit their incident response frameworks, service continuity SLAs, and "
            "third-party dependency disclosures against MAS Notice 644 / Technology Risk Management "
            "guidelines. MAS has shown it will act publicly — before year-end inspections."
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
            "●  SWIFT December governance publication — new structured address deadline.",
            "SWIFT committed to publishing updated Standards Release 2026 payments changes 'by December "
            "2026.' That announcement has not yet appeared. When published, it will reset roadmap "
            "timelines for payment operations, compliance, and product teams globally. Watch swift.com "
            "and industry channels daily for the week of December 15–19."
        ),
        (
            "●  MAS Payment Services Act stablecoin amendment — final legislation expected Q1 2027.",
            "Following the closed consultation (October 16, 2026), MAS is expected to publish the "
            "final PSA amendments in early 2027. The systemic stablecoin designation power and the "
            "MAS-regulated stablecoin label are the two most consequential provisions for payment "
            "product architects. Watch the MAS legislative agenda and Parliamentary calendar for "
            "the first reading window."
        ),
        (
            "●  FedNow cross-border participant announcements — who enrolls on January 4?",
            "The optional nature of FedNow's cross-border capability means market adoption will be "
            "uneven at launch. Watch for announcements from large U.S. banks and specialist "
            "cross-border PSPs (Payall and others) about enrollment. Early participant disclosures "
            "will reveal which USD corridors — Mexico (SPEI), UK (FPS), India (UPI) — attract "
            "initial volume and which intermediary models gain traction."
        ),
    ]

    for title, body in watchlist:
        block = []
        block.append(Paragraph(title, s["watchlbl"]))
        block.append(Paragraph(body, s["body"]))
        block.append(Spacer(1, 2*mm))
        story.append(KeepTogether(block))

    # Disclaimer / footer
    story.append(Spacer(1, 4*mm))
    story.append(HRFlowable(width="100%", thickness=0.3, color=SILVER))
    story.append(Paragraph(
        "This briefing is compiled from publicly available sources including central bank publications, "
        "regulatory releases, and reputable financial and trade media. It is intended for informational "
        "purposes only and does not constitute investment, legal, or regulatory advice. "
        "Key sources for this edition: Federal Reserve (federalreserve.gov), Regulation J amendment "
        "December 2026; MAS (mas.gov.sg), PSA consultation paper P015-2026 and cybersecurity releases; "
        "SWIFT (swift.com), Standards Release 2026 governance update; Payment Expert, Fintech News "
        "Singapore, ABA Banking Journal, Business Upturn, Outbound Investment, Wise Voter, "
        "The Paypers, FF News, PYMNTS.",
        s["footer_note"]
    ))

    return story


def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MGRAY)
    canvas.drawCentredString(
        A4[0] / 2, 12*mm,
        f"Daily Payments & Fintech Intelligence Brief  |  {DATE}  |  Page {doc.page}"
    )
    canvas.setStrokeColor(SILVER)
    canvas.setLineWidth(0.3)
    canvas.line(20*mm, 15*mm, A4[0] - 20*mm, 15*mm)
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
