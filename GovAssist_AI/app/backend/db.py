import os
import sqlite3
import json

DB_PATH = os.path.join(os.path.dirname(__file__), '../database/govassist.db')

REAL_SCHEMES_WITH_RULES = [
    {
        "id": 1, "name_en": "PM-Kisan Samman Nidhi",
        "category": "Farmer", "level": "Central", "state": "All India",
        "benefit": "₹6,000 / Year", "official_url": "https://pmkisan.gov.in/",
        "rules": {"occupation": ["Farmer", "Agriculture"], "max_income": 1000000, "min_age": 18, "land_required": True},
        "documents": ["Aadhaar Card", "Land Patta / Chitta", "Bank Passbook Copy", "Passport Size Photo"]
    },
    # --- 6. ADDITIONAL VERIFIED SCHEMES (IDs 81 - 85) ---
    {
        "id": 81, "name_en": "Nanilam Magalir Nila Udami Thittam (TAHDCO)",
        "category": "Women / Land Welfare", "level": "State", "state": "Tamil Nadu",
        "benefit": "Up to ₹5 Lakh Subsidy + Stamp Duty & Registration Exemption", "official_url": "https://tahdco.com/",
        "rules": {"gender": ["Female"], "min_age": 18, "max_age": 55, "max_income": 300000},
        "documents": ["Community Certificate", "Income Certificate", "Land / Registration Documents", "Bank Passbook Copy"]
    },
    {
        "id": 82, "name_en": "TAHDCO Agriculture Empowerment Scheme",
        "category": "Farmer / Agriculture", "level": "State", "state": "Tamil Nadu",
        "benefit": "90% Government Subsidy for Agricultural Land & Irrigation", "official_url": "https://tahdco.com/",
        "rules": {"occupation": ["Farmer", "Agriculture"], "min_age": 18, "max_age": 55, "max_income": 300000, "land_required": True},
        "documents": ["Community Certificate", "Income Certificate", "Patta, Chitta, Adangal & FMB", "Bank Passbook Copy"]
    },
    {
        "id": 83, "name_en": "TNCWWB Children Education Assistance",
        "category": "Education / Child", "level": "State", "state": "Tamil Nadu",
        "benefit": "Annual Education Assistance for Children of Registered Workers", "official_url": "https://tahdco.com/",
        "rules": {"occupation": ["Student"], "min_age": 6, "max_age": 25},
        "documents": ["Worker Parent Registration Proof", "School / College Bonafide Certificate", "Bank Account Details"]
    },
    {
        "id": 84, "name_en": "National Career Service (NCS) Employment Support",
        "category": "Employment / Youth", "level": "Central", "state": "All India",
        "benefit": "Career Counselling, Job Matching & Skill Guidance Portal", "official_url": "https://www.india.gov.in/my-government/schemes",
        "rules": {"occupation": ["Unemployed", "Student"], "min_age": 15, "max_age": 45},
        "documents": ["Educational Qualification Details", "Resume / Skill Profile", "Mobile Number & Email"]
    },
    {
        "id": 85, "name_en": "eSanjeevani National Telemedicine Service",
        "category": "Healthcare", "level": "Central", "state": "All India",
        "benefit": "Free Online Doctor Consultation & E-Prescription", "official_url": "https://www.india.gov.in/my-government/schemes",
        "rules": {"min_age": 1},
        "documents": ["Patient Registration Details", "Mobile Number", "Previous Medical Reports (If Any)"]
    },
    {
        "id": 2, "name_en": "Pudhumai Penn Scheme",
        "category": "Education / Women", "level": "State", "state": "Tamil Nadu",
        "benefit": "₹1,000 / Month", "official_url": "https://penkalvi.tn.gov.in/",
        "rules": {"occupation": ["Student"], "gender": ["Female"], "min_age": 15, "max_age": 25},
        "documents": ["Aadhaar Card", "School Transfer Certificate (TC)", "College Bonafide Certificate", "Bank Account Details"]
    },
    {
        "id": 3, "name_en": "Kalaignar Magalir Urimai Thogai",
        "category": "Social Welfare", "level": "State", "state": "Tamil Nadu",
        "benefit": "₹1,000 / Month", "official_url": "https://tn.gov.in/",
        "rules": {"gender": ["Female"], "min_age": 21, "max_income": 250000},
        "documents": ["Smart Ration Card", "Aadhaar Card", "Income Certificate", "Electricity Bill / Address Proof"]
    },
    {
        "id": 4, "name_en": "Naan Mudhalvan Skill Scheme",
        "category": "Youth & Skill", "level": "State", "state": "Tamil Nadu",
        "benefit": "Free AI & Tech Training", "official_url": "https://www.naanmudhalvan.tn.gov.in/",
        "rules": {"occupation": ["Student"], "min_age": 17, "max_age": 28},
        "documents": ["College Student ID", "Aadhaar Card", "Educational Marksheet"]
    },
    {
        "id": 5, "name_en": "Ayushman Bharat PM-JAY",
        "category": "Healthcare", "level": "Central", "state": "All India",
        "benefit": "₹5 Lakh Health Cover", "official_url": "https://pmjay.gov.in/",
        "rules": {"max_income": 300000},
        "documents": ["Aadhaar Card", "Ration Card", "Income Certificate"]
    },
    {
        "id": 6, "name_en": "Pradhan Mantri Awas Yojana (PMAY)",
        "category": "Housing", "level": "Central", "state": "All India",
        "benefit": "Up to ₹1.5 Lakh Subsidy", "official_url": "https://pmaymis.gov.in/",
        "rules": {"max_income": 600000},
        "documents": ["Aadhaar Card", "Bank Account Details", "Income Certificate", "Property Document"]
    },
    {
        "id": 7, "name_en": "Tamil Nadu Old Age Pension Scheme (OAP)",
        "category": "Senior Citizen", "level": "State", "state": "Tamil Nadu",
        "benefit": "₹1,200 / Month", "official_url": "https://tn.gov.in/",
        "rules": {"min_age": 60, "max_income": 100000},
        "documents": ["Age Proof (Aadhaar / Voter ID)", "Income Certificate", "Destitute Certificate", "Bank Passbook"]
    },
    {
        "id": 8, "name_en": "Chief Minister's Comprehensive Health Insurance Scheme",
        "category": "Healthcare", "level": "State", "state": "Tamil Nadu",
        "benefit": "₹5 Lakh Medical Coverage", "official_url": "https://www.cmchistn.com/",
        "rules": {"max_income": 120000},
        "documents": ["Smart Ration Card", "Income Certificate", "Aadhaar Card"]
    },
    {
        "id": 9, "name_en": "Pradhan Mantri Matru Vandana Yojana",
        "category": "Maternity / Women", "level": "Central", "state": "All India",
        "benefit": "₹5,000 Cash Support", "official_url": "https://wcd.nic.in/pmmvy",
        "rules": {"gender": ["Female"], "min_age": 19, "max_income": 800000},
        "documents": ["Mother & Child Protection Card", "Aadhaar Card", "Bank Passbook"]
    },
    {
        "id": 10, "name_en": "National Scholarship Portal (NSP)",
        "category": "Education", "level": "Central", "state": "All India",
        "benefit": "Tuition Fee & Maintenance", "official_url": "https://scholarships.gov.in/",
        "rules": {"occupation": ["Student"], "max_income": 250000},
        "documents": ["Aadhaar Card", "Previous Year Marksheet", "Income Certificate", "Bonafide Certificate"]
    },
    {
        "id": 11, "name_en": "Tamizh Pudhalvan Scheme",
        "category": "Education / Youth", "level": "State", "state": "Tamil Nadu",
        "benefit": "₹1,000 / Month", "official_url": "https://umis.tn.gov.in/",
        "rules": {"occupation": ["Student"], "gender": ["Male"], "min_age": 16, "max_age": 26},
        "documents": ["Aadhaar Card", "School Transfer Certificate (TC)", "College Bonafide Certificate", "Bank Account Details"]
    },
    {
        "id": 12, "name_en": "Dr. Muthulakshmi Reddy Maternity Benefit Scheme",
        "category": "Maternity / Healthcare", "level": "State", "state": "Tamil Nadu",
        "benefit": "₹18,000 Financial & Nutrition Support", "official_url": "https://picme.tn.gov.in/",
        "rules": {"gender": ["Female"], "min_age": 19, "max_age": 45},
        "documents": ["PICME ID / Pregnancy Card", "Aadhaar Card", "Bank Passbook Copy", "Ration Card"]
    },
    {
        "id": 13, "name_en": "Anbu Karangal Scheme",
        "category": "Child Welfare", "level": "State", "state": "Tamil Nadu",
        "benefit": "₹2,000 / Month", "official_url": "https://tn.gov.in/",
        "rules": {"max_age": 18},
        "documents": ["Birth / Age Proof", "Guardian / Care Details", "Bank Account Details"]
    },
    {
        "id": 14, "name_en": "New Entrepreneur-cum-Enterprise Development Scheme (NEEDS)",
        "category": "Entrepreneurship", "level": "State", "state": "Tamil Nadu",
        "benefit": "Up to 25% Capital Subsidy", "official_url": "https://msme.tn.gov.in/",
        "rules": {"occupation": ["Business Owner"], "min_age": 21},
        "documents": ["Educational Qualification Proof", "Project Report", "Aadhaar Card", "Bank Account Details"]
    },
    {
        "id": 15, "name_en": "Unemployed Youth Employment Generation Programme (UYEGP)",
        "category": "Employment / Business", "level": "State", "state": "Tamil Nadu",
        "benefit": "Up to 25% Subsidy on Project Cost", "official_url": "https://msme.tn.gov.in/",
        "rules": {"occupation": ["Unemployed", "Business Owner"], "min_age": 18, "max_income": 792000},
        "documents": ["Aadhaar Card", "Income Certificate", "Transfer Certificate (TC)", "Project Profile"]
    },
    {
        "id": 16, "name_en": "Moovalur Ramamirtham Ammaiyar Ninaivu Marriage Assistance Scheme",
        "category": "Social Welfare / Women", "level": "State", "state": "Tamil Nadu",
        "benefit": "₹25,000 Cash + 8g Gold Coin", "official_url": "https://www.myscheme.gov.in/schemes/mranmas1",
        "rules": {"gender": ["Female"], "min_age": 18, "max_income": 72000},
        "documents": ["Aadhaar Card", "10th Marksheet / TC", "Income Certificate", "Bank Passbook Copy"]
    },
    {
        "id": 17, "name_en": "Differently Abled Personal Assistance Allowance",
        "category": "Differently Abled Welfare", "level": "State", "state": "Tamil Nadu",
        "benefit": "₹1,000 / Month", "official_url": "https://www.myscheme.gov.in/search/state/Tamil%20Nadu",
        "rules": {"min_age": 18},
        "documents": ["UDID / Disability Certificate", "Aadhaar Card", "Bank Passbook Copy"]
    },
    {
        "id": 18, "name_en": "Vetri Payanam (Free Bus Travel for Women)",
        "category": "Transport / Women", "level": "State", "state": "Tamil Nadu",
        "benefit": "Free Town Bus Travel", "official_url": "https://tn.gov.in/",
        "rules": {"gender": ["Female"]},
        "documents": ["Aadhaar Card", "Smart Ration Card"]
    },
    {
        "id": 19, "name_en": "PM Surya Ghar: Muft Bijli Yojana",
        "category": "Energy / Housing", "level": "Central", "state": "All India",
        "benefit": "Up to ₹78,000 Rooftop Solar Subsidy", "official_url": "https://pmsuryaghar.gov.in/",
        "rules": {"min_age": 18},
        "documents": ["Electricity Bill", "Aadhaar Card", "Bank Passbook Copy", "Roof Ownership Proof"]
    },
    {
        "id": 20, "name_en": "PM Vishwakarma Scheme",
        "category": "Artisan & Skill", "level": "Central", "state": "All India",
        "benefit": "₹15,000 Toolkit + Collateral-Free Loan", "official_url": "https://pmvishwakarma.gov.in/",
        "rules": {"occupation": ["Daily Wage Worker", "Business Owner"], "min_age": 18},
        "documents": ["Aadhaar Card", "Bank Passbook Copy", "Trade / Artisan Proof"]
    },
    {
        "id": 21, "name_en": "PM SVANidhi (Street Vendor Micro Credit)",
        "category": "Livelihood / Business", "level": "Central", "state": "All India",
        "benefit": "Working Capital Loan up to ₹50,000", "official_url": "https://pmsvanidhi.mohua.gov.in/",
        "rules": {"occupation": ["Business Owner", "Daily Wage Worker"], "min_age": 18},
        "documents": ["Aadhaar Card", "Vendor Certificate / LoR", "Bank Account Details"]
    },
    {
        "id": 22, "name_en": "Pradhan Mantri Mudra Yojana (PMMY)",
        "category": "Business & MSME", "level": "Central", "state": "All India",
        "benefit": "Micro Enterprise Loan up to ₹20 Lakh", "official_url": "https://financialservices.gov.in/pradhan-mantri-mudra-yojana-pmmy",
        "rules": {"occupation": ["Business Owner"], "min_age": 18},
        "documents": ["Aadhaar Card", "Business Address Proof", "Bank Statement / Passbook", "Passport Size Photo"]
    },
    {
        "id": 23, "name_en": "Atal Pension Yojana (APY)",
        "category": "Pension & Savings", "level": "Central", "state": "All India",
        "benefit": "₹1,000 to ₹5,000 Monthly Pension at 60", "official_url": "https://www.myscheme.gov.in/",
        "rules": {"min_age": 18, "max_age": 40},
        "documents": ["Aadhaar Card", "Savings Bank Account", "Active Mobile Number"]
    },
    {
        "id": 24, "name_en": "Pradhan Mantri Jeevan Jyoti Bima Yojana (PMJJBY)",
        "category": "Insurance", "level": "Central", "state": "All India",
        "benefit": "₹2 Lakh Life Insurance Cover", "official_url": "https://financialservices.gov.in/",
        "rules": {"min_age": 18, "max_age": 50},
        "documents": ["Aadhaar Card", "Bank Account Auto-Debit Consent"]
    },
    {
        "id": 25, "name_en": "Pradhan Mantri Suraksha Bima Yojana (PMSBY)",
        "category": "Accident Insurance", "level": "Central", "state": "All India",
        "benefit": "₹2 Lakh Accidental Cover", "official_url": "https://financialservices.gov.in/",
        "rules": {"min_age": 18, "max_age": 70},
        "documents": ["Aadhaar Card", "Bank Passbook Copy"]
    },
    {
        "id": 26, "name_en": "Mahila Samman Savings Certificate (MSSC)",
        "category": "Women Savings", "level": "Central", "state": "All India",
        "benefit": "7.5% Interest Savings Scheme", "official_url": "https://www.indiapost.gov.in/",
        "rules": {"gender": ["Female"]},
        "documents": ["Aadhaar Card", "Passport Size Photo", "KYC Application Form"]
    },
    {
        "id": 27, "name_en": "PM Shram Yogi Maan-dhan (PM-SYM)",
        "category": "Unorganised Worker Pension", "level": "Central", "state": "All India",
        "benefit": "₹3,000 / Month Pension after 60", "official_url": "https://maandhan.in/",
        "rules": {"occupation": ["Daily Wage Worker"], "min_age": 18, "max_age": 40, "max_income": 180000},
        "documents": ["Aadhaar Card", "Savings / Jan Dhan Bank Account", "Mobile Number"]
    },
    {
        "id": 28, "name_en": "PM Kisan Maan Dhan Yojana (PM-KMY)",
        "category": "Farmer Pension", "level": "Central", "state": "All India",
        "benefit": "₹3,000 / Month Pension after 60", "official_url": "https://pmkmy.gov.in/",
        "rules": {"occupation": ["Farmer", "Agriculture"], "min_age": 18, "max_age": 40, "land_required": True},
        "documents": ["Aadhaar Card", "Land Patta / Khasra / Khatauni", "Bank Passbook Copy"]
    },
    {
        "id": 29, "name_en": "Pradhan Mantri Fasal Bima Yojana (PMFBY)",
        "category": "Crop Insurance", "level": "Central", "state": "All India",
        "benefit": "Crop Loss Insurance Coverage", "official_url": "https://pmfby.gov.in/",
        "rules": {"occupation": ["Farmer", "Agriculture"], "min_age": 18, "land_required": True},
        "documents": ["Aadhaar Card", "Land Records / Sowing Certificate", "Bank Passbook Copy"]
    },
    {
        "id": 30, "name_en": "PM-Vidyalaxmi Education Loan Support",
        "category": "Higher Education", "level": "Central", "state": "All India",
        "benefit": "Collateral-Free Education Loan & Interest Support", "official_url": "https://pmvidyalaxmi.co.in/",
        "rules": {"occupation": ["Student"], "min_age": 17, "max_age": 30},
        "documents": ["Admission Letter", "Aadhaar Card", "Income Certificate", "Academic Marksheets"]
    },
    # --- 1. CHILD & EDUCATION / YOUTH (IDs 31 - 40) ---
    {
        "id": 31, "name_en": "Sukanya Samriddhi Yojana (SSY)",
        "category": "Child Welfare / Women", "level": "Central", "state": "All India",
        "benefit": "Girl Child Savings Account (8.2% p.a. Tax-Free Interest)", "official_url": "https://www.indiapost.gov.in/",
        "rules": {"gender": ["Female"], "max_age": 10},
        "documents": ["Girl Child Birth Certificate", "Parent / Guardian ID Proof", "Address Proof", "Account Opening Form"]
    },
    {
        "id": 32, "name_en": "PM CARES for Children Scheme",
        "category": "Child Welfare / Education", "level": "Central", "state": "All India",
        "benefit": "₹10 Lakh Corpus at Age 23 + School Scholarship & ₹5 Lakh Health Cover", "official_url": "https://pmcaresforchildren.in/",
        "rules": {"max_age": 18},
        "documents": ["Child Age / Birth Proof", "Guardian / District Care Verification", "School / College Enrollment Proof", "Bank Account Details"]
    },
    {
        "id": 33, "name_en": "PM POSHAN (Mid-Day Meal Scheme)",
        "category": "Child Welfare / Education", "level": "Central", "state": "All India",
        "benefit": "Free Nutritious Cooked Meals for School Children", "official_url": "https://pmposhan.education.gov.in/",
        "rules": {"occupation": ["Student"], "min_age": 5, "max_age": 16},
        "documents": ["School Enrollment Record", "Student ID / Attendance Record", "Aadhaar Card"]
    },
    {
        "id": 34, "name_en": "Pradhan Mantri Kaushal Vikas Yojana (PMKVY)",
        "category": "Education / Youth Skill", "level": "Central", "state": "All India",
        "benefit": "Free Industry Skill Training & Certification", "official_url": "https://www.skillindiadigital.gov.in/",
        "rules": {"occupation": ["Student", "Unemployed"], "min_age": 15, "max_age": 45},
        "documents": ["Aadhaar Card", "Educational Qualification Proof", "Passport Size Photo", "Bank Account Details"]
    },
    {
        "id": 35, "name_en": "Deen Dayal Upadhyaya Grameen Kaushalya Yojana (DDU-GKY)",
        "category": "Education / Youth Skill", "level": "Central", "state": "All India",
        "benefit": "Rural Youth Skill Training & Placement Support", "official_url": "https://ddugky.info/",
        "rules": {"occupation": ["Unemployed", "Student"], "min_age": 15, "max_age": 35, "max_income": 250000},
        "documents": ["Age / Birth Proof", "Aadhaar Card", "Income / Rural Household Proof", "Bank Passbook Copy"]
    },
    {
        "id": 36, "name_en": "Post-Matric Scholarship for SC/ST/OBC Students (NSP)",
        "category": "Education / Scholarship", "level": "Central", "state": "All India",
        "benefit": "Academic & Maintenance Scholarship for Higher Studies", "official_url": "https://scholarships.gov.in/",
        "rules": {"occupation": ["Student"], "min_age": 16, "max_income": 250000},
        "documents": ["Aadhaar Card", "Community Certificate", "Income Certificate", "Previous Marksheet & Bonafide"]
    },
    {
        "id": 37, "name_en": "Pre-Matric Scholarship for Students (NSP)",
        "category": "Education / Child", "level": "Central", "state": "All India",
        "benefit": "School Tuition & Maintenance Scholarship Support", "official_url": "https://scholarships.gov.in/",
        "rules": {"occupation": ["Student"], "min_age": 8, "max_age": 18, "max_income": 250000},
        "documents": ["Aadhaar Card", "School Bonafide / Enrollment Proof", "Income Certificate", "Bank Account Details"]
    },
    {
        "id": 38, "name_en": "Chief Minister's Research Grant / Higher Education Support (TN)",
        "category": "Education / Youth", "level": "State", "state": "Tamil Nadu",
        "benefit": "Higher Education & Research Assistance", "official_url": "https://tn.gov.in/",
        "rules": {"occupation": ["Student"], "min_age": 18, "max_age": 32},
        "documents": ["College / University ID", "Academic Marksheets", "Aadhaar Card", "Bank Passbook Copy"]
    },
    {
        "id": 39, "name_en": "TN Free Bus Pass for School & College Students",
        "category": "Education / Youth", "level": "State", "state": "Tamil Nadu",
        "benefit": "Free Student Commute Pass to Educational Institutions", "official_url": "https://tn.gov.in/",
        "rules": {"occupation": ["Student"], "min_age": 6, "max_age": 26},
        "documents": ["School / College Bonafide Certificate", "Aadhaar Card", "Passport Size Photo"]
    },
    {
        "id": 40, "name_en": "Integrated Child Development Services (ICDS / Anganwadi)",
        "category": "Child Welfare / Women", "level": "Central", "state": "All India",
        "benefit": "Supplementary Nutrition, Pre-School & Health Care", "official_url": "https://www.myscheme.gov.in/",
        "rules": {"max_age": 6},
        "documents": ["Child Birth Certificate", "Mother / Guardian ID Proof", "Anganwadi Registration Record"]
    },
    # --- 2. ARTISANS, HANDICRAFTS & LIVELIHOOD / BUSINESS (IDs 41 - 50) ---
    {
        "id": 41, "name_en": "Prime Minister's Employment Generation Programme (PMEGP)",
        "category": "Business / Handicraft", "level": "Central", "state": "All India",
        "benefit": "15% to 35% Margin Money Subsidy for Micro Enterprises", "official_url": "https://www.kviconline.gov.in/pmegpeportal/",
        "rules": {"occupation": ["Business Owner", "Unemployed"], "min_age": 18},
        "documents": ["Aadhaar Card", "Project Report", "Educational / Skill Proof", "Bank Account Details"]
    },
    {
        "id": 42, "name_en": "Stand-Up India Scheme",
        "category": "Business / Women", "level": "Central", "state": "All India",
        "benefit": "Bank Loan ₹10 Lakh to ₹1 Crore for Greenfield Enterprises", "official_url": "https://www.standupmitra.in/",
        "rules": {"occupation": ["Business Owner"], "min_age": 18},
        "documents": ["Aadhaar Card", "Business Plan / Project Profile", "Address Proof", "Bank Account / Credit Record"]
    },
    {
        "id": 43, "name_en": "Tamil Nadu Handicrafts & Artisan Welfare Board Assistance",
        "category": "Artisan & Handicraft", "level": "State", "state": "Tamil Nadu",
        "benefit": "Artisan Identity Card, Tool Support & Welfare Aid", "official_url": "https://www.myscheme.gov.in/search/state/Tamil%20Nadu",
        "rules": {"occupation": ["Business Owner", "Daily Wage Worker"], "min_age": 18},
        "documents": ["Handicraft / Artisan Work Proof", "Aadhaar Card", "Passport Size Photo", "Bank Passbook Copy"]
    },
    {
        "id": 44, "name_en": "Poompuhar / TN Handicrafts Marketing & Design Support",
        "category": "Artisan & Handicraft", "level": "State", "state": "Tamil Nadu",
        "benefit": "Exhibition & Market Linkage for Traditional Craftspeople", "official_url": "https://tn.gov.in/",
        "rules": {"occupation": ["Business Owner", "Daily Wage Worker"], "min_age": 18},
        "documents": ["Artisan Registration / Craft Proof", "Aadhaar Card", "Bank Account Details"]
    },
    {
        "id": 45, "name_en": "National Handloom Development Programme (NHDP)",
        "category": "Artisan & Handicraft", "level": "Central", "state": "All India",
        "benefit": "Yarn Supply, Loom Upgradation & Weaver Welfare Support", "official_url": "https://handlooms.nic.in/",
        "rules": {"occupation": ["Daily Wage Worker", "Business Owner"], "min_age": 18},
        "documents": ["Weaver / Artisan ID Proof", "Aadhaar Card", "Bank Passbook Copy"]
    },
    {
        "id": 46, "name_en": "Credit Guarantee Fund Trust for Micro and Small Enterprises (CGTMSE)",
        "category": "Business & MSME", "level": "Central", "state": "All India",
        "benefit": "Collateral-Free Credit Guarantee for MSMEs", "official_url": "https://www.cgtsi.org.in/",
        "rules": {"occupation": ["Business Owner"], "min_age": 18},
        "documents": ["Business Registration / Udyam Details", "Aadhaar Card", "Bank Loan Application & Financials"]
    },
    {
        "id": 47, "name_en": "TN Unorganised Workers Welfare Board Assistance",
        "category": "Livelihood / Welfare", "level": "State", "state": "Tamil Nadu",
        "benefit": "Education, Marriage & Accident Welfare Aid for Workers", "official_url": "https://tn.gov.in/",
        "rules": {"occupation": ["Daily Wage Worker"], "min_age": 18, "max_age": 60},
        "documents": ["Labour Welfare Board Registration", "Aadhaar Card", "Bank Passbook Copy"]
    },
    {
        "id": 48, "name_en": "Deendayal Antyodaya Yojana - National Urban Livelihoods Mission (DAY-NULM)",
        "category": "Business / Livelihood", "level": "Central", "state": "All India",
        "benefit": "Self-Employment Skill Training & SHG / Micro Enterprise Credit", "official_url": "https://www.myscheme.gov.in/",
        "rules": {"occupation": ["Unemployed", "Business Owner"], "min_age": 18, "max_income": 250000},
        "documents": ["Aadhaar Card", "Income Certificate", "Residence Proof", "Bank Account Details"]
    },
    {
        "id": 49, "name_en": "Deendayal Antyodaya Yojana - National Rural Livelihoods Mission (DAY-NRLM)",
        "category": "Business / Women", "level": "Central", "state": "All India",
        "benefit": "SHG Revolving Fund & Rural Livelihood Support", "official_url": "https://aajeevika.gov.in/",
        "rules": {"min_age": 18, "max_income": 250000},
        "documents": ["Aadhaar Card", "Rural Household / Ration Proof", "SHG / Bank Account Details"]
    },
    {
        "id": 50, "name_en": "PM Jan Dhan Yojana (PMJDY)",
        "category": "Livelihood / Savings", "level": "Central", "state": "All India",
        "benefit": "Zero-Balance Bank Account, RuPay Card & Overdraft Facility", "official_url": "https://pmjdy.gov.in/",
        "rules": {"min_age": 10},
        "documents": ["Aadhaar Card / Valid ID Proof", "Address Proof", "Passport Size Photo"]
    },
    # --- 3. HOUSING & RURAL / URBAN SHELTER (IDs 51 - 58) ---
    {
        "id": 51, "name_en": "Kalaignar Kanavu Illam Scheme (Tamil Nadu)",
        "category": "Housing", "level": "State", "state": "Tamil Nadu",
        "benefit": "Free Concrete House Construction Support (₹3.50 Lakh Unit Cost)", "official_url": "https://tn.gov.in/",
        "rules": {"max_income": 150000, "min_age": 18},
        "documents": ["Aadhaar Card", "Smart Ration Card", "Income Certificate", "Hut / Land / House Condition Proof"]
    },
    {
        "id": 52, "name_en": "Pradhan Mantri Awas Yojana - Gramin (PMAY-G)",
        "category": "Housing", "level": "Central", "state": "All India",
        "benefit": "Rural Pucca House Financial Assistance", "official_url": "https://pmayg.nic.in/",
        "rules": {"max_income": 300000, "min_age": 18},
        "documents": ["Aadhaar Card", "Job Card / Rural Housing List Proof", "Bank Account Details", "Consent Form"]
    },
    {
        "id": 53, "name_en": "Pradhan Mantri Awas Yojana - Urban (PMAY-U)",
        "category": "Housing", "level": "Central", "state": "All India",
        "benefit": "Urban Affordable Housing Subsidy / Assistance", "official_url": "https://pmay-urban.gov.in/",
        "rules": {"max_income": 600000, "min_age": 18},
        "documents": ["Aadhaar Card", "Income Certificate", "Address / Ration Proof", "Bank Account Details"]
    },
    {
        "id": 54, "name_en": "TN Urban Habitat Development Board (TNUHDB) Housing",
        "category": "Housing", "level": "State", "state": "Tamil Nadu",
        "benefit": "Subsidized Urban Flats & Tenement Allotment", "official_url": "https://www.tnuhdb.com/",
        "rules": {"max_income": 300000, "min_age": 18},
        "documents": ["Aadhaar Card", "Income Certificate", "Ration Card", "Passport Size Photo"]
    },
    {
        "id": 55, "name_en": "Swachh Bharat Mission - Individual Household Latrine (IHHL)",
        "category": "Housing / Health", "level": "Central", "state": "All India",
        "benefit": "Toilet Construction Incentive up to ₹12,000", "official_url": "https://swachhbharatmission.ddws.gov.in/",
        "rules": {"min_age": 18},
        "documents": ["Aadhaar Card", "Bank Passbook Copy", "House / Plot Proof"]
    },
    {
        "id": 56, "name_en": "Pradhan Mantri Ujjwala Yojana (PMUY)",
        "category": "Housing / Women", "level": "Central", "state": "All India",
        "benefit": "Free LPG Connection & Deposit Support for Women", "official_url": "https://www.pmuy.gov.in/",
        "rules": {"gender": ["Female"], "min_age": 18, "max_income": 250000},
        "documents": ["Aadhaar Card", "Ration Card / Family Composition Proof", "Bank Account Details", "Passport Size Photo"]
    },
    {
        "id": 57, "name_en": "PM Kusum Scheme (Solar Pumps for Farmers)",
        "category": "Housing / Farmer", "level": "Central", "state": "All India",
        "benefit": "Subsidy on Solar Irrigation Pumps", "official_url": "https://mnre.gov.in/",
        "rules": {"occupation": ["Farmer", "Agriculture"], "min_age": 18, "land_required": True},
        "documents": ["Land Ownership / Patta Copy", "Aadhaar Card", "Bank Account Details"]
    },
    {
        "id": 58, "name_en": "TN Free Housing Site Patta Scheme",
        "category": "Housing", "level": "State", "state": "Tamil Nadu",
        "benefit": "Free House Site Patta for Houseless Poor", "official_url": "https://tn.gov.in/",
        "rules": {"max_income": 120000, "min_age": 18},
        "documents": ["Aadhaar Card", "Ration Card", "Income Certificate", "Residence / Houseless Proof"]
    },
    # --- 4. DIFFERENTLY ABLED & SPECIAL WELFARE (IDs 59 - 66) ---
    {
        "id": 59, "name_en": "UDID Card (Unique Disability ID - Swavlamban)",
        "category": "Differently Abled Welfare", "level": "Central", "state": "All India",
        "benefit": "National Disability ID for All Statutory & Scheme Benefits", "official_url": "https://www.swavlambancard.gov.in/",
        "rules": {"min_age": 1},
        "documents": ["Medical Disability Certificate", "Aadhaar Card", "Identity & Address Proof", "Passport Size Photo"]
    },
    {
        "id": 60, "name_en": "TN Differently Abled Maintenance Allowance (₹1,500 / Month)",
        "category": "Differently Abled Welfare", "level": "State", "state": "Tamil Nadu",
        "benefit": "₹1,500 / Month Maintenance Allowance for Severe / Specified Disabilities", "official_url": "https://www.scd.tn.gov.in/",
        "rules": {"min_age": 10},
        "documents": ["UDID / National Disability ID Card", "Aadhaar Card", "Bank Passbook Copy"]
    },
    {
        "id": 61, "name_en": "TN Differently Abled Unemployment Allowance",
        "category": "Differently Abled Welfare", "level": "State", "state": "Tamil Nadu",
        "benefit": "Monthly Unemployment Allowance for Registered Differently Abled", "official_url": "https://www.scd.tn.gov.in/",
        "rules": {"occupation": ["Unemployed"], "min_age": 18},
        "documents": ["Employment Exchange Registration", "Disability / UDID Certificate", "Aadhaar Card", "Bank Passbook"]
    },
    {
        "id": 62, "name_en": "TN Differently Abled Scholarship (School to PG)",
        "category": "Differently Abled Welfare", "level": "State", "state": "Tamil Nadu",
        "benefit": "Annual Educational Scholarship for Differently Abled Students", "official_url": "https://www.scd.tn.gov.in/",
        "rules": {"occupation": ["Student"], "min_age": 6},
        "documents": ["UDID / Disability Certificate", "Institution Bonafide & Marksheet", "Aadhaar Card", "Bank Passbook"]
    },
    {
        "id": 63, "name_en": "TN Scooter Subsidy for Differently Abled Working Women",
        "category": "Differently Abled Welfare", "level": "State", "state": "Tamil Nadu",
        "benefit": "Subsidy for Retrofitted / Two-Wheeler for Working Women with Disability", "official_url": "https://www.scd.tn.gov.in/",
        "rules": {"gender": ["Female"], "min_age": 18},
        "documents": ["UDID / Disability Certificate", "Employment / Income Proof", "Driving License / Aadhaar", "Bank Account Details"]
    },
    {
        "id": 64, "name_en": "ADIP Scheme (Assistance to Disabled Persons for Aids & Appliances)",
        "category": "Differently Abled Welfare", "level": "Central", "state": "All India",
        "benefit": "Free / Subsidized Assistive Devices, Wheelchairs & Hearing Aids", "official_url": "https://www.myscheme.gov.in/",
        "rules": {"min_age": 1, "max_income": 270000},
        "documents": ["Disability Certificate (40%+)", "Income Certificate", "Aadhaar Card", "Passport Size Photo"]
    },
    {
        "id": 65, "name_en": "National Trust Niramaya Health Insurance Scheme",
        "category": "Differently Abled Welfare", "level": "Central", "state": "All India",
        "benefit": "Health Insurance up to ₹1 Lakh for Autism, Cerebral Palsy, Mental Retardation & Multiple Disabilities", "official_url": "https://www.thenationaltrust.gov.in/",
        "rules": {"min_age": 1},
        "documents": ["National Trust / UDID Disability Certificate", "Aadhaar Card", "Bank Account Details"]
    },
    {
        "id": 66, "name_en": "TN Destitute Widow Pension Scheme",
        "category": "Senior Citizen / Welfare", "level": "State", "state": "Tamil Nadu",
        "benefit": "₹1,200 / Month Social Security Pension", "official_url": "https://tn.gov.in/",
        "rules": {"gender": ["Female"], "min_age": 18, "max_income": 120000},
        "documents": ["Widow / Destitute Certificate", "Aadhaar Card", "Income Certificate", "Bank Passbook Copy"]
    },
    # --- 5. SENIOR CITIZEN, WOMEN & HEALTH / FARMER WELFARE (IDs 67 - 80) ---
    {
        "id": 67, "name_en": "Indira Gandhi National Old Age Pension Scheme (IGNOAPS)",
        "category": "Senior Citizen / Pension", "level": "Central", "state": "All India",
        "benefit": "Monthly Old Age Pension for BPL Senior Citizens", "official_url": "https://nsap.nic.in/",
        "rules": {"min_age": 60, "max_income": 120000},
        "documents": ["Age Proof (Aadhaar / Voter ID)", "BPL / Income Certificate", "Bank Passbook Copy"]
    },
    {
        "id": 68, "name_en": "Integrated Programme for Senior Citizens (IPSrC)",
        "category": "Senior Citizen / Welfare", "level": "Central", "state": "All India",
        "benefit": "Senior Citizen Home, Nutrition, Medicare & Day Care Support", "official_url": "https://www.myscheme.gov.in/",
        "rules": {"min_age": 60},
        "documents": ["Age Proof", "Aadhaar Card", "Medical / Income Details"]
    },
    {
        "id": 69, "name_en": "TN Senior Citizen Free Bus Travel / Concession",
        "category": "Senior Citizen / Transport", "level": "State", "state": "Tamil Nadu",
        "benefit": "Senior Citizen Travel Concession / ID Support", "official_url": "https://tn.gov.in/",
        "rules": {"min_age": 60},
        "documents": ["Age Proof", "Aadhaar Card", "Passport Size Photo"]
    },
    {
        "id": 70, "name_en": "Janani Suraksha Yojana (JSY)",
        "category": "Maternity / Women", "level": "Central", "state": "All India",
        "benefit": "Institutional Delivery Cash Assistance for Mothers", "official_url": "https://nhm.gov.in/",
        "rules": {"gender": ["Female"], "min_age": 19, "max_income": 300000},
        "documents": ["MCP / Mother Health Card", "Aadhaar Card", "Bank Passbook Copy"]
    },
    {
        "id": 71, "name_en": "One Stop Centre (Sakhi) Support for Women",
        "category": "Women Welfare", "level": "Central", "state": "All India",
        "benefit": "Integrated Medical, Legal, Counselling & Shelter Aid for Women", "official_url": "https://www.myscheme.gov.in/",
        "rules": {"gender": ["Female"]},
        "documents": ["Identity Proof (Optional for Emergency Aid)", "Case / Incident Details"]
    },
    {
        "id": 72, "name_en": "Pradhan Mantri Jan Aushadhi Kendra (PMBJK)",
        "category": "Healthcare", "level": "Central", "state": "All India",
        "benefit": "Quality Generic Medicines at 50%–80% Lower Cost", "official_url": "https://janaushadhi.gov.in/",
        "rules": {"min_age": 1},
        "documents": ["Doctor Prescription", "Aadhaar / Mobile Number (if required)"]
    },
    {
        "id": 73, "name_en": "Kisan Credit Card (KCC) Scheme",
        "category": "Farmer / Agriculture", "level": "Central", "state": "All India",
        "benefit": "Timely Crop & Allied Agricultural Credit at Low Interest", "official_url": "https://www.myscheme.gov.in/",
        "rules": {"occupation": ["Farmer", "Agriculture"], "min_age": 18, "land_required": True},
        "documents": ["Land Patta / Cultivation Proof", "Aadhaar Card", "Passport Size Photo", "Bank Account Details"]
    },
    {
        "id": 74, "name_en": "Soil Health Card Scheme",
        "category": "Farmer / Agriculture", "level": "Central", "state": "All India",
        "benefit": "Crop-Wise Soil Nutrient Testing & Fertilizer Advisory", "official_url": "https://soilhealth.dac.gov.in/",
        "rules": {"occupation": ["Farmer", "Agriculture"], "min_age": 18, "land_required": True},
        "documents": ["Land Ownership / Khasra Details", "Aadhaar Card", "Mobile Number"]
    },
    {
        "id": 75, "name_en": "TN Uzhavar Pathukappu Thittam (Farmers Social Security)",
        "category": "Farmer / Welfare", "level": "State", "state": "Tamil Nadu",
        "benefit": "Farmer Welfare, Accident, Education & Pension Assistance", "official_url": "https://tn.gov.in/",
        "rules": {"occupation": ["Farmer", "Agriculture"], "min_age": 18, "land_required": True},
        "documents": ["Farmer ID / Land Patta", "Aadhaar Card", "Bank Passbook Copy"]
    },
    {
        "id": 76, "name_en": "National Agriculture Market (e-NAM)",
        "category": "Farmer / Agriculture", "level": "Central", "state": "All India",
        "benefit": "Online Transparent Mandi Price Discovery & Sale for Farmers", "official_url": "https://enam.gov.in/",
        "rules": {"occupation": ["Farmer", "Agriculture"], "min_age": 18, "land_required": True},
        "documents": ["Aadhaar Card", "Bank Account Details", "Land / Produce Details"]
    },
    {
        "id": 77, "name_en": "PM Krishi Sinchayee Yojana (PMKSY - Per Drop More Crop)",
        "category": "Farmer / Agriculture", "level": "Central", "state": "All India",
        "benefit": "Micro-Irrigation (Drip & Sprinkler) Subsidy for Farmers", "official_url": "https://pmksy.gov.in/",
        "rules": {"occupation": ["Farmer", "Agriculture"], "min_age": 18, "land_required": True},
        "documents": ["Land Patta / Chitta", "Aadhaar Card", "Bank Passbook Copy"]
    },
    {
        "id": 78, "name_en": "Antyodaya Anna Yojana (AAY)",
        "category": "Food & Welfare", "level": "Central", "state": "All India",
        "benefit": "Subsidized Food Grains for Poorest of the Poor Households", "official_url": "https://nfsa.gov.in/",
        "rules": {"max_income": 100000, "min_age": 18},
        "documents": ["AAY / Ration Card", "Aadhaar Card", "Income / Poorest Household Proof"]
    },
    {
        "id": 79, "name_en": "National Social Assistance Programme - National Family Benefit Scheme (NFBS)",
        "category": "Welfare", "level": "Central", "state": "All India",
        "benefit": "Lump-Sum Family Assistance on Death of Primary Breadwinner", "official_url": "https://nsap.nic.in/",
        "rules": {"min_age": 18, "max_age": 60, "max_income": 120000},
        "documents": ["Death Certificate of Breadwinner", "Age Proof (18–60 yrs)", "BPL / Income Certificate", "Bank Account Details"]
    },
    {
        "id": 80, "name_en": "TN Chief Minister's Breakfast Scheme (School Children)",
        "category": "Child Welfare / Education", "level": "State", "state": "Tamil Nadu",
        "benefit": "Nutritious Morning Breakfast on School Days", "official_url": "https://tn.gov.in/",
        "rules": {"occupation": ["Student"], "min_age": 5, "max_age": 14},
        "documents": ["Government School Enrollment Record", "Student Attendance Record"]
    }
]


def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            mobile TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT DEFAULT 'citizen'
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS schemes (
            id INTEGER PRIMARY KEY,
            name_en TEXT NOT NULL,
            category TEXT,
            level TEXT,
            state TEXT,
            benefit TEXT,
            official_url TEXT,
            rules TEXT,
            documents TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            citizen_name TEXT,
            scheme_id INTEGER,
            scheme_name TEXT,
            benefit TEXT,
            status TEXT DEFAULT 'Submitted',
            applied_at TEXT
        )
    """)

    cursor.execute(
        "INSERT OR IGNORE INTO users (id, name, mobile, password, role) VALUES (?, ?, ?, ?, ?)",
        (1, "Admin User", "9000000001", "admin123", "admin")
    )
    cursor.execute(
        "INSERT OR IGNORE INTO users (id, name, mobile, password, role) VALUES (?, ?, ?, ?, ?)",
        (2, "Verification Officer", "9000000002", "officer123", "officer")
    )

    for s in REAL_SCHEMES_WITH_RULES:
        cursor.execute(
            """
            INSERT OR IGNORE INTO schemes (id, name_en, category, level, state, benefit, official_url, rules, documents)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                s["id"],
                s["name_en"],
                s["category"],
                s["level"],
                s["state"],
                s["benefit"],
                s["official_url"],
                json.dumps(s["rules"]),
                json.dumps(s["documents"])
            )
        )

    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_db()
    print(f"Database initialized successfully with {len(REAL_SCHEMES_WITH_RULES)} schemes at: {DB_PATH}")