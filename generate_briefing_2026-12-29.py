#!/usr/bin/env python3
"""Daily Payments & Fintech Intelligence Brief - 29 Dec 2026 (reuses layout helpers)."""
import generate_briefing as g
from reportlab.platypus import Paragraph, Spacer, KeepTogether, HRFlowable, PageBreak, SimpleDocTemplate
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm

g.DATE = "December 29, 2026"
g.OUTPUT = "/home/user/Arshadjiwani13/Daily_Payments_Fintech_Brief_2026-12-29.pdf"

NOTE = ("Coverage note: the last 24 hours (28-29 Dec) were a thin news window - holiday period, with no "
        "material payments-industry releases found. To keep the brief decision-useful, items below are the most "
        "significant developments of the past ~6 weeks that were not covered in the 24 April brief; each shows its "
        "date. Figures come from press coverage and should be verified against primary releases before external use.")

H = [
 dict(num="1.", headline="MAS/ABS publish PayNow Gen 2 roadmap; MAS to draft a 'Future Payment Rails Blueprint' in 2027",
  what=("MAS and ABS (18 Nov 2026) set out the Phase 2 implementation roadmap: limited SGQR+ interoperability switch in 2027 "
        "(wider in 2028), deep-linking standards and a central facility by end-2027, higher PayNow limits for government payments "
        "piloting with one agency in late 2027, richer structured data fields (merchant ID, invoice reference) from end-2027, and "
        "staged SPaN rules for disputes, refunds and scams in 2028. MAS will also work on payment types for AI agents, "
        "micro-payments and tokenised credentials."),
  why=["Closes the gap between PayNow as a P2P rail and a merchant/B2B rail: data-rich A2A with dispute rules is the R2P/commerce enabler.",
       "A 'multi-rail' blueprint (2027) signals MAS will optimise for cost, speed-to-market and resilience across rails - not defend a single stack.",
       "Banks and PSPs should plan for SGQR+ switch integration, ISO 20022-style data enrichment and dispute handling in 2027-28 roadmaps.",
       "Explicit mention of agentic payments puts them on a central-bank-sponsored rail agenda."],
  region="Singapore", players="MAS, ABS, SPaN, BCS, Singapore banks and wallets", tag="RTP / Infrastructure / Regulation", novelty="New to this brief"),
 dict(num="2.", headline="UAE completes first live cross-border Digital Dirham payment on Jisr (ADIB - Azer-Turk Bank)",
  what=("ADIB and Azerbaijan's Azer-Turk Bank settled an AED 1m wholesale Digital Dirham payment on the CBUAE's multi-CBDC Jisr platform, "
        "reported 21 Dec 2026, under CBUAE and Central Bank of Azerbaijan oversight. Joint testing was completed on 31 Jul 2026, and "
        "Azerbaijan's central bank has joined Jisr as a lead participant."),
  why=["Moves wholesale CBDC from pilot to a live, regulator-supervised corridor - a tangible alternative to correspondent banking for UAE trade corridors.",
       "Jisr as a multi-CBDC hub gives CBUAE a Nexus-like connectivity play, with the UAE as the hub.",
       "Banks gain a treasury-funding use case (counterparty buys CBDC to fund), not only payments - relevant to liquidity and FX product design.",
       "Scale is small (AED 1m); watch for corridor count and recurring volumes."],
  region="UAE / GCC / Azerbaijan", players="CBUAE, Central Bank of Azerbaijan, ADIB, Azer-Turk Bank, Jisr", tag="Cross-Border / Market Structure", novelty="New to this brief"),
 dict(num="3.", headline="Update to prior story: Fed finalises FedNow cross-border rule, unchanged from April proposal",
  what=("On 1 Dec 2026 the Federal Reserve Board finalised amendments allowing FedNow participants to use intermediaries other than "
        "Reserve Banks for the international leg of payments. The text matches the April proposal and takes effect 30 days after "
        "Federal Register publication. It covers only the FedNow leg; it does not make end-to-end international transfers instant."),
  why=["Regulatory uncertainty is removed: correspondent banks and PSPs can now design designated-intermediary propositions for USD corridors in 2027.",
       "The Fed's materials do not mention stablecoins - treat claims that this is a stablecoin enabler with caution.",
       "FX, sanctions screening and cut-off alignment remain the real bottlenecks, so value will go to orchestrators who solve them."],
  region="United States", players="Federal Reserve, US banks and credit unions, correspondent banks, cross-border PSPs", tag="Cross-Border / RTP / Regulation", novelty="Follow-up with material update (proposal -> final rule)"),
 dict(num="4.", headline="Block agrees ~$964m DOJ settlement over Cash App AML failures (deferred prosecution agreement)",
  what=("Block admitted it willfully failed to maintain an effective AML programme from about Nov 2019 to Mar 2023 and agreed a three-year "
        "deferred prosecution agreement with annual progress reporting (reported ~18 Dec 2026). Headline amount is ~$964m; "
        "one report puts the net figure near $764m after credits for earlier penalties. Sources differ on the net amount."),
  why=["A criminal-level admission by a scaled wallet sets the enforcement bar for growth-first fintechs: onboarding, monitoring and fraud controls are board-level.",
       "Expect read-across to sponsor banks, BaaS and P2P/wallet operators: tighter KYC at onboarding and transaction-monitoring evidence.",
       "Controls cost will move into unit economics for wallet and A2A propositions."],
  region="United States", players="Block / Cash App, US DOJ", tag="Fraud-Risk / Regulation", novelty="New to this brief"),
 dict(num="5.", headline="UK PSR orders Visa and Mastercard to file UK Regulatory Financial Statements",
  what=("Reported 2 Dec 2026: the PSR requires both schemes to submit Regulatory Financial Statements for their UK card operations, "
        "first covering 2024-2026 and due 1 Dec 2027, then annually. The aim is to assess UK profitability and whether earlier "
        "competition concerns are justified. No remedies have been announced."),
  why=["Creates the evidence base for possible future scheme-fee intervention - a lever that would improve A2A/open banking economics relative to cards.",
       "Merchants and acquirers should track disclosure outcomes when negotiating scheme and interchange-plus terms.",
       "Signals continued UK regulatory pressure on card economics alongside the push for pay-by-bank."],
  region="UK", players="PSR, Visa, Mastercard, acquirers, merchants", tag="Cards / Regulation / Market Structure", novelty="New to this brief"),
]

F = [
 dict(num="1.", headline="Payoneer wins OCC conditional approval for a stablecoin national trust bank (PAYO Digital Bank)",
  what=("OCC preliminary conditional approval dated 20 Nov 2026. Payoneer has 18 months to operationalise, with $8m Tier 1 capital within 12 months; "
        "plans a dollar-backed PAYO-USD. OCC began accepting GENIUS Act applications on 14 Dec."),
  why="A cross-border B2B payments specialist moving to issue its own regulated stablecoin is a utility use case rather than a speculative one, and a model other PSPs may copy.",
  strategic="Payments firms are acquiring regulated money-issuer status to control settlement and FX cost."),
 dict(num="2.", headline="Klarna becomes the first non-card method in Adyen's agentic checkout",
  what=("Announced 19-20 Nov 2026: Adyen merchants can offer Klarna (pay in full, instalments, financing) when an AI agent checks out, "
        "built on Klarna's open payment-handler specification; Klarna also supports Google AP2/UCP and Stripe ACP."),
  why="Agentic commerce is moving past cards: authorisation, credential and protocol layers are being standardised, which shapes how A2A and BNPL get invoked by agents.",
  strategic="Protocol compatibility (AP2, ACP, handler specs) is becoming a distribution requirement for payment methods."),
]

THEMES = [
 ("Rails are being re-architected around data and multi-rail design.",
  "MAS's PayNow Gen 2 and Future Payment Rails Blueprint, and FedNow's intermediary model, show central banks treating rails as composable layers where data richness, disputes and interoperability determine value."),
 ("Central-bank digital money is gaining real corridors in the Gulf.",
  "Jisr's live Digital Dirham corridor shows CBDC value is in wholesale settlement and treasury funding between hubs, not retail novelty."),
 ("Enforcement and economics scrutiny are converging on incumbents and scale fintechs.",
  "Block's AML admission and the PSR's scheme-profitability disclosure both raise the cost of weak controls or opaque economics, favouring compliant, transparent A2A and regulated stablecoin models."),
]
IMPL = [
 ("1. Re-baseline the Singapore roadmap against the 2027-28 PayNow Gen 2 milestones.",
  "SGQR+ switch, deep-linking and enhanced data fields set the sequence for merchant/R2P propositions. Decide now which you will pilot in 2027 and what dispute and refund capabilities you need."),
 ("2. Build USD corridor options around FedNow intermediaries and Jisr-type hubs.",
  "Evaluate designated-intermediary partnerships for FedNow in 2027 and CBDC or multi-hub connectivity for GCC corridors; the differentiator is FX, screening and liquidity orchestration."),
 ("3. Treat financial-crime controls and protocol readiness as product features.",
  "After Block, expect sponsor-bank and regulator scrutiny of onboarding and monitoring. In parallel, agent-ready payment methods need protocol support; plan both in the 2027 backlog."),
]
WATCH = [
 ("FedNow rule effective date.", "30 days after Federal Register publication; watch for first intermediary propositions."),
 ("GENIUS Act implementation.", "OCC applications opened 14 Dec and a Treasury state-regime rule was listed on 23 Dec; watch approvals."),
 ("CBUAE Jisr expansion.", "Further corridors and volumes beyond Azerbaijan, and any retail Digital Dirham implementing regulations."),
]

def build_story(s):
    st = [g.cover_block(s), Spacer(1, 6*mm), Paragraph(NOTE, s["footer_note"]), Spacer(1, 4*mm)]
    st += [g.section_header("1.", "TOP PAYMENTS HEADLINES", s), Spacer(1, 3*mm)]
    for h in H:
        b = [Paragraph(f"{h['num']}  {h['headline']}", s["headline"]), Paragraph("What happened:", s["sub_lbl"]),
             Paragraph(h["what"], s["body"]), Paragraph("Why it matters:", s["sub_lbl"])]
        b += g.bullets(h["why"], s) + [Spacer(1, 2*mm), g.tag_row(h["tag"], h["novelty"], h["region"], h["players"], s),
             Spacer(1, 3*mm), HRFlowable(width="100%", thickness=0.5, color=g.SILVER), Spacer(1, 3*mm)]
        st.append(KeepTogether(b))
    st += [PageBreak(), g.section_header("2.", "MAJOR FINTECH HEADLINES", s), Spacer(1, 3*mm)]
    for h in F:
        b = [Paragraph(f"{h['num']}  {h['headline']}", s["headline"]), Paragraph("What happened:", s["sub_lbl"]),
             Paragraph(h["what"], s["body"]), Paragraph("Why it matters to fintech / payments:", s["sub_lbl"]),
             Paragraph(h["why"], s["body"]), Paragraph("Strategic relevance:", s["sub_lbl"]),
             Paragraph(h["strategic"], s["italic"]), Spacer(1, 3*mm),
             HRFlowable(width="100%", thickness=0.5, color=g.SILVER), Spacer(1, 3*mm)]
        st.append(KeepTogether(b))
    for num, title, items, kind in [("3.", "WHAT MATTERS MOST", THEMES, "t"), ("4.", "IMPLICATIONS FOR A PAYMENTS PRODUCT LEADER", IMPL, "t"),
                                    ("5.", "OPTIONAL WATCHLIST - Watch Next", WATCH, "t")]:
        st += [g.section_header(num, title, s), Spacer(1, 3*mm)]
        for t, body in items:
            st.append(KeepTogether([Paragraph(t, s["theme_title"]), Paragraph(body, s["body"]), Spacer(1, 2*mm)]))
    return st

def main():
    doc = SimpleDocTemplate(g.OUTPUT, pagesize=A4, leftMargin=20*mm, rightMargin=20*mm, topMargin=18*mm, bottomMargin=20*mm,
        title=f"Daily Payments & Fintech Intelligence Brief - {g.DATE}", author="Payments Intelligence")
    doc.build(build_story(g.build_styles()), onFirstPage=g.on_page, onLaterPages=g.on_page)
    print("created", g.OUTPUT)

if __name__ == "__main__":
    main()
