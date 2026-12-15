#!/usr/bin/env python3
"""Generate Daily Payments & Fintech Intelligence Brief PDF — December 15, 2026."""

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

DATE   = "December 15, 2026"
OUTPUT = "/home/user/Arshadjiwani13/Daily_Payments_Fintech_Brief_2026-12-15.pdf"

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
            "headline": "Federal Reserve Finalizes FedNow Cross-Border Rule — Effective January 4, 2027",
            "what": (
                "The Federal Reserve Board finalized its amendment to Regulation J Subpart C, effective "
                "January 4, 2027, permitting FedNow participants to use intermediaries other than Federal "
                "Reserve Banks. This enables FedNow to settle the U.S. domestic leg of international "
                "payment transactions in real time, integrating with correspondent banks for the offshore "
                "leg. The change follows the April 2026 proposal and public comment period. FedNow "
                "participation in cross-border flows remains optional for institutions until at least 2028."
            ),
            "why": [
                "FedNow transitions from a domestic-only rail to a cross-border-capable settlement "
                "infrastructure for the first time — a structural milestone with long-horizon competitive implications.",
                "Correspondent banks, specialist PSPs, and emerging stablecoin-linked payment firms can now "
                "position themselves as FedNow intermediaries for international flows — reshaping USD corridor architecture.",
                "The rule does not make international payments end-to-end instant; the offshore leg still "
                "runs through traditional correspondent networks, limiting near-term disruption to incumbents.",
                "With only ~2,000 (25%) of U.S. financial institutions currently on FedNow, broad adoption "
                "of cross-border capability will take years — but the structural foundation is now set.",
            ],
            "region": "United States / Global",
            "players": "Federal Reserve, U.S. banks, correspondent banks, PSPs, stablecoin payment firms",
            "tag": "RTP / Cross-Border / Infrastructure",
            "novelty": "Follow-up: material rule finalization",
        },
        {
            "num": "2.",
            "headline": "EU Parliament Votes on PSD3/PSR; Digital Euro Political Agreement Reached",
            "what": (
                "The European Parliament's plenary session was scheduled to vote on PSD3 and the Payment "
                "Services Regulation (PSR) on December 14, 2026, following the economic affairs committee's "
                "endorsement. If adopted, most rules apply approximately 21 months after entry into force, "
                "meaning from late 2028 at the earliest. Separately, on December 10, EU lawmakers reached a "
                "political agreement on the digital euro framework, including a €3,000 account cap per "
                "individual, mandatory acceptance obligations for merchants, and cost caps on merchant fees. "
                "ECB retains the final decision on issuance."
            ),
            "why": [
                "PSD3/PSR codifies open banking obligations, strengthens SCA, extends access rights to "
                "PSPs, and introduces new fraud liability rules — reshaping bank-PSP operating dynamics across Europe.",
                "The digital euro political agreement is a landmark regulatory milestone: mandatory "
                "acceptance without additional fees creates a de facto new payment instrument obligation on merchants.",
                "The €3,000 cap is designed to limit disintermediation of bank deposits — but signals "
                "that the EU is prioritizing retail payments access over wholesale transformation.",
                "Payment product leaders in Europe need to begin PSD3/PSR readiness assessments now for "
                "a 2028 implementation horizon — SCA changes, open banking API obligations, and "
                "liability rule shifts require long lead times.",
            ],
            "region": "Europe / EU",
            "players": "European Parliament, ECB, EPC, EU banks, PSPs, merchants",
            "tag": "Regulation / Open Finance / Infrastructure",
            "novelty": "Escalation: legislative milestone",
        },
        {
            "num": "3.",
            "headline": "GTCR Nears Definitive Agreement for $50 Billion Take-Private of Global Payments",
            "what": (
                "GTCR, the largest shareholder in Global Payments (GPN) with a 16.35% stake, is "
                "reportedly nearing a definitive agreement for a ~$50 billion take-private of the payments "
                "processor, with Blackstone, Warburg Pincus, and Apollo in talks to co-finance the deal. "
                "GPN shares surged over 10% on renewed buyout reports following the collapse of an earlier "
                "attempt in November after CD&amp;R withdrew from the consortium. No final agreement has "
                "been confirmed as of December 15, 2026."
            ),
            "why": [
                "At ~$50 billion including debt, this would rank among the largest PE take-privates in "
                "history — a signal of continued private capital appetite for scaled payments infrastructure "
                "despite high-rate environments.",
                "Global Payments operates Worldpay, Heartland Payment Systems, and merchant acquiring "
                "infrastructure across 170+ countries; a PE-led restructuring would likely accelerate "
                "portfolio rationalization and cloud-native platform consolidation.",
                "The take-private would remove a major public market benchmark for the merchant acquiring "
                "segment, reducing transparency on segment economics and competitive benchmarks.",
                "Competitive implications for Fiserv, FIS, Adyen, and Stripe: a PE-owned GPN may "
                "pursue aggressive price repositioning or asset disposals to accelerate value creation.",
            ],
            "region": "United States / Global",
            "players": "Global Payments (GPN), GTCR, Blackstone, Warburg Pincus, Apollo",
            "tag": "M&amp;A / Market Structure",
            "novelty": "Escalation: definitive agreement reportedly near",
        },
        {
            "num": "4.",
            "headline": "SEPA Instant Payments Deadline Imminent for Non-Euro EU States — Jan 9, 2027",
            "what": (
                "Non-euro EU member states including Denmark and Sweden must begin receiving SEPA Instant "
                "Payments from January 9, 2027, with sending obligations following by July 9, 2027. The "
                "mandatory Verification of Payee (VoP) name-to-IBAN check also becomes binding for these "
                "markets by July 9, 2027. The obligations are mandated under the EU Instant Payments "
                "Regulation (IPR) adopted in 2024. PSPs in affected markets must comply regardless of "
                "whether they are in the eurozone."
            ),
            "why": [
                "This extends the SEPA Instant Payments perimeter to non-euro EU banks for the first time, "
                "significantly widening the addressable instant payment network across the EU single market.",
                "Verification of Payee becoming mandatory reduces APP fraud exposure and shifts liability "
                "implications for PSPs — a direct compliance cost and operational readiness challenge.",
                "Banks in Denmark, Sweden, and other non-euro EU states that have not built SEPA Instant "
                "Payments capability face a hard regulatory deadline with less than four weeks to January 9.",
                "The expanded VoP obligation will accelerate adoption of name-matching infrastructure "
                "vendors and create new STP dependencies in payment processing pipelines.",
            ],
            "region": "Europe — Non-Euro EU States",
            "players": "EPC, ECB, national central banks, PSPs in Denmark, Sweden and other non-euro EU states",
            "tag": "RTP / Regulation / Fraud-Risk",
            "novelty": "Escalation: regulatory deadline approaching",
        },
        {
            "num": "5.",
            "headline": "MAS Issues S$100M Tokenized Bills in Wholesale CBDC; Launches 'Know Your Agent' AI Framework",
            "what": (
                "The Monetary Authority of Singapore issued S$100 million of four-week bills settled in "
                "wholesale CBDC under its SG Digital Ledger (formerly Singapore Dollar Test Network), with "
                "applications reportedly more than twice the issue size. Separately, MAS announced a "
                "'Know Your Agent' (KYA) identity and accountability framework for AI agents operating "
                "in financial services, covering AI agents conducting payments, treasury management, and "
                "corporate banking flows. A sandbox with the Future of Finance Institute is planned."
            ),
            "why": [
                "The tokenized bill issuance marks the first operational use of Singapore's wholesale CBDC "
                "settlement for a government securities instrument — a proof point that institutional "
                "tokenized money has moved from pilot to live market activity.",
                "Oversubscription signals strong institutional appetite for tokenized sovereign instruments "
                "as a form of high-quality liquid collateral and settlement asset.",
                "The KYA framework is globally significant: as AI agents increasingly execute financial "
                "transactions autonomously, regulators must define accountability, auditability, and "
                "identity requirements — MAS is establishing the first formal template.",
                "Combined with BLOOM (cross-border digital money initiative) and Project Nexus, MAS "
                "is building a coherent multi-layer digital payments and digital money infrastructure "
                "that positions Singapore as the reference architecture for Asia-Pacific payments modernization.",
            ],
            "region": "Singapore / Asia-Pacific",
            "players": "MAS, Singapore government, institutional investors, AI agent developers, Future of Finance Institute",
            "tag": "Infrastructure / Stablecoins / Product Launch",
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
            "headline": "ClearBank Acquires Inmar Services for US Entry — 48 Money Transmitter Licenses",
            "what": (
                "UK-based clearing bank ClearBank has agreed to acquire Inmar Services LLC, a U.S. "
                "subsidiary of Inmar Inc., gaining 48 state money transmitter licenses and embedded "
                "compliance expertise. The deal — financial terms undisclosed — is pending regulatory "
                "approval from individual state regulators. CEO Mark Fairless described the acquisition "
                "as the 'natural next step' toward becoming a global payments and embedded banking provider."
            ),
            "why_fintech": (
                "ClearBank has built a profitable embedded banking franchise in the UK (serving "
                "neobanks, PSPs, and fintechs via its clearing infrastructure) and is replicating "
                "that model in the US by acquiring a licensing footprint rather than building from "
                "scratch. This is a significant infrastructure M&amp;A move: 48 MTLs represent years "
                "of regulatory work that would otherwise take 3-5 years to replicate organically. "
                "If the deal closes, it creates a new embedded banking competitor in the US for "
                "Bancorp, Sutton Bank, and similar BaaS infrastructure providers."
            ),
            "strategic": "Acquiring a licensed US platform is becoming the fastest route to market for UK embedded banking infrastructure players targeting the US.",
        },
        {
            "num": "2.",
            "headline": "21-Bank USD Stablecoin Consortium Commits to H1 2027 Market Launch",
            "what": (
                "Twenty-one financial institutions, including major U.S. banks and global institutions, "
                "have publicly committed to form a company to issue a USD stablecoin targeting a market "
                "launch in the first half of 2027. The announcement follows the FDIC's approval of its "
                "GENIUS Act final rule (effective January 18, 2027), which establishes the federal "
                "licensing regime for stablecoin issuers. This is distinct from individual bank "
                "stablecoin programs and represents a collective industry response to the emerging "
                "regulatory framework."
            ),
            "why_fintech": (
                "A bank-consortium USD stablecoin targeting 2027 has material implications for payments: "
                "it would represent the first wholesale, bank-grade USD stablecoin with federated "
                "governance, potentially offering a credible alternative to Circle's USDC and "
                "Tether's USDT for institutional settlement. Combined with the GENIUS Act framework "
                "and FedNow's cross-border capability, the US is building the rails for a "
                "bank-native digital dollar ecosystem in 2027."
            ),
            "strategic": "A bank-consortium stablecoin launched under a federal licensing framework could structurally shift institutional digital payment flows away from non-bank stablecoin issuers.",
        },
        {
            "num": "3.",
            "headline": "World Bank Explores Regulated Stablecoin Payments with Citi and Circle",
            "what": (
                "The World Bank Group announced an agreement to explore regulated stablecoin payment "
                "infrastructure with Citi and Circle. Circle will provide USDC minting and settlement "
                "infrastructure; Citi will contribute connections to established banking rails. The "
                "initiative focuses on sovereign and multilateral payment flows, potentially covering "
                "development finance disbursements and cross-border aid payments."
            ),
            "why_fintech": (
                "Multilateral development banks adopting stablecoin payment infrastructure is a "
                "significant signal: it moves stablecoin use cases beyond speculative and retail "
                "contexts into sovereign and institutional development finance. If the World Bank "
                "adopts USDC rails for disbursements, it could accelerate stablecoin adoption "
                "in emerging market corridors where the World Bank has established correspondent "
                "relationships and local distribution networks."
            ),
            "strategic": "World Bank adoption of stablecoin infrastructure validates regulated stablecoins as credible tools for large-value institutional cross-border payments.",
        },
    ]

    for h in fintech:
        block = []
        block.append(Paragraph(f"{h['num']}  {h['headline']}", s["headline"]))
        block.append(Paragraph("What happened:", s["sub_lbl"]))
        block.append(Paragraph(h["what"], s["body"]))
        block.append(Paragraph("Why it matters to fintech / payments:", s["sub_lbl"]))
        block.append(Paragraph(h["why_fintech"], s["body"]))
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
            "▶  Domestic instant rails are becoming cross-border infrastructure — 2027 is the structural inflection year.",
            "The FedNow cross-border rule finalization and the SEPA Instant Payments perimeter expansion to "
            "non-euro EU states signal a coordinated global shift: RTP networks built for domestic "
            "settlement are being extended into international payment corridors. Combined with Project "
            "Nexus in Asia-Pacific and ECB-UPI pilots planned for 2027, the architecture for real-time "
            "cross-border payment at the infrastructure level is being established simultaneously across "
            "the three major currency blocs. This is not incremental — it structurally compresses the "
            "correspondent banking value proposition for certain corridors."
        ),
        (
            "▶  Digital money is moving from experiment to institutional instrument.",
            "MAS's wholesale CBDC-settled tokenized bills and the 21-bank USD stablecoin consortium "
            "announcement together signal that tokenized and digital money is graduating from sandbox to "
            "live institutional use. The oversubscription of MAS's tokenized bill issuance shows genuine "
            "institutional demand. 2027 will see multiple live digital money instruments compete for "
            "institutional settlement and collateral roles — CBDC-settled, bank-consortium stablecoin, "
            "and regulated private stablecoin models will all be active simultaneously."
        ),
        (
            "▶  Europe's regulatory pipeline is at a critical execution point — PSD3, digital euro, and SEPA Instant all converging.",
            "December 2026 marks one of the most consequential months in European payments regulation in "
            "a decade: the probable PSD3/PSR plenary adoption, the digital euro political agreement, and "
            "the January SEPA Instant Payments non-euro deadline are all arriving within weeks of each "
            "other. For PSPs and banks operating across Europe, this is not a future planning horizon — "
            "it is an active compliance and product strategy reality requiring immediate resourcing decisions."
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
            "1.  Assess your firm's readiness for FedNow as a cross-border USD settlement leg.",
            "With the rule effective January 4, 2027, the window for enrolling in FedNow cross-border "
            "capability is now open. If your firm handles USD international payments — remittances, "
            "treasury, B2B cross-border — evaluate whether becoming a FedNow intermediary, or routing "
            "through one, creates a cost or speed advantage on the domestic leg. First-mover "
            "intermediary positioning may shape corridor pricing power for years."
        ),
        (
            "2.  Begin PSD3/PSR and digital euro impact assessment now — 2028 will arrive faster than expected.",
            "With a likely PSD3/PSR adoption in December 2026 and an approximately 21-month application "
            "timeline, the effective date is late 2028. That appears distant but requires immediate "
            "investment in SCA architecture, open banking API obligation assessment, fraud liability "
            "clause analysis, and digital euro merchant acceptance planning. Product teams that treat "
            "this as a 2027 problem will be caught underprepared."
        ),
        (
            "3.  Monitor the GPN take-private closely — a PE-owned merchant acquirer reshapes the competitive landscape.",
            "If GTCR closes the Global Payments deal, expect a PE-driven rationalization of GPN's "
            "portfolio (Worldpay, Heartland, etc.) over 3-5 years. This creates both risk — GPN may "
            "become more aggressively priced as a competitor — and opportunity, as portfolio divestiture "
            "creates potential M&amp;A targets in merchant acquiring, ISV, and gateway segments. "
            "Payment strategy leaders should monitor GPN deal progress and model competitive scenarios "
            "under PE ownership."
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
            "●  G20 Cross-Border Payments Roadmap — Miami Summit Outcomes (Dec 14–15).",
            "G20 leaders met in Miami on December 14-15, with cross-border payment targets a standing "
            "agenda item. Watch for updated FSB G20 roadmap commitments on cost, speed, transparency, "
            "and access — particularly any new commitments from the US given FedNow's new cross-border "
            "capability — and whether the digital dollar / stablecoin narrative features in the communique."
        ),
        (
            "●  GENIUS Act Final Rule Implementation — FDIC effective January 18, 2027.",
            "The FDIC's GENIUS Act stablecoin final rule takes effect January 18, 2027, establishing "
            "the federal licensing regime for stablecoin issuers. Watch for the first license applications "
            "from the 21-bank consortium and from existing stablecoin issuers, and for Federal Reserve "
            "Board guidance on bank-issued stablecoin oversight. The first weeks post-effective-date will "
            "reveal how aggressively the framework is applied."
        ),
        (
            "●  Azerbaijan joins UAE's Jisr cross-border CBDC platform — GCC corridor expansion.",
            "Azerbaijan's central bank is set to join Jisr, the UAE's cross-border wholesale CBDC "
            "payment platform, as a lead participant. Watch for additional central bank onboarding "
            "announcements and for Jisr to publish its first transaction volumes. If the GCC corridor "
            "CBDC platform gains critical mass, it creates a template for emerging market cross-border "
            "settlement that bypasses traditional correspondent banking infrastructure."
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
        "regulatory releases, and reputable financial media as of December 15, 2026. It is intended for "
        "informational purposes only and does not constitute investment, legal, or regulatory advice. "
        "Key sources consulted: Federal Reserve (federalreserve.gov), European Parliament, ECB, MAS "
        "(mas.gov.sg), CBUAE (centralbank.ae), SWIFT, EPC, PYMNTS, Finextra, The Paypers, Payments Dive, "
        "Bloomberg, Reuters, Sidley Austin, Gr4vy, Behind Fintech, FinTech Global, FF News.",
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
