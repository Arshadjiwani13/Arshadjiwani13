from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether

OUT="/home/user/Arshadjiwani13/Daily_Payments_Fintech_Brief_2026-12-24.pdf"
NAVY=HexColor("#0F3782"); GR=HexColor("#6E6E6E")
S=lambda n,**k: ParagraphStyle(n,fontName=k.pop("f","Helvetica"),fontSize=k.pop("s",9.5),leading=k.pop("l",13),**k)
st=dict(t=S("t",f="Helvetica-Bold",s=20,l=26,textColor=white),d=S("d",s=12,l=16,textColor=HexColor("#B4D2FF")),
 h=S("h",f="Helvetica-Bold",s=12,l=16,textColor=NAVY,spaceBefore=10,spaceAfter=2),
 hl=S("hl",f="Helvetica-Bold",s=10.5,l=14,textColor=NAVY,spaceBefore=8),
 b=S("b",spaceBefore=2),bl=S("bl",leftIndent=12,bulletIndent=2,spaceBefore=1),
 m=S("m",f="Helvetica-Oblique",s=8.5,l=11,textColor=GR,spaceBefore=2))
P=lambda x,k="b":Paragraph(x,st[k])
def item(title,what,why,meta):
    return KeepTogether([P(title,"hl"),P("<b>What happened:</b> "+what),P("<b>Why it matters:</b>")]+
      [Paragraph(w,st["bl"],bulletText="•") for w in why]+[P(meta,"m")])
el=[]
cov=Table([[P("Daily Payments &amp; Fintech Intelligence Brief","t")],[P("24 December 2026","d")]],colWidths=[174*mm])
cov.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),NAVY),("LEFTPADDING",(0,0),(-1,-1),10),("TOPPADDING",(0,0),(-1,-1),8),("BOTTOMPADDING",(0,0),(-1,-1),8)]))
el+= [cov,P("Holiday-period news flow is thin. Several items below are 2-23 days old but are the strongest recent signals; each carries an accurate date and novelty marker. Nothing from the past 24 hours met the inclusion bar except the Korea item (22 Dec).","m"),
 P("1. Top Payments Headlines","h")]
el.append(item("MAS and ABS publish PayNow Generation 2 implementation roadmap",
 "On 17 Dec, MAS and ABS set out a phased roadmap following the Phase 1 study announced in June. Enhancements broaden PayNow beyond P2P toward programmable business and government payments. Timeline: limited rollout of higher government-payment limits with one agency in late 2027; richer data fields for business payments and reconciliation by end-2027; dispute, refund, fraud and scam arrangements in 2028. Industry solution-validation testing is under way for very small, high-frequency and high-volume payments.",
 ["Positions PayNow as a B2B/G2B rail, not just a retail P2P one: data richness and reconciliation are the gap versus cards and SWIFT-based flows.","Dispute/refund and scam-liability arrangements are the real product shift; they bring R2P-like rail capabilities and shape bank liability models.","Micro-payment economics testing signals scheme-level interest in commerce use cases that cards currently serve."],
 "Region: Singapore | Players: MAS, ABS, Singapore banks | Tag: RTP / Regulation | Novelty: New (this week)"))
el.append(item("CBUAE signs Montran to implement next-generation RTGS",
 "On 17 Dec, the Central Bank of the UAE signed an agreement with Montran to implement a next-generation real-time gross settlement system under its financial infrastructure transformation programme. Stated goals: faster high-value settlement, better liquidity management and a scalable base for future payment innovation. No go-live date was published.",
 ["Completes the core-settlement layer behind Aani and the wider FIT programme; ISO 20022-native high-value settlement is the enabler for cross-border and wholesale modernisation.","Vendor choice signals a platform-based, not bespoke, approach by Gulf central banks; watch for AFAQ / Buna interlinking requirements.","Banks will face liquidity-tooling and connectivity change; timeline disclosure is the item to watch."],
 "Region: UAE | Players: CBUAE, Montran | Tag: Infrastructure | Novelty: New (this week)"))
el.append(item("South Korea outlines stablecoin legal framework for cross-border remittance and trade settlement",
 "Per a 22 Dec report citing News1, Korea plans a Foreign Exchange Transactions Act amendment in H2 2027 to legalise stablecoin-based remittances and trade settlement, coordinated with the Digital Assets Act. Proposed issuer rules: KRW 5bn minimum capital and 100% reserves, with bank-majority consortiums initially. The Bank of Korea plans to bring its international won settlement network online in January 2027 with RTGS.",
 ["Another major economy ties stablecoins to FX-law reform and bank-led issuance: utility is regulated into existing remittance rails rather than around them.","Bank-majority issuer structure is a competitive signal for fintechs and crypto-native players.","Relevant to Asia corridor strategy; Korean wallets (Kakao Pay) and Woori are exploring pilots."],
 "Region: Korea / Asia | Players: Korean government, FSC, BoK, Woori, Kakao Pay | Tag: Stablecoins / Cross-Border | Novelty: New today. Note: proposals, not enacted law; secondary-source reporting."))
el.append(item("Fed finalises Regulation J change allowing intermediaries in FedNow",
 "The Federal Reserve finalised on 1 Dec a rule letting FedNow participants use intermediary banks, including foreign banks, effective early 2027. The Board's rule initially covers the domestic leg only; cross-border expansion is under evaluation. Stripe, Visa and Wise supported the proposal.",
 ["Opens FedNow as the domestic leg of cross-border flows, competing with ACH/wire-based and card-push corridors.","Roughly a quarter of US institutions use FedNow; fraud concerns remain an adoption brake.","Reduces the need for correspondent-style routing in USD inbound/outbound flows over time."],
 "Region: US | Players: Federal Reserve, Stripe, Visa, Wise | Tag: RTP / Cross-Border | Novelty: Follow-up with material update (finalised, now effective-dated). 3+ weeks old."))
el.append(item("Swift defers cross-border changes from SR2026; structured-address timeline reset",
 "Swift cancelled the 14 Nov 2026 release, extracting CBPR+ and MT Category 1 changes because of industry readiness concerns on mandatory structured postal addresses. Client notices point to a deferred release on 12 June 2027; Swift lists advance CBPR+ usage guidelines for November 2027 (published 18 Dec).",
 ["Structured-address enforcement is slipping: expect continued hybrid-address handling and repair costs through 2027.","Banks should re-baseline CBPR+ roadmaps and payment-screening and data-quality workstreams.","Confirm dates against Swift's own notices; the June 2027 date comes from a client notice."],
 "Region: Global | Players: Swift, banks | Tag: Infrastructure | Novelty: Follow-up with material update (new usage guidelines 18 Dec)."))
el.append(P("2. Major Fintech Headlines","h"))
el.append(P("No major non-payments fintech development worth including today. (Circle's pending acquisition of Singapore-based Tazapay, about $400M, still awaits MAS approval; no new development found.)"))
el.append(P("3. What matters most","h"))
for t in ["<b>Central banks are rebuilding the core.</b> UAE RTGS, Singapore PayNow Gen 2 and FedNow rule changes all move infrastructure toward richer data, programmability and business use cases.",
 "<b>Stablecoin utility is being regulated into bank-led structures</b> (Korea) rather than left outside the system.",
 "<b>Migration deadlines slip when data quality is hard</b> (Swift structured addresses); data, not messaging format, is the bottleneck."]:
    el.append(Paragraph(t,st["bl"],bulletText="•"))
el.append(P("4. Implications for a payments product leader","h"))
for t in ["<b>Monitor:</b> PayNow Gen 2 dispute and refund design (2028) and CBUAE RTGS timelines; both will set requirements for bank APIs and liquidity tooling.",
 "<b>Strengthening bet:</b> data-rich A2A for B2B and government payments, with reconciliation and refund workflows, ahead of consumer P2P.",
 "<b>Re-plan:</b> CBPR+ structured address programmes can be sequenced later, but address data cleansing should continue; evaluate FedNow intermediary routing for USD flows from 2027."]:
    el.append(Paragraph(t,st["bl"],bulletText="•"))
el.append(P("5. Watch next","h"))
for t in ["Montran/CBUAE RTGS go-live and ISO 20022 / AFAQ connectivity details.","UK cross-border payments action plan (HMT/FCA), expected early 2027.","Bank of Korea won settlement network (Jan 2027) and stablecoin issuer rules."]:
    el.append(Paragraph(t,st["bl"],bulletText="•"))
el.append(P("Sources: MAS/ABS PayNow Gen 2 release (17 Dec 2026), WAM and Gulf Today (CBUAE-Montran), crypto.news citing News1 (22 Dec), Banking Dive (Fed Reg J), Clearstream/Forvis Mazars/Swift (SR2026), DealStreetAsia/Banking Dive (Circle-Tazapay). Some pages could not be fetched directly; details rely on search summaries and secondary reporting.","m"))
SimpleDocTemplate(OUT,pagesize=A4,leftMargin=18*mm,rightMargin=18*mm,topMargin=15*mm,bottomMargin=15*mm).build(el)
