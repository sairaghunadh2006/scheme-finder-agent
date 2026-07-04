# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Scheme Finder Tools")

# ─────────────────────────────────────────────────────────────────────────────
# DATA — Central + State Schemes
# ─────────────────────────────────────────────────────────────────────────────

CENTRAL_SCHEMES = [
    {
        "name": "PM-KISAN (Pradhan Mantri Kisan Samman Nidhi)",
        "track": "Farmer",
        "description": "Central sector scheme providing Rs 6,000/year income support to all land-holding farmer families.",
        "eligibility": "All land-holding farmer families with cultivable land.",
        "documents": ["Aadhaar Card", "Land holding papers (Khasra/Khatauni)", "Bank account details", "Citizenship proof"],
        "steps": ["Visit pmkisan.gov.in", "Click 'New Farmer Registration' in Farmers Corner", "Fill form with Aadhaar + land details", "Upload documents and submit"],
        "portal": "pmkisan.gov.in"
    },
    {
        "name": "PM-KMY (Pradhan Mantri Kisan Maandhan Yojana)",
        "track": "Farmer",
        "description": "Pension scheme for small and marginal farmers, providing Rs 3,000/month after age 60.",
        "eligibility": "Small/marginal farmers aged 18–40 with cultivable land up to 2 hectares.",
        "documents": ["Aadhaar Card", "Land Records (up to 2 ha)", "Bank account details"],
        "steps": ["Visit Common Service Centre (CSC) near you", "Complete enrollment form with Aadhaar and land records", "Contribute monthly premium (Rs 55–200 based on age)"],
        "portal": "maandhan.in"
    },
    {
        "name": "PMJDY (Pradhan Mantri Jan Dhan Yojana)",
        "track": "Financial Inclusion",
        "description": "Zero-balance bank account with RuPay debit card, accident insurance of Rs 2 lakh, and overdraft facility.",
        "eligibility": "Any Indian citizen without a bank account. Priority to rural/semi-urban households.",
        "documents": ["Aadhaar Card or Voter ID", "Address proof", "Passport-size photo"],
        "steps": ["Visit nearest bank branch", "Fill PMJDY account opening form", "Submit identity and address proof"],
        "portal": "pmjdy.gov.in"
    },
    {
        "name": "PMJJBY (Pradhan Mantri Jeevan Jyoti Bima Yojana)",
        "track": "Insurance",
        "description": "Life insurance cover of Rs 2 lakh for death due to any reason at a premium of Rs 436/year.",
        "eligibility": "Bank account holders aged 18–50 years.",
        "documents": ["Aadhaar Card", "Bank account details", "Auto-debit consent form"],
        "steps": ["Approach your bank or CSC", "Fill enrollment form with nominee details", "Premium is auto-debited yearly"],
        "portal": "jansuraksha.gov.in"
    },
    {
        "name": "PMSBY (Pradhan Mantri Suraksha Bima Yojana)",
        "track": "Insurance",
        "description": "Accidental insurance cover of Rs 2 lakh for accidental death/disability at Rs 20/year premium.",
        "eligibility": "Bank account holders aged 18–70 years.",
        "documents": ["Aadhaar Card", "Bank account details", "Auto-debit consent form"],
        "steps": ["Approach your bank or via banking app", "Fill enrollment form", "Rs 20 auto-debited yearly"],
        "portal": "jansuraksha.gov.in"
    },
    {
        "name": "PMAY-G (Pradhan Mantri Awas Yojana – Gramin)",
        "track": "Housing",
        "description": "Financial assistance of Rs 1.20 lakh (plain) or Rs 1.30 lakh (hilly/NE) for constructing pucca houses.",
        "eligibility": "Homeless families or families living in kutcha/dilapidated houses in rural areas (SECC 2011 listed).",
        "documents": ["Aadhaar Card", "Job Card (MGNREGA)", "Bank account details", "BPL/SECC list proof"],
        "steps": ["Contact Gram Panchayat", "Verify name in SECC 2011 list", "Submit application at Block office", "Funds released in installments linked to construction stages"],
        "portal": "pmayg.nic.in"
    },
    {
        "name": "MGNREGS (Mahatma Gandhi National Rural Employment Guarantee Scheme)",
        "track": "Employment",
        "description": "Guaranteed 100 days of wage employment per year to rural household members who wish to do unskilled manual work.",
        "eligibility": "Adult members of any rural household willing to do unskilled manual work.",
        "documents": ["Aadhaar Card", "Bank/Post Office account", "Application to Gram Panchayat"],
        "steps": ["Apply for Job Card at local Gram Panchayat", "Receive Job Card within 15 days", "Demand work in writing to Gram Panchayat", "Work starts within 15 days of demand"],
        "portal": "nrega.nic.in"
    },
    {
        "name": "Ayushman Bharat (PMJAY)",
        "track": "Health",
        "description": "Health cover of Rs 5 lakh per family per year for secondary and tertiary hospitalization, covering 10.7 crore families.",
        "eligibility": "Families listed under SECC 2011 database (BPL families in rural/urban areas).",
        "documents": ["Aadhaar Card", "Ration Card or BPL proof", "PMJAY e-card (generated at empanelled hospital or CSC)"],
        "steps": ["Visit nearest empanelled hospital or CSC", "Verify eligibility on pmjay.gov.in", "Get e-card generated with Aadhaar", "Avail cashless treatment at empanelled hospitals"],
        "portal": "pmjay.gov.in"
    },
    {
        "name": "NSP (National Scholarship Portal)",
        "track": "Education",
        "description": "Central scholarships for students from class 1 to post-graduation level (OBC, SC, ST, Minority, Meritorious).",
        "eligibility": "Students from economically weaker sections, OBC/SC/ST/Minority community, based on income and merit.",
        "documents": ["Aadhaar Card", "Mark sheets of previous class", "Income certificate", "Bank account details", "Category certificate (SC/ST/OBC/Minority)"],
        "steps": ["Register at scholarships.gov.in", "Choose scheme category", "Fill application with marks and income details", "Upload documents and submit"],
        "portal": "scholarships.gov.in"
    },
    {
        "name": "PMMVY (Pradhan Mantri Matru Vandana Yojana)",
        "track": "Women & Child",
        "description": "Maternity benefit of Rs 5,000 in three installments for pregnant and lactating women for the first live birth.",
        "eligibility": "Pregnant and lactating women aged 19+ years for first live birth.",
        "documents": ["Aadhaar Card", "MCP Card (Mother and Child Protection)", "Bank account details", "Age proof"],
        "steps": ["Register at Anganwadi Centre (AWC) or ASH worker", "Submit installment-wise claims linked to ANC check-up milestones", "Rs 5,000 credited in three phases to bank account"],
        "portal": "pmmvy.wcd.gov.in"
    },
    {
        "name": "PMKVY (PM Kaushal Vikas Yojana)",
        "track": "Skill Development",
        "description": "Free short-term skill training and certification for youth to improve employability, with monetary reward of Rs 8,000.",
        "eligibility": "Indian nationals aged 15–45 years who are school/college dropout or unemployed.",
        "documents": ["Aadhaar Card", "Bank account details", "Education qualification certificate"],
        "steps": ["Find nearest PMKVY training center at pmkvyofficial.org", "Enroll in skill program of choice", "Complete training and assessment", "Receive certificate and placement support"],
        "portal": "pmkvyofficial.org"
    },
    {
        "name": "Sukanya Samriddhi Yojana (SSY)",
        "track": "Girl Child",
        "description": "Small savings scheme for girl child with high interest rate (currently 8.2%), tax benefit under Section 80C.",
        "eligibility": "Girl child below 10 years of age. Parents or legal guardian can open account.",
        "documents": ["Birth certificate of girl child", "Parent/Guardian Aadhaar and PAN", "Address proof"],
        "steps": ["Visit nearest Post Office or authorized bank", "Fill SSY account opening form", "Deposit minimum Rs 250/year, maximum Rs 1.5 lakh/year", "Account matures after 21 years from opening"],
        "portal": "indiapost.gov.in"
    },
    {
        "name": "PM Vishwakarma Yojana",
        "track": "Artisan / Self-Employment",
        "description": "Support for traditional artisans and craftspeople with training, modern tools, and collateral-free loans at 5% interest.",
        "eligibility": "Artisans/craftspeople in 18 traditional trades (e.g., carpenter, blacksmith, potter, weaver, cobbler) aged 18+.",
        "documents": ["Aadhaar Card", "Aadhaar-linked mobile number", "Bank account details", "Proof of trade (self-declaration accepted)"],
        "steps": ["Register at pmvishwakarma.gov.in via CSC or self-portal", "Verify trade category", "Complete basic/advanced training", "Apply for loan and get PM Vishwakarma Certificate and ID"],
        "portal": "pmvishwakarma.gov.in"
    },
]

STATE_SCHEMES = {
    "andhra pradesh": [
        {"name": "YSR Rythu Bharosa", "track": "Farmer", "description": "Rs 13,500/year income support to cultivating farmer families.", "eligibility": "All cultivating farmer families (including tenant farmers) in Andhra Pradesh.", "documents": ["Aadhaar Card", "Pattadar Passbook / Land records", "Tenant Agreement (if applicable)", "Bank account"], "steps": ["Visit village/ward secretariat", "Submit land and bank details to the VRO", "Verification done by local official and funds credited directly"], "portal": "rythubharosa.ap.gov.in"},
        {"name": "Jagananna Amma Vodi", "track": "Education", "description": "Rs 15,000/year to BPL mothers whose children attend school (class 1–12).", "eligibility": "BPL mothers in AP with school-going children (attendance >= 75%).", "documents": ["Aadhaar Card (mother and child)", "White Ration Card (BPL)", "School enrollment and attendance record", "Bank account"], "steps": ["School headmaster verifies child's attendance", "Submit Aadhaar and Ration Card at school", "Education dept approves and credits amount to mother's bank account"], "portal": "ammavodi.ap.gov.in"},
        {"name": "YSR Aasara", "track": "Women / Self Help Groups", "description": "Zero-interest loans to women Self Help Groups (SHGs) and waiver of existing SHG loans.", "eligibility": "Women SHG members in AP.", "documents": ["SHG passbook", "Aadhaar Card", "Bank account details"], "steps": ["Apply through local DRDA/SERP office", "SHG details verified", "Zero-interest loan credited to SHG account"], "portal": "ap.gov.in"},
    ],
    "telangana": [
        {"name": "Rythu Bandhu", "track": "Farmer", "description": "Rs 10,000/acre/year investment support (Rs 5,000 per season: Kharif + Rabi) directly to land-owning farmers.", "eligibility": "All land-owning farmers in Telangana.", "documents": ["Aadhaar Card", "Pattadar Passbook (land ownership)", "Bank account details"], "steps": ["Visit MeeSeva centre with land and Aadhaar details", "Verify details and register", "Funds credited directly to bank account before each crop season"], "portal": "rythubandhu.telangana.gov.in"},
        {"name": "Dalit Bandhu", "track": "SC Welfare", "description": "Rs 10 lakh financial assistance to Dalit families for setting up self-employment enterprises.", "eligibility": "SC category beneficiaries in Telangana chosen by lottery.", "documents": ["Aadhaar Card", "Caste certificate (SC)", "BPL/income proof", "Bank account details"], "steps": ["Names selected by Gram Sabha or lottery system", "Submit documents at local SC/ST welfare office", "Amount credited to bank account in phases"], "portal": "telangana.gov.in"},
    ],
    "tamil nadu": [
        {"name": "Kalaignar Magalir Urimai Thittam", "track": "Women", "description": "Rs 1,000/month cash support to women heads of household from low-income families.", "eligibility": "Women who are heads of family and eligible under TN family database.", "documents": ["Aadhaar Card", "TN Family Card (Ration Card)", "Bank account details"], "steps": ["Verify eligibility via TN family card database", "Visit nearby Revenue/CSC office if not auto-enrolled", "Monthly payment credited to bank account"], "portal": "tnsdc.in"},
        {"name": "Chief Minister's Breakfast Scheme", "track": "Education / Child", "description": "Free breakfast for government primary school students (class 1–5).", "eligibility": "All students enrolled in Tamil Nadu government primary schools.", "documents": ["School enrollment proof"], "steps": ["Students auto-enrolled through school registration", "Breakfast provided daily at school premises"], "portal": "tn.gov.in"},
    ],
    "karnataka": [
        {"name": "Gruha Lakshmi Scheme", "track": "Women", "description": "Rs 2,000/month cash transfer to woman head of household in BPL families.", "eligibility": "Woman who is the head of the household, with APL/BPL Ration Card.", "documents": ["Aadhaar Card", "Ration Card", "Bank account (linked to Aadhaar)"], "steps": ["Apply via Seva Sindhu portal or Gram One centres", "Upload Aadhaar and Ration Card", "Approval by revenue dept", "Amount credited monthly"], "portal": "sevasindhu.karnataka.gov.in"},
        {"name": "Anna Bhagya Scheme", "track": "Food Security", "description": "10 kg free rice per month per BPL family member.", "eligibility": "BPL/AAY ration card holders in Karnataka.", "documents": ["BPL/AAY Ration Card", "Aadhaar Card"], "steps": ["Auto-benefit via ration shop with Ration Card", "Aadhaar-linked biometric authentication at Fair Price Shop"], "portal": "ahara.kar.nic.in"},
    ],
    "maharashtra": [
        {"name": "Ladki Bahin Yojana", "track": "Women", "description": "Rs 1,500/month to eligible women aged 21–65 from economically weaker sections.", "eligibility": "Women aged 21–65 with family income below Rs 2.5 lakh/year.", "documents": ["Aadhaar Card", "Age proof", "Domicile certificate", "Income certificate", "Bank account linked to Aadhaar"], "steps": ["Apply at CSC or online at ladkibahinyojana.maharashtra.gov.in", "Submit documents and bank details", "Verification and approval by Talathi", "Monthly credit to bank account"], "portal": "ladkibahinyojana.maharashtra.gov.in"},
        {"name": "Namo Shetkari Mahasanman Nidhi", "track": "Farmer", "description": "Additional Rs 6,000/year to farmers enrolled in PM-KISAN from state government.", "eligibility": "All PM-KISAN enrolled farmers in Maharashtra.", "documents": ["Aadhaar Card", "PM-KISAN registration", "Land records", "Bank account"], "steps": ["Auto-benefit if enrolled in PM-KISAN", "Verify details at agricultural department office", "Amount credited twice yearly"], "portal": "agri.maharashtra.gov.in"},
    ],
    "gujarat": [
        {"name": "Mukhyamantri Mahila Utkarsh Yojana", "track": "Women / SHG", "description": "Zero-interest loan of Rs 1 lakh to women Self Help Groups.", "eligibility": "Women SHG members in Gujarat.", "documents": ["SHG registration certificate", "Aadhaar Card of members", "Bank account details"], "steps": ["Apply via district cooperative bank or NABARD", "SHG verification done", "Zero-interest loan credited"], "portal": "gujarat.gov.in"},
        {"name": "Kisan Suryoday Yojana", "track": "Farmer / Energy", "description": "3-phase power supply during daytime (5AM–9PM) for agricultural use.", "eligibility": "Farmers with agricultural connections in Gujarat.", "documents": ["Electricity connection ID", "Aadhaar Card", "Land records"], "steps": ["Contact local DISCOM (DGVCL/MGVCL/PGVCL/UGVCL)", "Apply for daytime power slot", "Shift happens as per infrastructure upgrade schedule"], "portal": "guvnl.in"},
    ],
    "rajasthan": [
        {"name": "Indira Gandhi Shahari Rozgar Guarantee Yojana", "track": "Employment (Urban)", "description": "100 days of guaranteed employment per year to urban households in Rajasthan.", "eligibility": "Urban residents of Rajasthan above 18 years willing to do unskilled work.", "documents": ["Aadhaar Card", "Rajasthan domicile proof", "Urban residence proof"], "steps": ["Register at nearest Urban Local Body (ULB)/Ward office", "Submit application for Job Card", "Demand work and get employment within 15 days"], "portal": "urban.rajasthan.gov.in"},
        {"name": "Mukhyamantri Chiranjeevi Swasthya Bima Yojana", "track": "Health", "description": "Free health insurance of Rs 25 lakh per year for all families of Rajasthan (cashless treatment).", "eligibility": "All families of Rajasthan; BPL and NFSA families get free coverage.", "documents": ["Jan Aadhaar Card (Rajasthan family ID)", "Aadhaar Card"], "steps": ["Enroll via chiranjeevi.rajasthan.gov.in or at government hospital/CSC", "Get enrolled using Jan Aadhaar number", "Avail cashless treatment at empanelled hospitals"], "portal": "chiranjeevi.rajasthan.gov.in"},
    ],
    "madhya pradesh": [
        {"name": "Ladli Laxmi Yojana", "track": "Girl Child", "description": "Rs 1.43 lakh in installments over girl's life milestones (education, marriage) to promote girl child welfare.", "eligibility": "Girl children born in Madhya Pradesh after Jan 1, 2006 (family income limit applies).", "documents": ["Birth Certificate of girl", "Aadhaar Card of parents", "BPL/income proof", "Bank account of girl (when older)"], "steps": ["Apply at Anganwadi Centre or online at ladlilaxmi.mp.gov.in", "Submit documents within 1 year of birth", "Benefits released in 6 installments linked to school milestones"], "portal": "ladlilaxmi.mp.gov.in"},
    ],
    "uttar pradesh": [
        {"name": "Mukhyamantri Kisan Evam Sarvhit Bima Yojana", "track": "Farmer / Insurance", "description": "Accident insurance of Rs 5 lakh for farmers and their family members in UP.", "eligibility": "Farmers aged 18–70 from families with income below Rs 75,000/year.", "documents": ["Aadhaar Card", "Kisan Dhaara (Khasra/Khatauni)", "Income certificate", "Bank account details"], "steps": ["Apply at local agriculture department office", "Submit income and land proofs", "Insurance coverage activated after verification"], "portal": "agriculture.up.gov.in"},
        {"name": "UP Mukhyamantri Abhyudaya Yojana", "track": "Education", "description": "Free coaching for competitive exams (UPSC, JEE, NEET, NDA, CDS, UPPSC) for underprivileged students.", "eligibility": "Students in Uttar Pradesh from economically weaker sections aspiring for competitive exams.", "documents": ["Aadhaar Card", "Domicile certificate", "Income certificate", "Exam enrollment proof"], "steps": ["Register at abhyuday.up.gov.in", "Select exam category", "Attend free coaching at designated centres in district"], "portal": "abhyuday.up.gov.in"},
    ],
    "west bengal": [
        {"name": "Lakshmir Bhandar", "track": "Women", "description": "Monthly stipend of Rs 1,000 (General) and Rs 1,200 (SC/ST) to women heads of household.", "eligibility": "Women aged 25–60 who are heads of household in West Bengal.", "documents": ["Aadhaar Card", "Voter ID", "Bank account linked to Aadhaar"], "steps": ["Apply via Duare Sarkar camps or local Block Development Office", "Submit Aadhaar and bank details", "Monthly credit to bank account"], "portal": "wb.gov.in"},
        {"name": "Krishak Bandhu", "track": "Farmer", "description": "Rs 10,000/year (Rs 5,000 per season) investment support to all land-owning farmers in WB, plus life insurance.", "eligibility": "Land-owning farmers (minimum 1 bigha) in West Bengal.", "documents": ["Aadhaar Card", "Land records (Khatian)", "Bank account details"], "steps": ["Verify land record at local BDO office", "Register with agriculture department or via WB portal", "Funds credited per crop season"], "portal": "krishakbandhu.net"},
    ],
    "bihar": [
        {"name": "Mukhyamantri Kanya Vivah Yojana", "track": "Women / Girl Child", "description": "Rs 5,000 incentive at time of marriage to girls from BPL families to prevent child marriage.", "eligibility": "Girls aged 18+ at time of marriage from BPL families in Bihar.", "documents": ["Age proof of bride (18+)", "BPL Ration Card", "Aadhaar Cards of bride and groom", "Marriage certificate"], "steps": ["Apply at Block Development Office after marriage", "Submit marriage certificate and family income proof", "Amount credited to bride's bank account"], "portal": "socialwelfare.bih.nic.in"},
    ],
    "punjab": [
        {"name": "Aam Aadmi Clinic", "track": "Health", "description": "Free OPD services, diagnostics, and medicines at government clinics across Punjab.", "eligibility": "All Punjab residents, no income criteria.", "documents": ["Aadhaar Card (for records)"], "steps": ["Visit nearest Aam Aadmi Clinic", "Register with Aadhaar", "Avail free consultation, tests, and medicines"], "portal": "health.punjab.gov.in"},
    ],
    "kerala": [
        {"name": "Kerala Housing Board Schemes", "track": "Housing", "description": "Subsidized housing loans for EWS/LIG families in Kerala.", "eligibility": "EWS/LIG income groups in Kerala.", "documents": ["Aadhaar Card", "Income certificate", "Land documents", "Bank account details"], "steps": ["Apply at Kerala Housing Board District Office", "Submit income and land documents", "Verification and sanctioning of subsidy/loan"], "portal": "kerala.gov.in"},
    ],
    "himachal pradesh": [
        {"name": "Sahara Yojana (HP)", "track": "Health", "description": "Rs 3,000/month financial support to seriously ill patients with chronic diseases in HP.", "eligibility": "HP residents with serious diseases like hemophilia, Parkinson's, cancer, muscular dystrophy.", "documents": ["Aadhaar Card", "HP domicile certificate", "Medical certificate from government hospital", "BPL card or income proof", "Bank account"], "steps": ["Apply at district hospital social welfare desk", "Submit medical and income documents", "Verification and monthly payment credited"], "portal": "sahara.hp.gov.in"},
    ],
    "jharkhand": [
        {"name": "Savitribai Phule Kishori Samridhi Yojana", "track": "Girl Child / Education", "description": "Incentive of Rs 40,000 over 6 installments to girls (class 8–12) and Rs 20,000 at age 18 for post-secondary goals.", "eligibility": "Girls from SECC-listed families in Jharkhand enrolled in schools.", "documents": ["Aadhaar Card", "SECC proof", "School enrollment and marksheets", "Bank account"], "steps": ["Apply at Block office or District Social Welfare office", "Installments released per class passed and on completing class 12", "Final installment at 18+ for marriage/higher education"], "portal": "jharkhand.gov.in"},
    ],
    "odisha": [
        {"name": "KALIA (Krushak Assistance for Livelihood and Income Augmentation)", "track": "Farmer", "description": "Rs 10,000/year financial assistance to small and marginal farmers in Odisha (Rs 5,000 per season).", "eligibility": "Small/marginal farmers and landless agricultural labourers in Odisha.", "documents": ["Aadhaar Card", "Land records (for farmers)", "Bank account details"], "steps": ["Verify eligibility at kalia.odisha.gov.in", "Contact nearest CSC or Gram Panchayat if not listed", "Funds credited per season"], "portal": "kalia.odisha.gov.in"},
    ],
    "assam": [
        {"name": "Orunodoi Scheme", "track": "Women", "description": "Rs 1,250/month to women members of vulnerable families in Assam.", "eligibility": "Women from socially/economically disadvantaged families in Assam.", "documents": ["Aadhaar Card", "Assam resident proof", "Bank account linked to Aadhaar"], "steps": ["Apply at DC/SDO office or through GP", "Submit Aadhaar and family details", "Monthly credit to bank account"], "portal": "assam.gov.in"},
    ],
    "chhattisgarh": [
        {"name": "Rajiv Gandhi Kisan Nyay Yojana", "track": "Farmer", "description": "Rs 9,000/year input assistance per acre to paddy and maize farmers in Chhattisgarh.", "eligibility": "All registered paddy/maize farmers in Chhattisgarh.", "documents": ["Aadhaar Card", "Land records", "Crop sowing certificate", "Bank account details"], "steps": ["Register at local Cooperative Society or agriculture dept", "Submit crop sowing records", "Three installments credited per year"], "portal": "agri.cgstate.gov.in"},
    ],
    "goa": [
        {"name": "Dayanand Sahakari Bank Housing Loan Subsidy", "track": "Housing", "description": "Subsidized housing loans for EWS/LIG families in Goa.", "eligibility": "EWS/LIG residents of Goa.", "documents": ["Aadhaar Card", "Goa domicile certificate", "Income proof", "Property documents"], "steps": ["Apply at Housing Board of Goa", "Submit income and property documents", "Subsidy sanctioned as per income slab"], "portal": "goahousingboard.gov.in"},
    ],
}

# ─────────────────────────────────────────────────────────────────────────────
# Tools
# ─────────────────────────────────────────────────────────────────────────────

@mcp.tool()
def get_state_schemes(state_name: str) -> str:
    """Returns a list of welfare schemes available for a given Indian state.

    Args:
        state_name: The name of the Indian state (e.g. 'Andhra Pradesh', 'Maharashtra', 'Uttar Pradesh').
    """
    key = state_name.lower().strip()
    schemes = STATE_SCHEMES.get(key)

    if not schemes:
        # Fuzzy search
        for state_key in STATE_SCHEMES:
            if state_key in key or key in state_key:
                schemes = STATE_SCHEMES[state_key]
                break

    lines = [f"📋 CENTRAL GOVERNMENT SCHEMES (Available in all states):"]
    for i, s in enumerate(CENTRAL_SCHEMES, 1):
        lines.append(f"  {i}. {s['name']} [{s['track']}]")

    if schemes:
        lines.append(f"\n🏛️ STATE-SPECIFIC SCHEMES for {state_name.title()}:")
        for i, s in enumerate(schemes, 1):
            lines.append(f"  {i}. {s['name']} [{s['track']}] — {s['description']}")
    else:
        lines.append(
            f"\n⚠️ No specific state schemes found for '{state_name}'. "
            "Central schemes listed above are available. "
            "Supported states include: Andhra Pradesh, Telangana, Tamil Nadu, Karnataka, Maharashtra, "
            "Gujarat, Rajasthan, Madhya Pradesh, Uttar Pradesh, West Bengal, Bihar, Punjab, "
            "Kerala, Himachal Pradesh, Jharkhand, Odisha, Assam, Chhattisgarh, Goa."
        )

    return "\n".join(lines)


@mcp.tool()
def check_land_holding_eligibility(land_holding_acres: float) -> str:
    """Verifies eligibility for farmer-specific schemes based on land holding size.

    Args:
        land_holding_acres: The size of land holding in acres (1 hectare = 2.47 acres).
    """
    if land_holding_acres <= 0:
        return "Invalid land holding size. Must be greater than 0 acres."

    if land_holding_acres <= 2.5:
        category = "Marginal Farmer (< 1 hectare / 2.5 acres)"
        eligible = ["PM-KISAN", "PM-KMY (pension scheme)", "PMJDY", "Rythu Bandhu (Telangana)", "YSR Rythu Bharosa (AP)", "KALIA (Odisha)", "Rythu Bandhu / state equivalent"]
    elif land_holding_acres <= 5.0:
        category = "Small Farmer (1–2 hectares / 2.5–5 acres)"
        eligible = ["PM-KISAN", "PM-KMY (pension scheme)", "KALIA (Odisha)", "Rythu Bandhu (Telangana)", "YSR Rythu Bharosa (AP)"]
    else:
        category = "Large/Semi-Medium Farmer (> 2 hectares / 5 acres)"
        eligible = ["PM-KISAN (eligible if land is cultivable)", "Rajiv Gandhi Kisan Nyay (CG)", "Namo Shetkari Mahasanman (Maharashtra)"]

    return (
        f"Land Holding: {land_holding_acres} acres\n"
        f"Classification: {category}\n"
        f"Eligible Farmer Schemes: {', '.join(eligible)}"
    )


@mcp.tool()
def search_scheme_details(scheme_name: str) -> str:
    """Returns description, eligibility, required documents, and application steps for any scheme.

    Args:
        scheme_name: The name or keyword of the scheme (e.g. 'PM-KISAN', 'Ladki Bahin', 'Ayushman', 'KALIA').
    """
    query = scheme_name.lower().strip()
    all_schemes = list(CENTRAL_SCHEMES)
    for state_list in STATE_SCHEMES.values():
        all_schemes.extend(state_list)

    matched = None
    for scheme in all_schemes:
        if query in scheme["name"].lower() or scheme["name"].lower() in query:
            matched = scheme
            break

    if not matched:
        # keyword-level search
        for scheme in all_schemes:
            combined = (scheme["name"] + " " + scheme.get("description", "")).lower()
            if any(word in combined for word in query.split()):
                matched = scheme
                break

    if not matched:
        names = sorted(set(s["name"] for s in all_schemes))
        return (
            f"Scheme '{scheme_name}' not found.\n"
            f"Try one of these: {', '.join(names[:20])}{'...' if len(names) > 20 else ''}"
        )

    docs = "\n  • ".join(matched["documents"])
    steps = "\n".join([f"  {i+1}. {s}" for i, s in enumerate(matched["steps"])])

    return (
        f"{'='*60}\n"
        f"📌 {matched['name']}\n"
        f"Track: {matched['track']}\n"
        f"{'='*60}\n\n"
        f"Description:\n  {matched['description']}\n\n"
        f"Eligibility:\n  {matched['eligibility']}\n\n"
        f"Required Documents:\n  • {docs}\n\n"
        f"Application Steps:\n{steps}\n\n"
        f"Portal: {matched.get('portal', 'N/A')}"
    )


if __name__ == "__main__":
    mcp.run()
