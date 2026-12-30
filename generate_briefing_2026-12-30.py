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

DATE = "December 30, 2026"
OUTPUT = "/home/user/Arshadjiwani13/Daily_Payments_Fintech_Brief_2026-12-30.pdf"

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
    story=[cover_block(s), Spacer(1,4*mm)]
    story.append(Paragraph("<b>Coverage note:</b> Searches surfaced no payments items dated 29-30 Dec 2026 (holiday lull). Items below are the most decision-relevant recent developments; each carries its real date and is marked <i>Recent</i>, not <i>New today</i>. Figures flagged 'unconfirmed' rest on a single or secondary source.", s["italic"]))
    story.append(Spacer(1,4*mm))
    story.append(section_header("1.","TOP PAYMENTS HEADLINES",s)); story.append(Spacer(1,3*mm))
    H=[
     ("1.  MAS and ABS publish PayNow Gen 2 Phase 2 roadmap (18 Nov 2026)",
      "MAS and ABS set the Phase 2 implementation path for PayNow Gen 2: SGQR+ interoperability (limited rollout 2027, wider 2028), deep-linking standards and central facility by end-2027, higher-value PayNow for one government agency in late 2027 (others from 2028), staged P2M dispute/refund/scam rules through 2028, and richer structured data fields from end-2027. SPaN governs the schemes; MAS will publish a Future Payment Rails Blueprint in 2027.",
      ["Moves PayNow from P2P rail toward P2M and B2G, with scheme-level dispute rules: the missing piece for A2A/R2P merchant propositions.","Enhanced data fields are an ISO 20022-style enrichment play: reconciliation and straight-through processing gains for corporates.","The 2027 Blueprint signals a multi-rail architecture; a cue for banks to design for rail-agnostic orchestration.","Micropayment validation testing is in scope but undated."],
      "Singapore","MAS, ABS, SPaN, BCS, banks, PSPs","RTP / Regulation / Infrastructure","Recent - not last 24h"),
     ("2.  BLOOM widens: Bank Negara Malaysia and Bank of Thailand join (23 Oct 2026)",
      "MAS announced the two central banks joined BLOOM as policymaker members; Ripple, Visa, Mastercard and the World Bank Group are reported to have joined (secondary source). Maybank is testing tokenised bank liabilities and regulated stablecoins as an alternative to correspondent banking.",
      ["Positions MAS-led tokenised-money settlement as a regional layer alongside Project Nexus.","Open question is prudential classification of tokenised deposits and stablecoins in Malaysia and Thailand.","Bank-led (deposit-token) designs favour incumbents over issuer-led stablecoins."],
      "Singapore / ASEAN","MAS, BNM, BoT, Maybank, Ripple, Visa, Mastercard","Cross-Border / Stablecoins","Recent - follow-up"),
     ("3.  Card networks operationalise stablecoins: Mastercard Global Money Platform and Visa Direct prefunding (Oct 2026)",
      "Mastercard launched Global Money Platform, the first product from its $1.8bn BVNK acquisition (closed Aug): one API for fiat and stablecoin accounts, stablecoin-linked cards and payouts via Mastercard Move; broader currency coverage expected 2027. Visa moved Visa Direct stablecoin prefunding from pilot to production, with Inyo Global the first enabler, limited to eligible clients.",
      ["Schemes are absorbing stablecoin plumbing rather than being disintermediated; treasury/prefunding is the entry point.","Named early Mastercard integrators (Nuvei, Marqeta etc.) may still be pre-production; pricing undisclosed.","Pressure on correspondent-bank prefunding models and on PSP FX/payout pricing."],
      "Global","Mastercard, BVNK, Visa, Inyo Global","Cards / Stablecoins / M&A","Recent - follow-up"),
     ("4.  EU payee verification: scope extension pending (status unconfirmed)",
      "EPC's Verification of Payee scheme has been live since Oct 2025 under the Instant Payments Regulation; euro-area PSPs were due from 9 Oct 2025, non-euro EU PSPs by 9 Jul 2027. One source reports the Council position (late Oct) would extend payee checks to all credit transfers, with a Parliament vote scheduled mid-December; I could not confirm the vote occurred.",
      ["Extending VoP beyond instant transfers would hit batch/corporate flows, forcing API-based checks into payment factories.","Non-euro EU banks (e.g. Poland, Sweden, Czechia) face a fixed 2027 build window.","Fraud-liability and verification-as-a-service become product opportunities."],
      "EU","EPC, EU Council, European Parliament, PSPs","Regulation / Fraud-Risk / RTP","Recent - unconfirmed"),
    ]
    for t,w,why,reg,pl,tag,nov in H:
        b=[Paragraph(t,s["headline"]),Paragraph("What happened:",s["sub_lbl"]),Paragraph(w,s["body"]),Paragraph("Why it matters:",s["sub_lbl"])]
        b+=bullets(why,s); b+=[Spacer(1,2*mm),tag_row(tag,nov,reg,pl,s),Spacer(1,3*mm),HRFlowable(width="100%",thickness=0.5,color=SILVER),Spacer(1,3*mm)]
        story.append(KeepTogether(b))
    story.append(Paragraph("Only four items met the inclusion bar; a fifth was not added to avoid padding. UAE check: Aani reported 12.5m users (CBUAE, Apr 2026); no confirmed public Digital Dirham launch found; no new December CBUAE development located.",s["italic"]))
    story.append(Spacer(1,4*mm))
    story.append(section_header("2.","MAJOR FINTECH HEADLINES",s)); story.append(Spacer(1,3*mm))
    F=[("Corpay takes $1.1bn minority stake in BILL (reported early Dec 2026)",
        "Per a Crowdfund Insider roundup, Corpay invested $1.1bn in BILL as part of a path toward taking BILL private (single secondary source; confirm terms).",
        "Cross-border B2B payments, AP automation and spend management continue to converge; AP networks are strategic assets for payments incumbents.",
        "B2B AP/AR is where A2A and virtual-card economics are being contested."),
       ("Thunes to acquire Januar (announced Dec 2026, unconfirmed)",
        "Cross-border network Thunes reportedly plans to acquire Danish payments firm Januar; only a Wikipedia entry surfaced, so treat as a lead.",
        "Would extend a Global South wallet/bank payout network into European account infrastructure.",
        "Watch for corridor-network consolidation around licensed EU presence.")]
    for t,w,y,r in F:
        story.append(KeepTogether([Paragraph(t,s["headline"]),Paragraph("What happened:",s["sub_lbl"]),Paragraph(w,s["body"]),Paragraph("Why it matters:",s["sub_lbl"]),Paragraph(y,s["body"]),Paragraph("Strategic relevance:",s["sub_lbl"]),Paragraph(r,s["italic"]),Spacer(1,3*mm),HRFlowable(width="100%",thickness=0.5,color=SILVER)]))
    story.append(section_header("3.","WHAT MATTERS MOST",s)); story.append(Spacer(1,3*mm))
    for t,b in [("Domestic rails are being rebuilt for commerce, not just transfers.","PayNow Gen 2 (QR interop, deep-links, dispute rules, richer data) and EU VoP show regulators layering trust and merchant functionality onto instant rails."),
                ("Tokenised money is being absorbed into existing hierarchies.","BLOOM favours central-bank-anchored tokenised deposits; Visa and Mastercard are bundling stablecoin plumbing into scheme products."),
                ("Verification and data quality are the new competitive layer.","Payee checks and structured data fields convert fraud and reconciliation from cost centres into product features.")]:
        story+=[Paragraph("▶  "+t,s["theme_title"]),Paragraph(b,s["body"]),Spacer(1,2*mm)]
    story.append(section_header("4.","IMPLICATIONS FOR A PAYMENTS PRODUCT LEADER",s)); story.append(Spacer(1,3*mm))
    for t,b in [("1.  Plan to the Singapore 2027-28 calendar.","Late-2027 data fields, deep-link facility and government high-value pilot are the first testable moments; scope P2M and R2P roadmaps against SPaN dispute rules now."),
                ("2.  Build rail-agnostic orchestration with a stablecoin/deposit-token option.","Scheme-bundled stablecoin products and BLOOM pilots both point to multi-rail settlement choice at the treasury layer."),
                ("3.  Productise payee verification and enriched data.","Extension of VoP to all credit transfers, if confirmed, makes API-level checks a default expectation for corporate channels.")]:
        story+=[KeepTogether([Paragraph(t,s["theme_title"]),Paragraph(b,s["body"]),Spacer(1,2*mm)])]
    story.append(section_header("5.","WATCH NEXT",s)); story.append(Spacer(1,3*mm))
    for t,b in [("●  European Parliament outcome on VoP scope extension.","Confirm whether the mid-December vote passed and the application dates."),
                ("●  MAS Future Payment Rails Blueprint (2027).","Likely to set Singapore's multi-rail direction, including tokenised settlement."),
                ("●  Digital Dirham launch timing.","Slipped from Q4 2025; any CBUAE phasing announcement would matter for GCC product planning.")]:
        story+=[Paragraph(t,s["watchlbl"]),Paragraph(b,s["body"])]
    story.append(Spacer(1,4*mm)); story.append(HRFlowable(width="100%",thickness=0.3,color=SILVER))
    story.append(Paragraph("Sources: MAS media release on PayNow Gen 2 roadmap; MAS BLOOM releases; Blockhead, Cointelegraph, The Star (BLOOM); Ledger Insights and Digital Transactions (Mastercard/BVNK, Visa Direct); banking.vision, ExFi, ClearingPost (VoP); Crowdfund Insider and FinTech Global (deals); CBUAE (Aani). Informational only; not legal or investment advice.",s["footer_note"]))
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
