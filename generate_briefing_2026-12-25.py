#!/usr/bin/env python3
"""Daily Payments & Fintech Intelligence Brief - 25 Dec 2026."""
import generate_briefing as g
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether, HRFlowable
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm

g.DATE = "December 25, 2026"
OUT = "/home/user/Arshadjiwani13/Daily_Payments_Fintech_Brief_2026-12-25.pdf"

H = [
 ("1.", "Singapore: MAS/ABS publish PayNow Gen 2 implementation roadmap",
  "MAS and ABS set out the Phase 2 roadmap for PayNow Gen 2 (MAS release dated 18 Nov 2026; law-firm coverage resurfaced 17 Dec). It sequences SGQR+ QR interoperability (limited 2027, wider 2028), deep-linking standards and a central facility by end-2027, higher-value government payments (one agency, late 2027), enhanced PayNow data fields from end-2027, and staged P2M dispute/refund/fraud/scam rules in 2028. MAS will also develop a Future Payment Rails Blueprint in 2027, convene SPaN/BCS on AI-agent payments, and plan tokenised credentials for recurring/contactless payments.",
  ["Moves PayNow from P2P utility toward a P2M/B2B rail: data fields and dispute rules are what A2A and R2P propositions have lacked.",
   "Scheme-level P2M rules (SPaN oversight) will set liability and chargeback-like expectations banks and PSPs must build to by 2028.",
   "The Rails Blueprint (lower run cost, faster time-to-market, resilience) signals possible rethink of Singapore's core infrastructure architecture.",
   "Explicit AI-agent payments workstream is an early regulator-level signal."],
  "Singapore", "MAS, ABS, SPaN, BCS, Singapore banks and PSPs", "RTP / Regulation", "Follow-up (published earlier; not last 24h)"),
 ("2.", "EU reaches agreement on digital euro legal framework",
  "Per PaymentsJournal (10 Dec), EU institutions agreed the legal framework for a digital euro, still subject to Parliament and Council approval. A pilot is planned for 2027 and wide availability targeted for 2029; merchants would get a further 18 months to accept at physical POS after a successful pilot. Holding limits will be set by the ECB (Lagarde has signalled ~EUR 3,000); wallets can be funded from bank accounts and used offline, and cash acceptance remains mandatory.",
  ["Holding limit and bank-funded wallet design protect deposits but make banks the distribution layer - and a compliance and liquidity-management burden.",
   "Offline capability and mandatory acceptance create a public-option competitor to Wero, cards and A2A schemes in EU retail.",
   "2027 pilot is the window for PSPs to decide on acceptance and wallet integration readiness.",
   "Treat limits and compensation caps as the key unresolved economics."],
  "Europe", "EU Parliament/Council, ECB, euro-area banks, PSPs, EPI/Wero", "Regulation / Market Structure", "Follow-up with material update"),
 ("3.", "Thunes to acquire Januar - a licensed stablecoin/fiat bridge",
  "Singapore-based cross-border network Thunes announced (3 Dec) it will acquire Danish firm Januar, subject to regulatory approval; price undisclosed. Januar is MiCA-authorised and a payment institution with passporting across the EEA and direct SEPA access, serving 150+ institutional clients with stablecoin and fiat volumes.",
  ["A payout network buying regulated stablecoin on/off-ramp capability shows stablecoins being absorbed as a settlement and funding option, not a separate product.",
   "Direct SEPA access plus MiCA licence is the scarce asset; expect more licence-led M&A.",
   "Pressure on correspondent-banking economics in EUR corridors and on pre-funding models."],
  "Singapore / Europe", "Thunes, Januar, Danish FSA", "Stablecoins / M&A", "New in this window (3 Dec)"),
 ("4.", "Stripe launches managed stablecoin-funded card programme",
  "Stripe launched (2 Dec) a managed programme letting businesses issue branded virtual cards funded from stablecoin balances in 30+ markets. Separately, a December overview cites Allium data of USD 482bn stablecoin payment volume in the first nine months of 2026 (+45% YoY) even as total supply sits about USD 37bn below its May peak.",
  ["Card rails are the distribution channel for stablecoin balances: utility is arriving via issuing, not via new merchant acceptance.",
   "Supports a product pattern of stablecoin-funded spend on existing scheme rails - relevant for treasury and cross-border B2B wallets.",
   "Volume figure is from a secondary overview; verify before external use."],
  "Global / US", "Stripe, card schemes, issuing partners", "Stablecoins / Cards", "New in this window (2 Dec)"),
 ("5.", "Euro instant payments: deadlines, Verification of Payee and fraud pressure",
  "Coverage this month highlights the next EU Instant Payments Regulation milestone for payment and e-money institutions (one source says 9 April 2027; another cites July 2027 - dates conflict and should be confirmed against the regulation). FinTech Weekly also reports corporates opting out of Verification of Payee at scale while instant-payment fraud rises, and Wero at about 58m users (Sept 2026).",
  ["The PSP/EMI send-and-receive obligation turns instant payments into table stakes for non-bank PSPs in 2027.",
   "VoP opt-outs weaken the main fraud control; expect supervisory attention and liability shifts.",
   "Wero scale strengthens the A2A alternative to cards in e-commerce."],
  "Europe", "EU regulators, PSPs/EMIs, EPI/Wero, corporates", "RTP / Fraud-Risk", "Escalation / broader impact"),
]

F = [
 ("No major non-payments fintech development could be verified for the last 24 hours.",
  "TabaPay's reported USD 155m raise and plan to acquire Transact Bank (undated in sources) is payments-adjacent: it points to payments processors seeking bank charters for direct rail access.",
  "Direct-access and charter ownership is a recurring strategic theme."),
]

THEMES = [
 ("Regulators are sequencing payments modernisation around data and liability, not just speed.",
  "Singapore's roadmap (data fields, P2M dispute rules) and EU VoP debates both show rails are fast enough; trust, reconciliation and fraud liability are the constraints."),
 ("Stablecoins are being absorbed via licences and existing rails.",
  "Thunes-Januar and Stripe's cards show utility via MiCA/payment-institution licences, SEPA access and card issuing."),
 ("Public-sector money is returning as a market-structure player.",
  "The digital euro framework and MAS's Rails Blueprint show central banks shaping retail and infrastructure design."),
]

IMPL = [
 ("1. Prioritise P2M/A2A dispute, data and reconciliation capability.",
  "PayNow Gen 2 and EU VoP experience show adoption depends on structured data, refund and dispute flows. Build these into R2P and A2A roadmaps before volumes scale."),
 ("2. Treat stablecoin as a settlement and funding option behind existing products.",
  "Evaluate licensed partners for on/off-ramp and payout rather than building new consumer propositions; check regulatory perimeter in UAE, Singapore and EU."),
 ("3. Plan for AI-agent initiated payments and tokenised credentials.",
  "MAS is already convening on agent payments; design authentication, mandate and liability models early, and keep architecture modular to adopt a possible Rails Blueprint."),
]

WATCH = [
 ("PayNow Gen 2 deep-linking standards and SGQR+ design details (2027).", "Technical specs will determine bank and PSP build effort and whether cross-app flows compete with cards."),
 ("European Parliament/Council vote on the digital euro.", "Watch holding limits, compensation model and merchant acceptance obligations."),
 ("UAE/GCC: no verified new development today.", "Watch CBUAE and Al Etihad Payments (Aani) for cross-border linkage and open finance licensing updates."),
]

def build(s):
    st = [g.cover_block(s), Spacer(1, 6*mm)]
    st.append(Paragraph("<b>Coverage note:</b> Today is a holiday (25 Dec). Search tooling could not surface items from the last 24 hours, so items below are the most significant recent developments (roughly last 3-5 weeks) and are labelled by date. Dates and figures come largely from secondary sources and should be confirmed against primary releases before external use. No verified UAE/GCC item this run.", s["italic"]))
    st.append(Spacer(1, 4*mm))
    st.append(g.section_header("1.", "TOP PAYMENTS HEADLINES", s)); st.append(Spacer(1, 3*mm))
    for n, h, what, why, reg, pl, tag, nov in H:
        b = [Paragraph(f"{n} {h}", s["headline"]),
             Paragraph("What happened", s["sub_lbl"]), Paragraph(what, s["body"]),
             Paragraph("Why it matters", s["sub_lbl"])] + g.bullets(why, s) + [Spacer(1, 2*mm), g.tag_row(tag, nov, reg, pl, s), Spacer(1, 3*mm)]
        st.append(KeepTogether(b))
    st.append(g.section_header("2.", "MAJOR FINTECH HEADLINES", s)); st.append(Spacer(1, 3*mm))
    for t, why, strat in F:
        st += [Paragraph(t, s["headline"]), Paragraph(why, s["body"]), Paragraph(f"<b>Strategic relevance:</b> {strat}", s["body"])]
    st.append(Spacer(1, 3*mm))
    st.append(g.section_header("3.", "WHAT MATTERS MOST", s)); st.append(Spacer(1, 3*mm))
    for t, b in THEMES:
        st.append(KeepTogether([Paragraph(t, s["theme_title"]), Paragraph(b, s["body"]), Spacer(1, 2*mm)]))
    st.append(g.section_header("4.", "IMPLICATIONS FOR A PAYMENTS PRODUCT LEADER", s)); st.append(Spacer(1, 3*mm))
    for t, b in IMPL:
        st.append(KeepTogether([Paragraph(t, s["theme_title"]), Paragraph(b, s["body"]), Spacer(1, 2*mm)]))
    st.append(g.section_header("5.", "WATCH NEXT", s)); st.append(Spacer(1, 3*mm))
    for t, b in WATCH:
        st.append(KeepTogether([Paragraph("● " + t, s["watchlbl"]), Paragraph(b, s["body"]), Spacer(1, 2*mm)]))
    st += [Spacer(1, 4*mm), HRFlowable(width="100%", thickness=0.3, color=g.SILVER),
           Paragraph("Sources: MAS media release (PayNow Gen 2 roadmap); PaymentsJournal (digital euro, 10 Dec 2026); Dealroom (Thunes/Januar); PYMNTS and Paypers stablecoin overviews; FinTech Weekly; The Paypers (TabaPay). Informational only; not legal or investment advice.", s["footer_note"])]
    return st

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm, topMargin=18*mm, bottomMargin=20*mm,
    title="Daily Payments & Fintech Intelligence Brief – December 25, 2026", author="Payments Intelligence")
s = g.build_styles()
doc.build(build(s), onFirstPage=g.on_page, onLaterPages=g.on_page)
print("ok", OUT)
