#!/usr/bin/env python3
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor, white, black
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, HRFlowable

DATE = "December 21, 2026"
OUT = "/home/user/Arshadjiwani13/Daily_Payments_Fintech_Brief_2026-12-21.pdf"
NAVY = HexColor("#0F3782"); GREY = HexColor("#6E6E6E")
S = lambda n, **k: ParagraphStyle(n, fontName=k.pop("f", "Helvetica"), **k)
st = {
 "title": S("t", fontSize=22, textColor=white, f="Helvetica-Bold", leading=28, alignment=1),
 "sub": S("s", fontSize=12, textColor=HexColor("#B4D2FF"), leading=16, alignment=1),
 "sec": S("sec", fontSize=12.5, textColor=NAVY, f="Helvetica-Bold", leading=16, spaceBefore=12, spaceAfter=3),
 "h": S("h", fontSize=10.5, textColor=NAVY, f="Helvetica-Bold", leading=14, spaceBefore=9),
 "meta": S("m", fontSize=8.5, textColor=GREY, f="Helvetica-Oblique", leading=11),
 "b": S("b", fontSize=9.3, leading=12.6, spaceBefore=2),
 "bl": S("bl", fontSize=9.3, leading=12.6, leftIndent=12, bulletIndent=2, spaceBefore=1),
 "note": S("n", fontSize=7.8, textColor=GREY, f="Helvetica-Oblique", leading=10.5, spaceBefore=8),
}
P = lambda t, k="b": Paragraph(t, st[k])

payments = [
 dict(h="EU Parliament adopts PSD3 and the Payment Services Regulation (PSR)",
  what="Parliament approved both texts on 15 Dec, following the Council's October position; Official Journal publication follows signature. PSR (directly applicable) replaces PSD2 conduct rules and applies 21 months after entry into force; PSD3 licensing rules have the same transposition window. Likely application: late 2028 / early 2029.",
  why=["IBAN/payee verification becomes mandatory for all credit transfers (27 months after entry into force) &ndash; extends the Verification-of-Payee model beyond instant payments.",
       "Impersonation-fraud refund right (15 business days, provider bears burden of proof) plus liability for providers that fail to monitor; mandatory fraud-data sharing between PSPs. Investment/romance scams excluded.",
       "Open banking: dashboard for permissions and no obstruction of TPPs; e-money institutions fold into the payment institution regime; de-risking limited to four grounds with 4 months' notice.",
       "Fines of at least 10% of turnover for key breaches &ndash; fraud controls and A2A UX become board-level cost items."],
  region="EU", players="European Parliament, Council, banks, PSPs/EMIs, TPPs", tag="Regulation / Fraud-Risk / Open Finance", nov="New today (adoption vote 15 Dec)"),
 dict(h="CBUAE signs Montran to build UAE's next-generation RTGS",
  what="On 17 Dec the Central Bank of the UAE signed an agreement with Montran to implement a next-generation RTGS, described as part of its infrastructure digital transformation programme. The release stresses faster real-time settlement, better liquidity management and a scalable base for future payment innovation. No go-live date or ISO 20022 / CBDC scope was disclosed.",
  why=["Completes the stack story: Aani (instant retail, 12.5M+ registered users as of April) and Jaywan sit on retail; the high-value core is now being replaced.",
       "Vendor selection signals a modern, API/ISO 20022-native core &ndash; relevant for banks planning liquidity, intraday and treasury product roadmaps in the UAE.",
       "Expect downstream impact on cross-border/GCC linkage design (e.g. Buna) and 24/7 settlement discussions, though nothing is committed yet."],
  region="UAE / GCC", players="CBUAE, Montran, UAE banks", tag="Infrastructure / Market Structure", nov="New today (17 Dec)"),
 dict(h="MAS and ABS publish PayNow Gen 2 implementation roadmap (2027-2028)",
  what="Published 18 Nov (law-firm commentary circulated 17 Dec): SGQR+ interoperable QR (limited 2027, wider 2028, more regional QR links), deep-linking standard and central facility by end-2027, higher-value PayNow for one government agency in late 2027, richer structured data fields from end-2027, and SPaN-set dispute/refund/scam rules for person-to-merchant in 2028. A Future Payment Rails Blueprint is due 2027.",
  why=["PayNow moves from P2P convenience to a merchant and B2G rail with rules for disputes and refunds &ndash; effectively a request-to-pay / pull-style competitor to cards for e-commerce.",
       "Structured data fields and programmable payments target B2B reconciliation; MAS also flags AI-agent payments, micropayments and tokenised credentials for testing.",
       "Multi-rail blueprint (cost, speed to market, resilience) hints at a rethink of the underlying FAST/PayNow architecture."],
  region="Singapore", players="MAS, ABS, SPaN, BCS, banks", tag="RTP / Infrastructure", nov="Follow-up with material update (roadmap detail; not new in last 24h)"),
 dict(h="Thunes to acquire Januar: MiCA licence plus direct SEPA access",
  what="Announced in early December (3-8 Dec per press); subject to regulatory approval, terms undisclosed. Januar brings a MiCA authorisation, Danish payment institution licence with EEA passporting, direct SEPA participation, and custody/conversion for stablecoins; it serves 150+ institutional clients. Thunes will fold it into a network covering 140+ countries.",
  why=["A cross-border network buys regulated euro and stablecoin rails rather than partnering &ndash; stablecoins treated as a funding/payout leg, not a product.",
       "Licensed on/off-ramps plus SEPA access shortens corridor build time and reduces correspondent dependence in Europe.",
       "Pressures bank-led cross-border propositions to match 24/7 funding and settlement options."],
  region="Singapore / Denmark / EU", players="Thunes, Januar, Circle (existing partner)", tag="M&amp;A / Stablecoins / Cross-Border", nov="Escalation / broader impact (older than 24h)"),
 dict(h="FSB G20 progress report: cross-border payments got slower and remittance costs still 5.7%",
  what="FSB's consolidated report (16 Nov) found retail cross-border payments slowed over the past year, with a USD 200 remittance still averaging 5.7% cost, well short of the 2027 G20 targets. Swift's 11 Dec commentary argues Europe's domestic standards success must now extend to cross-border flows.",
  why=["With 2027 targets approaching, expect regulator pressure on pricing transparency, access to payment systems for non-banks, and ISO 20022 data quality.",
       "Strengthens the case for scheme/rail interlinking (Nexus-style, QR linkages, instant-to-instant corridors) over incremental correspondent improvements.",
       "Useful baseline when positioning cross-border products on speed and cost."],
  region="Global", players="FSB, G20, Swift, CPMI", tag="Regulation / Cross-Border", nov="Follow-up with material update (report 16 Nov; context only)"),
]

themes = [
 ("Regulation is pulling fraud economics onto the payment provider.", "PSD3/PSR refund and monitoring liability, plus PayNow's 2028 scam/dispute rules, shift cost from consumers to PSPs and banks."),
 ("Core infrastructure is being rebuilt behind the visible instant rails.", "UAE's RTGS replacement and Singapore's multi-rail blueprint show central banks modernising the settlement and architecture layers, not only front-end schemes."),
 ("Stablecoins are being absorbed as licensed settlement plumbing.", "Thunes-Januar buys licences and SEPA access; the narrative is shifting from token hype to regulated funding and payout legs."),
]
impl = [
 "<b>Monitor:</b> PSD3/PSR Official Journal date (starts the 21/27-month clocks) and EBA technical standards. Begin gap analysis for payee verification, fraud-data sharing and refund operations now.",
 "<b>Strategic bet strengthening:</b> A2A / request-to-pay with rich structured data and dispute rules. PayNow Gen 2 and PSR open banking changes both make pay-by-bank credible for e-commerce; design for refunds, disputes and reconciliation, not just initiation.",
 "<b>Platform direction:</b> Build multi-rail orchestration (instant, cards, stablecoin legs) with a regulated-licence strategy &ndash; buy/partner decisions are now about licences and scheme access as much as technology. Track UAE RTGS scope for intraday liquidity and 24/7 product opportunities.",
]
watch = [
 "Montran / CBUAE RTGS go-live timeline, ISO 20022 and 24/7 scope (not disclosed).",
 "PSD3/PSR publication in the Official Journal and how the digital euro file interacts with it (final status not confirmed).",
 "Singapore Future Payment Rails Blueprint (2027) and MAS work on AI-agent payments.",
]

def build():
    doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm, topMargin=15*mm, bottomMargin=15*mm,
                            title="Daily Payments & Fintech Intelligence Brief - " + DATE)
    el = []
    cov = Table([[P("Daily Payments &amp; Fintech Intelligence Brief", "title")], [P(DATE, "sub")]], colWidths=[170*mm])
    cov.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), NAVY), ("TOPPADDING", (0,0), (-1,-1), 8), ("BOTTOMPADDING", (0,0), (-1,-1), 8)]))
    el += [cov, P("Coverage note: search surfaced few items from the last 24 hours (quiet pre-holiday period). Items are dated explicitly; older items are included only where they carry strategic weight.", "note")]
    el.append(P("1. Top Payments Headlines", "sec"))
    for i, it in enumerate(payments, 1):
        blk = [P(f"{i}. {it['h']}", "h"),
               P(f"Region: {it['region']} | Key players: {it['players']} | Tag: {it['tag']} | Novelty: {it['nov']}", "meta"),
               P("<b>What happened:</b> " + it["what"])]
        blk.append(P("<b>Why it matters:</b>"))
        blk += [Paragraph(w, st["bl"], bulletText="\u2022") for w in it["why"]]
        el.append(KeepTogether(blk))
    el.append(P("2. Major Fintech Headlines", "sec"))
    el.append(P("No major non-payments fintech development worth including today. (Late-November reports of a ~$6bn Bill acquisition by TPG and Corpay were seen only as a headline and not verified; not included.)"))
    el.append(P("3. What Matters Most", "sec"))
    for a, b in themes:
        el.append(P(f"<b>{a}</b> {b}"))
    el.append(P("4. Implications for a Payments Product Leader", "sec"))
    for t in impl:
        el.append(Paragraph(t, st["bl"], bulletText="\u2022"))
    el.append(P("5. Watch Next", "sec"))
    for t in watch:
        el.append(Paragraph(t, st["bl"], bulletText="\u2022"))
    el.append(HRFlowable(width="100%", color=GREY, spaceBefore=8))
    el.append(P("Sources: Central Bank of the UAE release (17 Dec 2026); MAS/ABS PayNow Gen 2 roadmap (mas.gov.sg, 18 Nov 2026); Stibbe analysis of PSD3/PSR adoption; FSB G20 report and Swift insights (Nov-Dec 2026); FinTech Futures, DealStreetAsia, Fintech Times on Thunes-Januar. PSD3/PSR dates rely on law-firm commentary rather than the Official Journal.", "note"))
    doc.build(el)
build()
