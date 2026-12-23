#!/usr/bin/env python3
"""Daily Payments & Fintech Intelligence Brief - 23 Dec 2026 (reuses styling from generate_briefing.py)."""
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A4
import generate_briefing as g

g.DATE = "December 23, 2026"
OUT = "/home/user/Arshadjiwani13/Daily_Payments_Fintech_Brief_2026-12-23.pdf"

TOP = [
 ("1.", "Bridge wins final OCC trust-bank charter as OCC opens GENIUS Act licensing window",
  "On Dec 21, Bridge (Stripe-owned) received final OCC approval as a national trust bank and will move new and existing stablecoin issuance into it in coming weeks. This follows the OCC's Dec 14 opening of its application and waiver window for permitted payment stablecoin issuers ahead of the GENIUS Act effective date of Jan 18, 2027.",
  ["Stablecoin issuance is becoming a federally supervised, bank-like activity; charters are now a competitive moat, not a formality.",
   "Issuers at or under $10bn may be state-regulated if regimes are 'substantially similar' (NY, Wyoming likely), so expect a two-tier market.",
   "Treat as payments plumbing for B2B and cross-border settlement, not a retail story. Bank treasury and correspondent teams need a view on accepting regulated stablecoins by Q1 2027."],
  "United States", "Bridge, Stripe, OCC, FDIC, state regulators", "Regulation / Stablecoins", "Escalation / broader impact today"),
 ("2.", "Stripe becomes first global e-money institution to join Swish as a direct participant",
  "Stripe joined Sweden's Swish instant-payment scheme as a direct participant on Dec 21, reported as the first global e-money institution in the scheme.",
  ["Non-bank PSPs obtaining direct A2A scheme access erodes the bank-only access model and shifts economics from card interchange to account-based rails.",
   "Gives merchants a cheaper local A2A option inside a global PSP stack; pressure on acquirers and local wallets.",
   "Mirrors the access-widening trend in UK Faster Payments, SEPA Inst (IPR) and PayNow; a benchmark for GCC schemes such as Aani."],
  "Europe / Nordics", "Stripe, Swish, Nordic banks", "RTP / Market Structure", "New today"),
 ("3.", "Agentic payments move into infrastructure: Stripe Vault and Checkout.com's agent-volume signal",
  "On Dec 18 Stripe launched Stripe Vault, storing card credentials across processors and provisioning agentic tokens for Visa and Mastercard; Stripe cites more than 12 billion network tokens vaulted. On Dec 22 Checkout.com said agent-led payments on its network grew about 10x since October, citing single-use credentials for a WhatsApp shopping agent in France.",
  ["Credential portability across processors undercuts PSP lock-in; tokenization becomes the control point.",
   "Single-use, scoped credentials are the emerging risk model for agent purchases (authorisation, liability and dispute rules still open).",
   "Growth figures are vendor-reported and from a small base; treat as direction, not market size."],
  "Global", "Stripe, Checkout.com, Visa, Mastercard", "Product Launch / Fraud-Risk", "New today"),
 ("4.", "European Parliament approves PSD3 and the Payment Services Regulation",
  "Per a Dec 16 newsletter, Parliament approved PSD3 and the PSR, replacing PSD2 with a focus on fraud, open banking, national inconsistencies and bank vs non-bank competition. Most provisions apply 21 months after entry into force, implying late 2028 or early 2029.",
  ["A regulation (PSR) rather than a directive reduces national divergence for pan-EU payment products.",
   "Fraud liability and open banking obligations directly affect A2A and request-to-pay business cases.",
   "Long runway, but dashboards, permission UX and fraud-data sharing designs should start in 2027 roadmaps."],
  "Europe", "European Parliament, banks, PSPs, TPPs", "Regulation / Open Finance", "Follow-up with material update (verify final text on EU sources)"),
 ("5.", "MAS and ABS publish PayNow Gen 2 roadmap, with a Future Payment Rails Blueprint due in 2027",
  "Published 18 Nov (surfaced in Dec coverage; first time in this brief). The roadmap covers SGQR+ interoperability (limited rollout 2027), deep-linking standards by end-2027, higher-value government payments from late 2027, richer structured data fields from end-2027, and P2M dispute/scam rules during 2028. MAS will also explore AI-agent payments, micropayments and tokenised credentials.",
  ["Singapore is pushing PayNow from P2P toward P2M, with scheme-level dispute rules, which is the missing piece for A2A commerce.",
   "Structured data fields support ISO 20022-style reconciliation for businesses and government.",
   "The 2027 multi-rail blueprint signals FAST will not be the only rail; plan for orchestration across rails."],
  "Singapore", "MAS, ABS, SPaN, banks", "RTP / Regulation", "New to this brief (not new in the last 24h)"),
]

FIN = [
 ("Rabobank signs ~$750m, ten-year mortgage modernisation deal with Cognizant; Temenos/Azure test shows 16,385 TPS",
  "Rabobank outsources mortgage technology and operations to Cognizant, which acquired Ohpen; Rabobank takes a minority stake in the new platform business. Separately, Temenos and Microsoft ran a 50m-customer core banking test at 16,385 TPS.",
  "Progressive core migration and platform-as-a-service from a bank-backed vendor is replacing big-bang replacement; it shapes payment hub and ledger sourcing decisions.",
  "Expect more bank-vendor JVs and incremental cloud core strategies."),
 ("Visa Tap to Phone passes one billion transactions",
  "Visa reports more than 25m active devices in 100+ markets, with over 30% of merchants new to Visa acceptance.",
  "Soft-POS widens card acceptance to micro-merchants, a segment A2A/QR schemes also target.",
  "Acceptance expansion is the card networks' counter to A2A in small merchant segments."),
 ("Pepkor receives conditional South African approval for PlusB bank",
  "The retailer (6,500+ stores) plans to launch between April and September 2027 and targets 1.8m primary banking customers by 2032.",
  "Retail-led banking with owned distribution and payments data raises competitive pressure on incumbents in emerging markets.",
  "Retailer-bank model is a template for GCC and ASEAN conglomerates."),
]

THEMES = [
 ("Access is widening.", "Non-bank PSPs are gaining direct scheme access (Swish) and federal charters (Bridge), so the bank-only perimeter around payment rails keeps shrinking."),
 ("Regulation sets the pace for stablecoins and A2A.", "GENIUS implementation, the Bank of England sterling stablecoin regime, PSD3/PSR and PayNow Gen 2 all move from principles to operating rules."),
 ("Agentic commerce is a tokenization and credential problem first.", "Vendors are building vaults, scoped tokens and single-use credentials; MAS is already scoping agent payments."),
]

TAKE = [
 "Monitor: Jan 18, 2027 GENIUS effective date, the OCC licence pipeline, and how correspondent banks treat regulated stablecoins for settlement.",
 "Strategic bet strengthening: multi-rail orchestration. MAS's 2027 blueprint, scheme access for PSPs and PSD3 all favour platforms that abstract rails, data fields and dispute handling.",
 "Prepare for agent-initiated payments: define credential scoping, liability and dispute flows now; PayNow deep-linking and tokenised recurring credentials are the Singapore context to design against.",
]

WATCH = [
 "Bank of England final systemic sterling stablecoin framework (reported: £40bn initial cap per coin, 30% unremunerated central bank deposits, redemption within 24h). Confirm against BoE primary text.",
 "Swift's new timeline for its postponed payments-scheme changes (a regulations tracker expects publication by end of December 2026).",
 "UAE: CBUAE board release of Dec 8 on digital transformation and international connectivity; digital dirham rollout timing remains unclear in sources.",
]

def build():
    s = g.build_styles(); st = []
    st += [g.cover_block(s), Spacer(1, 8*mm), g.section_header("1.", "TOP PAYMENTS HEADLINES", s), Spacer(1, 3*mm)]
    for n, h, what, why, reg, pl, tag, nov in TOP:
        st.append(KeepTogether([Paragraph(f"{n} {h}", s["headline"]), g.tag_row(tag, nov, reg, pl, s),
            Paragraph("What happened", s["sub_lbl"]), Paragraph(what, s["body"]),
            Paragraph("Why it matters", s["sub_lbl"]), *g.bullets(why, s), Spacer(1, 3*mm)]))
    st += [Spacer(1, 3*mm), g.section_header("2.", "MAJOR FINTECH HEADLINES", s)]
    for h, what, why, strat in FIN:
        st.append(KeepTogether([Paragraph(h, s["headline"]), Paragraph(f"<b>What happened:</b> {what}", s["body"]),
            Paragraph(f"<b>Why it matters:</b> {why}", s["body"]), Paragraph(f"<b>Strategic relevance:</b> {strat}", s["italic"])]))
    st += [Spacer(1, 4*mm), g.section_header("3.", "WHAT MATTERS MOST", s)]
    for t, b in THEMES: st.append(Paragraph(f"<b>{t}</b> {b}", s["body"]))
    st += [Spacer(1, 4*mm), g.section_header("4.", "IMPLICATIONS FOR A PAYMENTS PRODUCT LEADER", s)]
    for i, t in enumerate(TAKE, 1): st.append(Paragraph(f"<b>{i}.</b> {t}", s["body"]))
    st += [Spacer(1, 4*mm), g.section_header("5.", "WATCH NEXT", s)]
    st += g.bullets(WATCH, s)
    st.append(Paragraph("Note: compiled from secondary aggregators and trade press retrieved on Dec 23, 2026; primary sources were fetched only for the MAS and OCC items. Vendor-reported metrics are unaudited. Verify specifics against primary sources before relying on them. Prior brief (Apr 24, 2026) stories were not repeated.", s["footer_note"]))
    return st

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm, topMargin=18*mm, bottomMargin=20*mm,
    title="Daily Payments & Fintech Intelligence Brief – December 23, 2026", author="Payments Intelligence")
doc.build(build(), onFirstPage=g.on_page, onLaterPages=g.on_page)
print("ok", OUT)
