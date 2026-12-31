#!/usr/bin/env python3
"""Generate Daily Payments & Fintech Intelligence Brief PDF using ReportLab."""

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

DATE = "December 31, 2026"
OUTPUT = "/home/user/Arshadjiwani13/Daily_Payments_Fintech_Brief_2026-12-31.pdf"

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


def item(s, n, h, what, why, region, players, tag, nov):
    b = [Paragraph(f"{n} {h}", s["headline"]),
         Paragraph("<b>What happened:</b> " + what, s["body"]),
         Paragraph("Why it matters", s["sub_lbl"])] + bullets(why, s)
    b += [Spacer(1, 1*mm), tag_row(tag, nov, region, players, s), Spacer(1, 2*mm)]
    return KeepTogether(b)


def build_story(s):
    st = [cover_block(s), Spacer(1, 4*mm)]
    st.append(Paragraph("Source note: search coverage this run surfaced no verifiable items dated strictly within the last 24 hours (holiday week). "
        "Items below are the most decision-relevant developments of the past ~4 weeks, each dated; none repeats the April 24 brief except where labelled as an update.", s["footer_note"]))
    st += [section_header("1.", "TOP PAYMENTS HEADLINES", s), Spacer(1, 3*mm)]
    st.append(item(s, "1.", "Update to prior story: FedNow cross-border rule finalised, live 4 January 2027",
        "The Federal Reserve Board approved final amendments to Regulation J on 1 December (Federal Register 4 December), effective 4 January 2027. FedNow can now carry the US domestic leg of cross-border payments via intermediary banks, using ISO 20022; the international leg stays on existing correspondent arrangements. Enrolment details are not yet published, and participation is voluntary.",
        ["Moves the April proposal to a dated go-live: product teams have days, not quarters, to define positioning.",
         "Intermediary-bank designation creates a role for correspondents and specialist PSPs in USD instant settlement; a direct pressure point for SWIFT gpi and card-based cross-border flows.",
         "Real test is operational: FX, sanctions screening and cut-offs across time zones, not the rail itself."],
        "United States", "Federal Reserve, FedNow participants, correspondent banks, cross-border PSPs", "Cross-Border", "Follow-up with material update"))
    st.append(item(s, "2.", "UAE–Azerbaijan: first live Digital Dirham payment over CBUAE's Jisr platform",
        "On 21 December, ADIB and Azer-Turk Bank completed the first live UAE–Azerbaijan payment using the Digital Dirham via Jisr, under CBUAE and Central Bank of Azerbaijan supervision. Azerbaijan's central bank had agreed in November to join Jisr as a lead participant.",
        ["Shows CBUAE using wholesale CBDC and a central-bank-run platform as a corridor strategy, not just a domestic retail project.",
         "Bank-to-bank, central-bank-supervised model sidesteps correspondent chains and is a template for GCC and trade-partner corridors.",
         "Public sources conflict on retail availability of the Digital Dirham; treat retail timing as unconfirmed."],
        "UAE / Azerbaijan", "CBUAE, ADIB, Azer-Turk Bank, Central Bank of Azerbaijan", "Cross-Border", "New today (relative to prior brief)"))
    st.append(item(s, "3.", "Mollie to acquire GoCardless: cards, local methods and bank payments under one roof",
        "Announced 11 December: Dutch PSP Mollie is acquiring UK bank-payments firm GoCardless, creating a provider covering cards, local payment methods and A2A/direct debit for 350,000+ businesses.",
        ["A2A and recurring bank payments are being absorbed into full-stack PSPs rather than staying standalone: relevant to open finance and variable-recurring-payment strategy.",
         "Raises the bar for acquirers and gateways: A2A is becoming a checkout default option, not an add-on.",
         "Integration of mandate and open-banking rails with card-centric platforms is the execution risk."],
        "Europe / UK", "Mollie, GoCardless", "M&A", "Escalation / broader impact today"))
    st.append(item(s, "4.", "Thunes to acquire Januar: stablecoin and fiat funding in a single settlement flow",
        "Singapore-headquartered Thunes agreed (3 December) to buy Denmark's Januar, a digital-asset and payment infrastructure provider, subject to regulatory approval. Thunes network members would be able to fund payments in stablecoins and convert between fiat and digital assets within one settlement system.",
        ["Stablecoins are being treated as a funding and liquidity layer inside cross-border networks, not a consumer-facing product.",
         "Relevant to Singapore-based hubs: pre-funding and treasury cost on emerging-market corridors is the commercial target.",
         "Regulatory approval and licensing treatment across MAS and EU regimes will define pace."],
        "Singapore / Europe", "Thunes, Januar", "Stablecoins", "Follow-up with material update"))
    st.append(item(s, "5.", "Singapore PayNow Gen 2 roadmap: QR interoperability, richer data, scam safeguards",
        "MAS and ABS published the Phase 2 roadmap (MAS release dated 18 November; law-firm coverage in mid-December). Milestones: SGQR+ switch limited rollout and enhanced PayNow data fields from 2027; higher-value government payments with one agency in late 2027; deep-linking, regional QR links and staged dispute/refund/fraud safeguards for person-to-merchant payments in 2028. MAS will also develop a Future Payment Rails Blueprint and study AI-agent payments, micropayments and tokenised credentials.",
        ["Adds structured data and consumer-protection rules to an RTP rail: a template for how ISO 20022 richness reaches the merchant edge.",
         "Person-to-merchant dispute rules are a direct product requirement for banks and PSPs offering A2A at checkout.",
         "Not new today; included because 2027 build windows are now defined. Date discrepancies between sources noted."],
        "Singapore", "MAS, ABS, Singapore banks, SPaN", "Regulation", "Follow-up with material update"))
    st.append(PageBreak())
    st += [section_header("2.", "MAJOR FINTECH HEADLINES", s), Spacer(1, 3*mm)]
    st.append(Paragraph("No major non-payments fintech development worth including today. Payments-adjacent consolidation (Mollie/GoCardless, Thunes/Januar) is covered above; "
        "a reported Nuvei–Payoneer ($2.75bn) deal appeared in one listing but could not be verified against a primary source and is excluded.", s["body"]))
    st.append(Spacer(1, 4*mm))
    st += [section_header("3.", "WHAT MATTERS MOST", s), Spacer(1, 3*mm)]
    for t, b in [
        ("Instant rails are going cross-border by design.", "FedNow's intermediary model and UAE's Jisr both extend domestic or central-bank infrastructure outward, compressing the correspondent layer."),
        ("A2A is being absorbed into full-stack PSPs.", "Mollie/GoCardless and PayNow Gen 2 deep-linking point to A2A becoming a standard checkout rail with its own dispute and data rules."),
        ("Stablecoins as plumbing, not product.", "Thunes/Januar positions stablecoins as a liquidity and funding layer inside regulated networks.")]:
        st += [Paragraph(t, s["theme_title"]), Paragraph(b, s["body"])]
    st.append(Spacer(1, 4*mm))
    st += [section_header("4.", "IMPLICATIONS FOR A PAYMENTS PRODUCT LEADER", s), Spacer(1, 3*mm)]
    for t, b in [
        ("Monitor: FedNow enrolment guidance.", "Once published, decide whether to act as originator, intermediary or beneficiary-side provider for USD corridors; ISO 20022 field mapping is the early build item."),
        ("Strategic bet strengthening: A2A with embedded protections.", "Dispute, refund and fraud safeguards for person-to-merchant A2A (MAS) and recurring bank payments (GoCardless) are becoming table stakes."),
        ("Platform shift: central-bank-run corridors.", "Jisr-type platforms and tokenised settlement may bypass bank-run correspondent flows in GCC trade corridors; assess connectivity and liquidity roles early.")]:
        st += [Paragraph(t, s["theme_title"]), Paragraph(b, s["body"])]
    st.append(Spacer(1, 4*mm))
    st += [section_header("5.", "WATCHLIST — Watch Next", s), Spacer(1, 3*mm)]
    for t, b in [
        ("GENIUS Act effective date (around mid-January 2027).", "Effective on the earlier of 18 months after enactment (18 July 2025) or 120 days after final rules; check whether Treasury/OCC rules land first."),
        ("Euro-area instant payments and digital euro legislation.", "Reports of a digital euro legal framework agreement are single-sourced; instant payment deadlines cited inconsistently (April vs July 2027). Verify against ECB/Council."),
        ("Shift4's Westpay offer (Sweden).", "Small, but the acceptance period ends February 2027; a signal of US acquirers buying European acquiring footprint.")]:
        st += [Paragraph(t, s["watchlbl"]), Paragraph(b, s["body"])]
    st.append(HRFlowable(width="100%", thickness=0.3, color=SILVER))
    st.append(Paragraph("Compiled from public sources: Federal Reserve, MAS, WAM/CBUAE, Allen &amp; Gledhill, Khaleej Times, Dealroom, PYMNTS, Digital Transactions, Crypto Briefing. Several items rely on secondary reporting; verify against primary sources before acting. Informational only.", s["footer_note"]))
    return st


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
