#!/usr/bin/env python3
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.colors import HexColor, white
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, KeepTogether, Table, TableStyle

OUT = "/home/user/Arshadjiwani13/Daily_Payments_Fintech_Brief_2026-12-22.pdf"
NAVY = HexColor("#0F3782"); GRAY = HexColor("#6E6E6E")
S = lambda n, **k: ParagraphStyle(n, fontName=k.pop("f", "Helvetica"), fontSize=k.pop("s", 9.5), leading=k.pop("l", 13), **k)
H1 = S("h1", f="Helvetica-Bold", s=11, l=15, textColor=white)
SEC = S("sec", f="Helvetica-Bold", s=12, l=16, textColor=NAVY, spaceBefore=10, spaceAfter=2)
HL = S("hl", f="Helvetica-Bold", s=10.5, l=14, textColor=NAVY, spaceBefore=8)
B = S("b", spaceBefore=2)
BL = S("bl", leftIndent=12, bulletIndent=2, spaceBefore=1)
META = S("meta", s=8.5, l=12, textColor=GRAY, spaceBefore=2)
NOTE = S("n", f="Helvetica-Oblique", s=8, l=11, textColor=GRAY, spaceBefore=6)

def bl(items): return [Paragraph(i, BL, bulletText="•") for i in items]
def item(head, what, why, region, players, tag, nov):
    return KeepTogether([Paragraph(head, HL), Paragraph("<b>What happened:</b> " + what, B),
        Paragraph("<b>Why it matters:</b>", B), *bl(why),
        Paragraph(f"<b>Region:</b> {region} &nbsp;|&nbsp; <b>Key players:</b> {players}<br/><b>Tag:</b> {tag} &nbsp;|&nbsp; <b>Novelty:</b> {nov}", META)])

st = []
t = Table([[Paragraph("Daily Payments &amp; Fintech Intelligence Brief – December 22, 2026", H1)]], colWidths=[174*mm])
t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),NAVY),("TOPPADDING",(0,0),(-1,-1),9),("BOTTOMPADDING",(0,0),(-1,-1),9),("LEFTPADDING",(0,0),(-1,-1),10)]))
st += [t, Paragraph("Coverage note: web search surfaced no verifiable items dated 20–22 Dec. This brief therefore draws on the most recent verified developments (roughly 15–17 Dec, plus earlier items whose analysis is new). Dates are stated per item; several rest on law-firm and trade-press summaries rather than primary texts, flagged where relevant.", NOTE)]

st.append(Paragraph("1. Top Payments Headlines", SEC))
st.append(item("EU Parliament adopts PSD3 and the Payment Services Regulation (15 Dec)",
 "Parliament approved PSD3 and the PSR, replacing PSD2 and bringing e-money and payment services under one regime. Victims of bank-impersonation scams get a full refund from their PSP, with recourse against platforms that ignored notified fraudulent content. The IBAN/name check now mandatory for euro instant transfers extends to all EU credit transfers. Council formal adoption and Official Journal publication are still pending.",
 ["Fraud liability moves decisively to PSPs and, conditionally, to platforms: fraud analytics, confirmation-of-payee and platform data-sharing become product requirements, not options.",
  "Phase-in reported as ~21 months for most provisions and ~27 months for the wider name check and related refund duty (sources differ; verify against the final text).",
  "Sets the global benchmark against which UK PSR reimbursement, Singapore's Shared Responsibility Framework and GCC regulators will be compared."],
 "EU", "European Parliament, Council, EU PSPs and banks, large online platforms", "Regulation / Fraud-Risk", "New today (legislative milestone; follow-up to the Oct 28 Council position)"))
st.append(item("CBUAE signs Montran for a next-generation RTGS (17 Dec)",
 "The Central Bank of the UAE signed an agreement with Montran to implement a new real-time gross settlement system, positioned as part of its financial market infrastructure strategy. Scope and go-live dates could not be confirmed from the readable source text.",
 ["Completes the sovereign stack picture: Aani (retail instant, 12.5m users as of April 2026), Jaywan (domestic card scheme) and now a modernised high-value core.",
  "A new RTGS typically anchors ISO 20022-native messaging, extended operating hours and cleaner links to instant and cross-border schemes (incl. mBridge participation) — relevant for UAE transaction banking roadmaps.",
  "Watch for the timeline and any participant-onboarding obligations; these will drive bank-side change programmes."],
 "UAE / GCC", "CBUAE, Montran, UAE banks, Al Etihad Payments", "Infrastructure / Market Structure", "New today"))
st.append(item("MAS/ABS PayNow Gen 2 Phase 2 roadmap: commentary now landing (release dated 18 Nov)",
 "The roadmap sets SGQR+ QR interoperability (limited rollout 2027, more regional networks 2028), deep-linking, higher PayNow limits with one government agency in late 2027, richer data fields by end-2027, and staged P2M dispute/refund/scam safeguards in 2028 under SPaN. MAS will also publish a 2027 Future Payment Rails Blueprint (multi-rail architecture) and prepare for AI-agent payments and tokenised credentials for recurring/contactless use.",
 ["P2M protections plus enhanced data fields move PayNow from P2P convenience toward a commerce and request-to-pay-adjacent rail, which is directly relevant to A2A merchant propositions.",
  "The Blueprint signals a deliberate shift to multi-rail resilience — an architecture and vendor-strategy signal for Singapore banks and PSPs.",
  "Law-firm analyses published ~17 Dec are the new element; the primary release is not new."],
 "Singapore", "MAS, ABS, SPaN, BCS, banks", "RTP / Infrastructure", "Follow-up with material update (analysis; underlying release older)"))
st.append(item("Canada's Real-Time Rail goes live; EU–Canada pledge to link instant systems",
 "Payments Canada now describes the Real-Time Rail as live after years of delay. Separately, the EU and Canada committed to support linking RTR with the Eurosystem's TIPS; this is a commitment, not a built connection. The exact go-live date could not be confirmed.",
 ["Another G7 market adopts ISO 20022-native 24/7 instant settlement; incumbent ACH/Interac-style flows face pressure.",
  "TIPS-to-RTR linkage is a template for bilateral instant-system interlinking, comparable to Nexus and Asian QR/FAST links."],
 "Canada / EU", "Payments Canada, Bank of Canada, ECB/Eurosystem (TIPS)", "RTP / Cross-Border", "Follow-up with material update"))
st.append(item("US RTP: ecosystem broadens while scam-reimbursement gap persists",
 "Unit (8 Dec) now exposes RTP through the same API as ACH, wires and checks. Meanwhile, neither the RTP operating rules effective 1 Nov 2026 nor Regulation J obliges a receiving bank to return funds sent by a scam victim.",
 ["Embedded-finance distribution is putting instant push payments in front of more end users, while liability rules lag.",
  "Contrast with the EU PSR is stark; expect US pressure on fraud-risk controls to come via scheme rules and state law rather than federal mandate."],
 "US", "The Clearing House, Unit, Fed (Reg J)", "RTP / Fraud-Risk", "New today (low-to-moderate weight)"))

st += [Paragraph("2. Major Fintech Headlines", SEC),
 Paragraph("No major non-payments fintech development worth including today. (Stablecoin consolidation — e.g., Mastercard/BVNK, Circle/Tazapay, Fiserv/StoneCastle — surfaced in search but the dates could not be verified as current, so it is excluded to respect the non-repetition rule.)", B)]

st.append(Paragraph("3. What matters most", SEC))
st += bl(["<b>Regulation is moving fraud liability onto PSPs.</b> The EU PSR, Singapore's P2M safeguards and the US gap show instant rails being re-priced for risk.",
 "<b>Sovereign infrastructure is being rebuilt end-to-end.</b> UAE (Aani, Jaywan, new RTGS), Singapore (PayNow Gen 2, multi-rail Blueprint) and Canada (RTR) all pair retail instant rails with core modernisation.",
 "<b>Interlinking over isolation.</b> TIPS–RTR, SGQR+ regional QR links and mBridge point to interoperability as the next competitive layer."])
st.append(Paragraph("4. Implications for a payments product leader", SEC))
st += bl(["<b>Monitor:</b> final PSR/PSD3 text and timelines, CBUAE RTGS onboarding requirements, and the MAS Future Payment Rails Blueprint (2027).",
 "<b>Strengthening bets:</b> name-check/confirmation-of-payee, real-time fraud scoring and consent/dispute tooling; A2A with rich data fields and deep-linking for merchant checkout.",
 "<b>Customer/platform shifts:</b> refund expectations on instant payments will rise globally; design reimbursement, evidence and platform-data-sharing workflows now rather than as compliance retrofits."])
st.append(Paragraph("5. Watch next", SEC))
st += bl(["Council formal adoption and Official Journal publication of PSD3/PSR.",
 "CBUAE RTGS go-live timeline and ISO 20022 alignment details.",
 "Concrete EU–Canada TIPS/RTR linkage plan and any SGQR+ regional partner announcements."])
st.append(Paragraph("Sources: European Parliament / Stibbe / The Paypers / Open Banking Expo (PSD3-PSR); MAS media release 18 Nov 2026, Allen &amp; Gledhill, Rajah &amp; Tann (PayNow Gen 2); CBUAE and WAM (RTGS); FinTech Futures, Payments Canada, Crowdfund Insider (RTR/EU); Unit via MENAFN, finantrix (US RTP). Secondary summaries were used where primary texts were unreadable.", NOTE))

SimpleDocTemplate(OUT, pagesize=A4, leftMargin=18*mm, rightMargin=18*mm, topMargin=15*mm, bottomMargin=15*mm,
  title="Daily Payments & Fintech Intelligence Brief – 2026-12-22").build(st)
