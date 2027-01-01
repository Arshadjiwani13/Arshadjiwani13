#!/usr/bin/env python3
"""Daily Payments & Fintech Intelligence Brief - 2027-01-01 (reuses styling from generate_briefing.py)."""
import generate_briefing as g
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, KeepTogether, PageBreak
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm

g.DATE = "January 1, 2027"
OUT = "/home/user/Arshadjiwani13/Daily_Payments_Fintech_Brief_2027-01-01.pdf"

H = [
 ("EU Instant Payments Regulation: non-euro Member States must receive instant euro payments from 9 January",
  "The IPR deadline for PSPs in non-euro EU Member States to receive instant euro credit transfers falls on 9 January 2027. Payment and e-money institutions in those states have until 9 April 2027, and sending plus Verification of Payee (VoP) is due 9 July 2027 (ECB). Euro-area banks have offered VoP since October 2025.",
  ["Extends the SCT Inst obligation to Poland, Sweden, Czechia, Hungary, Romania and others, and forces 24/7 liquidity and fraud tooling outside the euro area.",
   "Price parity with standard credit transfers removes the premium-pricing model for instant.",
   "VoP at the July date moves payee-name checks into the core payment flow, a direct A2A fraud-control precedent.",
   "Banks serving both euro and non-euro markets should expect single-rulebook pressure on their payments hubs."],
  "EU / non-euro EU", "European Commission, ECB, EPC, non-euro banks, PIs/EMIs", "Regulation / RTP", "Escalation / broader impact today (deadline in 8 days)"),
 ("Swift defers Standards Release 2026; CBPR+ structured-address cutover is off the November date",
  "Swift announced on 27 August 2026 that it would not run the 14 November 2026 release. Cross-border payment changes (CBPR+, MT Cat 1, SCORE+, SwiftGo) were pulled out, with a partial release set for 12 June 2027 and new payments dates promised by end-2026. The Bank of England deferred its November RTGS/CHAPS release in step. I could not locate the year-end Swift timetable; verify on swift.com.",
  ["Supersedes the 'November 2026 hard deadline' in our 24 April brief: remediation budgets should be re-phased, not dropped.",
   "Central-bank RTGS schedules are coupled to CBPR+ timing, so one deferral cascades across HVPS+ adopters.",
   "Unstructured-address removal is now an open date. Keep client data remediation going because screening and STP benefits do not depend on the deadline."],
  "Global / UK", "Swift, Bank of England, CBPR+ banks", "Infrastructure / Regulation", "Update to prior story: November 2026 date superseded"),
 ("MAS and ABS publish PayNow Generation 2 Phase 2 roadmap: SGQR+ switch, deep-linking, higher-value government payments",
  "The 18 November 2026 roadmap sets delivery for 2027-28. It covers an SGQR+ switch with a limited 2027 rollout, deep-linking standards by end-2027, enhanced data fields from end-2027, and higher-value government payments via PayNow from late 2027. SPaN will set dispute, refund and scam rules in stages over 2028. MAS will also develop a Future Payment Rails Blueprint in 2027.",
  ["Places dispute, refund and fraud rules at scheme level, so PSPs should expect operating-model and liability changes in 2028.",
   "SGQR+ links to regional QR networks, positioning Singapore as a QR interoperability hub alongside the Nexus work.",
   "Deep-linking and richer data fields are the building blocks for request-to-pay style flows on PayNow.",
   "The 2027 rails blueprint is the item to watch for direction on tokenised money and wholesale-retail convergence."],
  "Singapore", "MAS, ABS, SPaN, Singapore banks and wallets", "RTP / Infrastructure", "New today (not previously covered)"),
 ("EU Parliament adopts PSD3 and the Payment Services Regulation",
  "Sources report Parliament's plenary adoption in mid-December 2026 (reported dates vary between 14 and 16 December). Official Journal publication was still pending in late December and is expected in early 2027. Most rules apply roughly 21-27 months after entry into force, so general application lands around 2028-29.",
  ["Moves fraud liability, VoP for all credit transfers, open banking dashboards and PSP-to-platform obligations into a single directly applicable regulation.",
   "Open banking API obligations tighten (no mandatory fallback interface, permission dashboards), which helps A2A and variable recurring payments propositions.",
   "Fraud-sharing and impersonation-scam liability rules change the economics of instant A2A for banks and PSPs."],
  "EU", "European Parliament, Council, PSPs, TPPs", "Regulation / Open Finance", "New today"),
 ("MAS advances stablecoin legislation to implement its regulatory framework",
  "MAS consulted in 2026 on legislative amendments creating statutory definitions of 'stablecoin' and 'MAS-regulated stablecoin'. Law-firm summaries note added requirements beyond the 2023 framework, including limits on issuers' use of reserve yield, and a softer stance on multi-jurisdictional issuance. The exact consultation date is not confirmed in the sources I could reach.",
  ["Puts the framework on a statutory footing, which matters for banks considering stablecoin settlement, alongside BLOOM (tokenised deposits and stablecoin settlement, launched Oct 2025).",
   "Multi-jurisdictional issuance flexibility improves interoperability prospects with UAE and EU regimes.",
   "Reserve-yield limits reduce stablecoin issuer economics, which favours tokenised deposits as the bank-led alternative."],
  "Singapore", "MAS, stablecoin issuers, banks", "Stablecoins / Regulation", "Follow-up with material update"),
]

F = [
 ("Payments M&A: Brink's / NCR Atleos targeting close in early 2027; Nuvei / Payoneer expected mid-2027",
  "Brink's agreed to buy NCR Atleos for about $6.6bn, with closing expected in early January 2027 pending approvals. Nuvei's roughly $2.75bn cash offer for Payoneer is expected to close mid-2027. Closing status for both should be confirmed against company filings.",
  "Consolidation is concentrating cash and cross-border B2B capability. Payoneer is a cross-border SMB rail, so ownership changes may alter bank and partner relationships.",
  "Reassess vendor and counterparty concentration where these firms sit in your corridors."),
 ("Mastercard's $1.8bn BVNK deal: a network buys stablecoin infrastructure",
  "Mastercard agreed to acquire BVNK for up to $1.8bn (S&P Global), giving it licences and liquidity connections for stablecoin settlement.",
  "Card networks are absorbing stablecoin rails rather than competing with them, which reshapes the scheme, bank and fintech boundary for cross-border and payout flows.",
  "Stablecoin utility is being packaged inside incumbent networks, so treat it as a settlement option to evaluate, not a separate stack."),
]

THEMES = [
 ("Deadlines are slipping at the messaging layer but hardening at the regulatory layer.",
  "Swift and the Bank of England deferred CBPR+ changes, while the EU instant payments dates (9 Jan, 9 Apr, 9 Jul 2027) and PSD3/PSR move forward on fixed timetables."),
 ("Fraud and dispute liability is moving into scheme and regulatory rules.",
  "PayNow Gen2 dispute and scam rules, EU VoP and PSR liability shifts all treat instant payments as needing built-in recourse."),
 ("Stablecoins are being absorbed into regulated and incumbent structures.",
  "MAS is legislating, and Mastercard is buying infrastructure. The winning patterns look like regulated issuance plus incumbent distribution."),
]
IMPL = [
 ("1. Re-baseline the ISO 20022 programme, but do not stop it.",
  "Re-phase structured-address remediation against the deferred Swift timetable. Confirm the year-end Swift dates when available and protect the screening and STP gains."),
 ("2. Build instant-payment fraud controls as a product feature.",
  "VoP, scam-liability rules and scheme-level dispute processes are converging. Payee verification, confirmation-of-payee UX and refund flows should be on the 2027 roadmap for any A2A or RTP proposition."),
 ("3. Track Singapore's 2027 rails blueprint and QR interoperability.",
  "If you operate in Singapore or ASEAN corridors, SGQR+ and deep-linking are the concrete hooks for request-to-pay and cross-border acceptance."),
]
WATCH = [
 ("Swift's year-end timetable for CBPR+ changes.", "Promised by end-2026; I could not find it. Check swift.com first thing."),
 ("Official Journal publication of PSD3/PSR.", "Starts the application clock; expected early 2027."),
 ("Closing of Brink's / NCR Atleos.", "Guided for early January 2027 subject to approvals.")]

def build(s):
    st = [g.cover_block(s), Spacer(1, 6*mm)]
    st.append(Paragraph("Coverage note: web search returned few items dated within the last 24 hours (holiday period). "
      "Items below are the most decision-relevant recent developments, with dates given and unverified points flagged. "
      "None repeats the 24 April brief except where marked as an update.", s["footer_note"]))
    st += [Spacer(1, 3*mm), g.section_header("1.", "TOP PAYMENTS HEADLINES", s), Spacer(1, 3*mm)]
    for i, (h, w, why, reg, pl, tag, nov) in enumerate(H, 1):
        b = [Paragraph(f"{i}.  {h}", s["headline"]), Paragraph("What happened:", s["sub_lbl"]), Paragraph(w, s["body"]),
             Paragraph("Why it matters:", s["sub_lbl"])] + g.bullets(why, s) + [Spacer(1, 2*mm),
             g.tag_row(tag, nov, reg, pl, s), Spacer(1, 3*mm), HRFlowable(width="100%", thickness=0.5, color=g.SILVER), Spacer(1, 3*mm)]
        st.append(KeepTogether(b))
    st += [PageBreak(), g.section_header("2.", "MAJOR FINTECH HEADLINES", s), Spacer(1, 3*mm)]
    for i, (h, w, why, strat) in enumerate(F, 1):
        st.append(KeepTogether([Paragraph(f"{i}.  {h}", s["headline"]), Paragraph("What happened:", s["sub_lbl"]), Paragraph(w, s["body"]),
            Paragraph("Why it matters to fintech / payments:", s["sub_lbl"]), Paragraph(why, s["body"]),
            Paragraph("Strategic relevance:", s["sub_lbl"]), Paragraph(strat, s["italic"]), Spacer(1, 3*mm),
            HRFlowable(width="100%", thickness=0.5, color=g.SILVER), Spacer(1, 3*mm)]))
    st += [g.section_header("3.", "WHAT MATTERS MOST", s), Spacer(1, 3*mm)]
    for t, b in THEMES:
        st += [Paragraph("▶  " + t, s["theme_title"]), Paragraph(b, s["body"]), Spacer(1, 2*mm)]
    st += [g.section_header("4.", "IMPLICATIONS FOR A PAYMENTS PRODUCT LEADER", s), Spacer(1, 3*mm)]
    for t, b in IMPL:
        st.append(KeepTogether([Paragraph(t, s["theme_title"]), Paragraph(b, s["body"]), Spacer(1, 2*mm)]))
    st += [g.section_header("5.", "WATCH NEXT", s), Spacer(1, 3*mm)]
    for t, b in WATCH:
        st.append(KeepTogether([Paragraph("●  " + t, s["watchlbl"]), Paragraph(b, s["body"])]))
    st += [Spacer(1, 4*mm), HRFlowable(width="100%", thickness=0.3, color=g.SILVER), Paragraph(
      "Sources: ECB instant payments regulation pages; Swift and Bank of England deferral notices; MAS media releases (PayNow Gen2 roadmap, stablecoin legislation consultation); "
      "law-firm and trade summaries of PSD3/PSR adoption; S&amp;P Global, American Banker and Digital Transactions for M&amp;A. "
      "Informational only; not legal or investment advice.", s["footer_note"])]
    return st

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm, topMargin=18*mm, bottomMargin=20*mm,
                        title="Daily Payments & Fintech Intelligence Brief – January 1, 2027", author="Payments Intelligence")
doc.build(build(g.build_styles()), onFirstPage=g.on_page, onLaterPages=g.on_page)
print(OUT)
