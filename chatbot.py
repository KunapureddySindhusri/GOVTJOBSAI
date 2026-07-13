import json
import os

def ask_bot_offline(user_query):
    query = str(user_query).lower().strip()
    
    # =============================================================
    # 🛠️ STEP 1: GLOBAL SECTOR AUTO-ROUTING DETECTION
    # =============================================================
    # User adige key parameters batti database switch autundi
    if any(k in query for k in ["sbi", "bank", "po", "clerk", "banking"]):
        sector_key = "sbi"
        sector_title = "SBI Banking Services"
    elif any(k in query for k in ["ssc", "cgl", "chsl", "mts", "cpo"]):
        sector_key = "ssc"
        sector_title = "Staff Selection Commission (SSC)"
    elif any(k in query for k in ["appsc", "group 1", "group 2", "group 3", "group 4", "group_"]):
        sector_key = "appsc"
        sector_title = "APPSC Public Service"
    elif any(k in query for k in ["defence", "army", "navy", "airforce", "nda", "cds", "soldier"]):
        sector_key = "defence"
        sector_title = "Indian Defence Forces"
    elif any(k in query for k in ["rrb", "ntpc", "railway", "railways", "station master", "tc"]):
        sector_key = "rrb_ntpc"
        sector_title = "Railway Recruitment Board (RRB NTPC)"
    elif any(k in query for k in ["civil service", "upsc", "ias", "ips", "ifs", "civils"]):
        sector_key = "upsc"
        sector_title = "UPSC Civil Services"
    else:
        # No specific sector keyword detected fallback tracker
        sector_key = "generic"
        sector_title = "Global Career Gateway"

    # =============================================================
    # 💾 STEP 2: MULTI-SECTOR DATA INJECTION PARSING (Zero-Error Fallback)
    # =============================================================
    # System local variables definitions blocks
    global_database = {
        "sbi": {
            "organization": {"name": "State Bank of India", "url": "https://sbi.co.in/"},
            "eligibility": "Graduation degree in any discipline from a recognized University.",
            "age_limit": "21-30 years for PO, and 20-28 years for Clerk.",
            "salary": "Basic pay with standard banking allowances (DA, HRA, Medical package perks).",
            "process": "Preliminary Exam (Objective) -> Main Examination (Objective + Descriptive) -> Interview/Group Exercises.",
            "books": "Quantitative Aptitude by RS Aggarwal, Reasoning Test Series, Banking Awareness by Arihant."
        },
        "ssc": {
            "organization": {"name": "Staff Selection Commission", "url": "https://ssc.gov.in/"},
            "eligibility": "Varies by post: Degree for CGL, 12th Pass for CHSL, 10th Pass for MTS.",
            "age_limit": "Generally 18-27 years or 18-32 years depending on specific executive/non-executive cadre post parameters.",
            "salary": "Central Government Pay Matrix Grade (Level 4 to Level 7 payouts + Central DA allowances).",
            "process": "Computer Based Examination (Tier I & Tier II modules) followed by post-specific Skill/Typing tests.",
            "books": "Kiran Chapterwise Mathematics, Objective General English by SP Bakshi, Lucent's General Knowledge."
        },
        "appsc": {
            "organization": {"name": "Andhra Pradesh Public Service Commission", "url": "https://psc.ap.gov.in/"},
            "eligibility": "Recognized Graduate Degree for executive cadres; Group 3 & 4 have specific localized conditions.",
            "age_limit": "18-42 years generally (Age relaxation applicable to reserved categories as per AP state rules).",
            "salary": "State government revised scale pay structures aligned with AP Civil Services Rules.",
            "process": "Group 1: Prelims -> Mains (Descriptive) -> Interview. Group 2-4: Screening/Written Objective Exams -> DV.",
            "books": "APPSC General Studies Reference Guides, Telugu Academy AP History & Geography manuals, NCERT books."
        },
        "defence": {
            "organization": {"name": "Indian Armed Forces (Army/Navy/Air Force)", "url": "https://joinindianarmy.nic.in/"},
            "eligibility": "12th standard with Physics & Math for NDA/AirForce, Graduation for CDS entry lines.",
            "age_limit": "Strict window: 16.5-19.5 years for NDA, 19-24 years for CDS entry structures.",
            "salary": "Stipend during training, handsome level 10 military pay matrices + Military Service Pay (MSP) + High Altitude Allowances.",
            "process": "UPSC Written Examination -> 5-Day SSB (Services Selection Board) Interview -> Comprehensive Medicals.",
            "books": "Pathfinder NDA/CDS entry manual guides, Wren & Martin English, RS Aggarwal Mathematics series."
        },
        "rrb_ntpc": {
            "organization": {"name": "Railway Recruitment Boards", "url": "https://indianrailways.gov.in/"},
            "eligibility": "Undergraduate posts require 12th pass; Graduate tracks (Station Master, Goods Guard) require any Degree.",
            "age_limit": "18-30 years for 12th level posts, 18-33 years for graduate posts matrix lists.",
            "salary": "7th CPC Railway Grade framework metrics with free railway passes, running allowances, and medical benefits.",
            "process": "1st Stage CBT (Screening) -> 2nd Stage CBT (Determines Merit) -> Typing Skill Test/Aptitude Test -> DV.",
            "books": "Fast Track Arithmetic, RRB Non-Technical Test Papers, Lucent General Science blocks."
        },
        "upsc": {
            "organization": {"name": "Union Public Service Commission (IAS/IPS/IFS)", "url": "https://upsc.gov.in/"},
            "eligibility": "A degree from any recognized University. Final year students can also apply.",
            "age_limit": "21-32 years for General category (Attempts: 6 General, 9 OBC, Unlimited SC/ST).",
            "salary": "Level 10 basic initial apex structures (IAS starting payload basic INR 56,100 + DA + Executive housing & official transport utilities).",
            "process": "Civil Services Preliminary Exam (CSAT + GS) -> Mains Descriptive Exams (9 Papers) -> Personality Test (Interview).",
            "books": "Indian Polity by Laxmikanth, Indian Economy by Ramesh Singh, Ancient/Modern History by Bipan Chandra."
        }
    }

    # =============================================================
    # 🎯 STEP 3: DEEP EVALUATION EXTRACTOR LOGIC
    # =============================================================
    # Router switches context targets seamlessly
    if sector_key in global_database:
        db = global_database[sector_key]
        org = db.get("organization", {})
        
        # Cross attributes search triggers
        if any(k in query for k in ["process", "stage", "exam", "selection", "ela untundi"]):
            return f"⚙️ **{sector_title} Selection Process:**\n\n{db.get('process')}"
            
        if any(k in query for k in ["eligibility", "qualification", "arhatha", "degree", "chadavali"]):
            return f"🎓 **{sector_title} Eligibility Criteria:**\n\n{db.get('eligibility')}"
            
        if any(k in query for k in ["age", "vayassu", "limit", "years"]):
            return f"🔞 **{sector_title} Age Bracket Rules:**\n\n{db.get('age_limit')}"
            
        if any(k in query for k in ["salary", "pay", "jeetham", "allowance", "money"]):
            return f"💰 **{sector_title} Pay & Allowance Scale:**\n\n{db.get('salary')}"
            
        if any(k in query for k in ["books", "material", "guides", "reference"]):
            return f"📚 **Recommended Study Material for {sector_title}:**\n\n{db.get('books')}"
            
        if any(k in query for k in ["website", "link", "official", "url", "portal"]):
            return f"🌐 **Official {sector_title} Portal:**\n\n🏢 Authority: {org.get('name')}\n🔗 Link: {org.get('url')}"

        # If sector was found but intent matches nothing specific, return sector menu fallback
        return f"🔍 I found data regarding **{sector_title}**. Please tell me exactly what you want to check:\n- *'Selection process'* \n- *'Eligibility or Age Limit'*\n- *'Best Preparation Books'*"

    # =============================================================
    # 🎯 STEP 4: GLOBAL DEFAULT FALLBACK COMPASS MAP
    # =============================================================
    return "💡 **BTechGovtAI Console Support Framework Active!**\n\nPlease ask about any government sector career track like:\n- *'Civil Service eligibility or IAS exam structure'*\n- *'SSC CGL selection process or books'*\n- *'RRB NTPC salary parameters'*\n- *'Defence entry NDA age limits'*\n- *'SBI PO qualification criteria'*"