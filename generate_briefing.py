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

DATE = "December 18, 2026"
OUTPUT = "/home/user/Arshadjiwani13/Daily_Payments_Fintech_Brief_2026-12-18.pdf"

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
    story=[cover_block(s), Spacer(1,8*mm)]
    story += [section_header("1.","TOP PAYMENTS HEADLINES",s), Spacer(1,3*mm)]
    H=[
    ("EU Parliament adopts PSD3 and the Payment Services Regulation (15 Dec)",
     "Parliament approved PSD3 and the PSR at second reading on 15 December, following the Council's October position. Signature and Official Journal publication are expected in early 2027. Sources differ on exact dates, so verify against the Parliament procedure files (2023/0209/0210(COD)).",
     ["PSR applies directly; it brings stronger PSP fraud-liability and impersonation-scam refund obligations, with platforms liable to reimburse banks in specified cases.",
      "Open banking moves into the PSR: dashboards, dedicated-interface performance and permission rules affect A2A and Request-to-Pay product design.",
      "Fraud-refund provisions apply roughly 21 months after entry into force (about late 2028), so the build window is real but not long."],
     "EU","European Parliament, Council, EU banks, PSPs, online platforms","Regulation / Open Finance / Fraud-Risk","New today"),
    ("Political deal on the digital euro (10 Dec): fee caps, acceptance mandate",
     "Council and Parliament reached a provisional agreement on the digital euro after more than three years. Reporting cites merchant-fee caps that start from comparable-method levels and later move to cost-based caps, no fees on online micropayments up to EUR 10, and a mandate for physical-point-of-sale acceptance 18 months after introduction. Formal endorsement and an ECB issuance decision are still pending; a pilot is expected in 2027.",
     ["Cost-based fee caps and mandatory acceptance put pressure on card-scheme economics and on Wero/EPI's merchant proposition.",
      "Offline fee exemptions and a holding limit shape the bank distribution and wallet-integration role.",
      "Treat details (cap structure, transition length) as unconfirmed until the final text is published."],
     "Euro area","ECB, Council, European Parliament, banks, card schemes, EPI","Market Structure / Regulation","New today"),
    ("US: OCC opens GENIUS Act stablecoin issuer applications; FDIC finalises bank rule",
     "The OCC began accepting payment-stablecoin issuer applications and waiver requests on 14 December, and the FDIC board approved a final rule on 10 December for FDIC-supervised banks issuing through subsidiaries. The GENIUS Act and the OCC rule take effect 18 January 2027; applicants must be substantially complete by then to qualify for waivers. Issuers cannot pay yield for holding a stablecoin.",
     ["Stablecoin issuance becomes a licensed, supervised activity with a hard date, so bank and non-bank issuance strategies need decisions this quarter.",
      "No foreign regime has yet been deemed comparable, so foreign issuers cannot yet register; this matters for MAS/UAE-regulated issuers wanting US access.",
      "The yield ban preserves the bank-deposit versus stablecoin boundary."],
     "US","OCC, FDIC, NCUA, Treasury, bank and non-bank issuers","Stablecoins / Regulation","Escalation / broader impact today"),
    ("Hong Kong FPS links to UnionPay QR (live 14 Dec)",
     "HKMA and UnionPay International launched FPS x UnionPay QR payment. Hong Kong users scan UnionPay or partner-network merchant QR codes in participating bank and wallet apps and pay directly from their account in real time, in more than 40 markets and at over 100 million merchants. Nine institutions participate at launch. A daily cap of HK$10,000 is reported by SCMP but not in the HKMA release.",
     ["A central-bank-backed A2A rail now reaches a card-network acceptance footprint, which is a pull-based A2A model at the point of sale.",
      "It shows an alternative to multilateral linkage (Nexus): scheme-to-IPS interlinking, with scheme-network acceptance as the interoperability layer.",
      "Relevant to SG/GCC planners: PayNow and Aani could use similar scheme-QR linkages for outbound acceptance."],
     "Hong Kong / APAC","HKMA, UnionPay International, nine HK banks and wallets","RTP / Cross-Border","New today"),
    ("Update to prior story: MAS stablecoin framework moves to legislation; PayNow Gen 2 study",
     "MAS's September consultation on Payment Services Act amendments (stablecoin issuance licence, a designated-systemic-stablecoin power, and conditional allowance of multi-jurisdiction issuance) closed on 16 October. No final law is confirmed. Separately, MAS and ABS announced in June a study on PayNow Generation 2 enhancements. I found no new MAS announcement dated this week; this item is a status check, not breaking news.",
     ["The systemic-stablecoin designation (size and links to payment systems) builds on April's MAS call for PFMI-standard oversight.",
      "Reversal on multi-jurisdiction stablecoins is relevant to cross-border treasury use cases.",
      "Watch for a final bill or consultation response; timing not announced."],
     "Singapore","MAS, ABS, stablecoin issuers, banks","Stablecoins / RTP / Regulation","Follow-up with material update"),
    ]
    for i,(h,w,y,r,p,t,n) in enumerate(H,1):
        b=[Paragraph(f"{i}.  {h}",s["headline"]),Paragraph("What happened:",s["sub_lbl"]),Paragraph(w,s["body"]),Paragraph("Why it matters:",s["sub_lbl"])]
        b+=bullets(y,s); b+=[Spacer(1,2*mm),tag_row(t,n,r,p,s),Spacer(1,3*mm),HRFlowable(width="100%",thickness=0.5,color=SILVER),Spacer(1,3*mm)]
        story.append(KeepTogether(b))
    story += [section_header("2.","MAJOR FINTECH HEADLINES",s), Spacer(1,3*mm)]
    F=[
    ("Brex to acquire Logic to build auditable finance AI agents (8 Dec)",
     "Brex, owned by Capital One since April, is acquiring Seattle startup Logic, which builds controls for reliable AI agents (version pinning, multi-model routing, audit trail). Terms were not disclosed and no product date was given.",
     "Agentic spend and approval workflows need verifiable controls, authorisation scopes and audit trails. This is the same control layer payments risk teams will require for agent-initiated payments.",
     "Agent authorisation and audit are becoming a product requirement, not an add-on."),
    ("Pine Labs launches Staq Web3 Orchestrator and agent-permission tooling",
     "Pine Labs (India) launched an orchestration layer linking stablecoin balances to card rails (card issuing via Reap, custody, wallet, compliance) and has built Grantex, a permissioning framework giving each AI agent scoped permissions, expiry and human-authoriser records. A news roundup also describes a prepaid wallet for AI agents; I could not confirm that product independently.",
     "Combines two themes: stablecoin-funded spend on existing card networks, and delegated agent payments with limits.",
     "Orchestration is where stablecoin and agentic payments meet existing acceptance."),
    ]
    for i,(h,w,y,sr) in enumerate(F,1):
        story.append(KeepTogether([Paragraph(f"{i}.  {h}",s["headline"]),Paragraph("What happened:",s["sub_lbl"]),Paragraph(w,s["body"]),Paragraph("Why it matters to fintech / payments:",s["sub_lbl"]),Paragraph(y,s["body"]),Paragraph("Strategic relevance:",s["sub_lbl"]),Paragraph(sr,s["italic"]),Spacer(1,3*mm),HRFlowable(width="100%",thickness=0.5,color=SILVER),Spacer(1,3*mm)]))
    story += [section_header("3.","WHAT MATTERS MOST",s), Spacer(1,3*mm)]
    for t,b in [
     ("Regulation is setting the dates for stablecoins and digital money.","US GENIUS Act licensing (18 Jan 2027), the EU digital euro deal, and MAS's draft law show digital money moving from debate to licensing calendars."),
     ("Fraud liability is becoming a core product constraint.","The PSR's PSP and platform liability, plus structured controls for AI agents, push risk logic into the payment journey itself."),
     ("Interoperability is being built through scheme-to-rail links.","HKMA-UnionPay joins Nexus, Aani and AFAQ-type linkages as proof that A2A rails gain reach by plugging into existing acceptance networks.")]:
        story += [Paragraph("▶  "+t,s["theme_title"]),Paragraph(b,s["body"]),Spacer(1,3*mm)]
    story += [section_header("4.","IMPLICATIONS FOR A PAYMENTS PRODUCT LEADER",s), Spacer(1,3*mm)]
    for t,b in [
     ("1.  Reassess A2A/R2P roadmaps against the PSR and the digital euro.","Fee caps and acceptance mandates change merchant economics for any EU-facing A2A or Wero-like proposition. Map PSR open-banking and fraud-liability obligations to backlog now."),
     ("2.  Decide a stablecoin posture before 18 January 2027.","Issue, partner, or accept only. Watch Treasury comparability decisions for foreign (MAS/CBUAE) regimes, since they determine US market access."),
     ("3.  Design for agent-initiated payments: mandate, limit, expiry, audit.","Delegated-authority models from Pine Labs and Brex-Logic suggest the control primitives. Align with existing e-mandate and R2P consent flows.")]:
        story += [KeepTogether([Paragraph(t,s["theme_title"]),Paragraph(b,s["body"]),Spacer(1,2*mm)])]
    story += [section_header("5.","OPTIONAL WATCHLIST — Watch Next",s), Spacer(1,3*mm)]
    for t,b in [
     ("●  PSD3/PSR Official Journal publication (expected Q1 2027).","Starts the implementation clocks."),
     ("●  Treasury 'comparable regime' determinations under GENIUS.","Decides whether foreign issuers can register."),
     ("●  EU Instant Payments Regulation: non-euro EU deadline 9 Jan 2027.","Receiving instant euro payments; Verification of Payee follows in July 2027 (per secondary sources).")]:
        story += [KeepTogether([Paragraph(t,s["watchlbl"]),Paragraph(b,s["body"]),Spacer(1,2*mm)])]
    story += [Spacer(1,4*mm),HRFlowable(width="100%",thickness=0.3,color=SILVER),Paragraph("Sources: HKMA press release (11 Dec 2026); SCMP; European Parliament / Stibbe / The Paypers (PSD3-PSR); Payment Expert, Brussels Signal, The Paypers (digital euro); Sullivan &amp; Cromwell, FDIC (GENIUS Act); MAS media releases and law-firm notes; GeekWire (Brex-Logic); Pine Labs/The Asian Banker. Some details come from secondary reporting and are flagged in the text. No UAE/GCC item met the novelty bar today; none was found. For information only; not legal or regulatory advice.",s["footer_note"])]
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
