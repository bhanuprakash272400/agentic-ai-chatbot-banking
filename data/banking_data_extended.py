"""
banking_data_extended.py
Extended banking domain data:
 - FAQ / Q&A conversation pairs
 - Mock customer loan records
 - Loan product comparison documents
 - Smaller chunked policy documents
"""

EXTENDED_BANKING_DOCUMENTS = [

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 1 — FAQ / Q&A CONVERSATION PAIRS
    # ══════════════════════════════════════════════════════════════════════════

    {
        "id": "faq_001",
        "text": """
        FREQUENTLY ASKED QUESTIONS — HOME LOAN ELIGIBILITY

        Q: I earn Rs. 30,000 per month. Am I eligible for a home loan?
        A: Yes, you are eligible for a home loan. With a monthly income of Rs. 30,000,
        you can get a maximum EMI of Rs. 15,000 (50% of income rule). At 8.5% interest
        for 20 years, this translates to an approximate loan amount of Rs. 15 to 17 lakhs.
        Your CIBIL score must be 700 or above for approval.

        Q: Can I apply for a home loan jointly with my spouse?
        A: Yes, joint home loan with spouse is highly recommended. Both incomes are
        combined to calculate eligibility, significantly increasing the loan amount.
        Additional benefit: Both applicants get tax deduction under Section 80C (up to
        Rs. 1.5 lakh each) and Section 24B (up to Rs. 2 lakh each) on home loan.

        Q: I am 55 years old. Can I get a 20-year home loan?
        A: At 55 years, the maximum tenure would be limited to 10 years (until age 65
        for salaried) or 15 years (until age 70 for self-employed). This means higher
        EMI compared to longer tenure. Banks may also require additional life insurance.

        Q: My CIBIL score is 680. Will I get a home loan?
        A: A CIBIL score of 680 is below the preferred threshold of 700. Some banks
        may still approve with a higher interest rate or require a co-applicant with
        better credit score. We recommend improving your score to 720+ before applying
        for better rates and higher loan amount.

        Q: How much home loan can I get on a salary of Rs. 50,000?
        A: With Rs. 50,000 monthly salary and assuming no existing EMIs, you can get
        approximately Rs. 35-40 lakhs home loan (at 8.5% for 20-25 years). Maximum EMI
        allowed is Rs. 25,000 (50% of income). Final amount depends on CIBIL score,
        property value, and existing obligations.

        Q: Is there any tax benefit on home loan?
        A: Yes, significant tax benefits available:
        - Principal repayment: Deduction up to Rs. 1.5 lakh under Section 80C
        - Interest payment: Deduction up to Rs. 2 lakh per year under Section 24B
        - For first-time buyers: Additional Rs. 50,000 deduction under Section 80EE
        - Under new tax regime: Only Section 24B benefit available
        """,
        "metadata": {"category": "faq", "subcategory": "home_loan_faq", "loan_type": "home_loan", "version": "2024"}
    },

    {
        "id": "faq_002",
        "text": """
        FREQUENTLY ASKED QUESTIONS — PERSONAL LOAN

        Q: How quickly can I get a personal loan?
        A: For existing bank customers with pre-approved offers, personal loan can be
        disbursed within 2-4 hours through the mobile app. For new customers, standard
        processing takes 3-5 working days after document submission. Instant personal
        loans up to Rs. 5 lakhs available for premium customers.

        Q: Can I get a personal loan without salary slip?
        A: Salary slip is preferred but alternatives are accepted:
        - Bank statement showing salary credits for last 6 months
        - Form 16 from employer
        - Employment certificate with salary details
        Self-employed can use ITR and bank statements instead of salary slip.

        Q: What is the maximum personal loan I can get?
        A: Maximum personal loan amount is Rs. 40 lakhs. However, actual eligibility
        depends on your monthly income, existing EMI obligations, CIBIL score, and
        employer category. Typically, banks offer up to 20-24 times your monthly salary.

        Q: Can I repay personal loan before tenure ends?
        A: Yes, you can prepay personal loan. Prepayment charges range from 2-5%
        on outstanding amount. Some banks allow prepayment only after 12 months.
        Check your loan agreement for specific prepayment terms and charges.

        Q: Will taking a personal loan affect my CIBIL score?
        A: Initially, loan application causes a minor dip (5-10 points) due to hard
        inquiry. Once loan is disbursed and you start paying EMIs on time, your score
        improves gradually. Regular on-time payments for 12+ months significantly
        boost CIBIL score.

        Q: I have existing car loan EMI of Rs. 8,000. Can I still get personal loan?
        A: Yes, if your income supports it. Banks calculate FOIR (Fixed Obligation to
        Income Ratio). Example: Income Rs. 40,000, existing EMI Rs. 8,000. Remaining
        capacity = Rs. 12,000 (50% of 40,000 minus 8,000). You can get personal loan
        with EMI up to Rs. 12,000.

        Q: What happens if I miss a personal loan EMI?
        A: Missing EMI consequences:
        - Late payment fee: Rs. 500-2,000 + GST
        - Negative impact on CIBIL score (30-50 points drop)
        - 3 consecutive missed EMIs: Loan marked as NPA
        - NPA accounts sent to recovery department
        Contact bank immediately if you anticipate payment difficulty.
        """,
        "metadata": {"category": "faq", "subcategory": "personal_loan_faq", "loan_type": "personal_loan", "version": "2024"}
    },

    {
        "id": "faq_003",
        "text": """
        FREQUENTLY ASKED QUESTIONS — LOAN CLAIM STATUS AND PROCESS

        Q: How do I check my loan application status?
        A: Multiple ways to check loan claim status:
        1. Online portal: Visit bank website, go to Loan Tracking, enter ARN number
        2. Mobile app: Login → Loans → Track Application → Enter ARN
        3. SMS: Send LOANSTATUS <ARN> to 56161
        4. Customer care: Call 1800-XXX-XXXX with ARN number ready
        5. Branch visit: Visit any branch with ARN and identity proof

        Q: My loan is showing "Additional Documents Required". What should I do?
        A: Login to portal or visit branch to see specific documents requested.
        Submit requested documents within 7 working days to avoid cancellation.
        Documents can be submitted online (portal upload), by email, or at branch.
        After submission, processing resumes within 48 hours.

        Q: My loan was sanctioned but I haven't received disbursement. Why?
        A: Disbursement holds can occur due to:
        - Loan agreement not yet signed by customer
        - Pending stamp duty payment
        - Property documents not submitted
        - ECS/NACH mandate not registered
        - Beneficiary bank account details incorrect
        Contact your relationship manager or visit branch to resolve.

        Q: How long is the sanction letter valid?
        A: Sanction letter is valid for 3 months from the date of issue.
        If property purchase is delayed beyond 3 months, fresh sanction required.
        Fresh sanction may require document re-submission and credit re-assessment.

        Q: I received my loan but the amount is less than what I applied for. Why?
        A: Bank may disburse lower amount due to:
        - Property valuation lower than expected
        - Income assessment resulting in lower eligibility
        - Existing obligations reducing repayment capacity
        - LTV ratio restrictions
        You can apply for top-up loan after 12 months of regular repayment.

        Q: What is ARN and where can I find it?
        A: ARN (Application Reference Number) is a unique identifier for your loan
        application. It is provided at the time of application submission via:
        - SMS to registered mobile number
        - Email to registered email address
        - Printed on application acknowledgment receipt
        ARN format: LN followed by 10 digits (Example: LN2024001234)
        """,
        "metadata": {"category": "faq", "subcategory": "claim_status_faq", "loan_type": "all", "version": "2024"}
    },

    {
        "id": "faq_004",
        "text": """
        FREQUENTLY ASKED QUESTIONS — EMI, REPAYMENT AND CHARGES

        Q: My EMI bounced this month due to insufficient balance. What should I do?
        A: Immediate steps:
        1. Ensure sufficient balance in account immediately
        2. Visit branch or call customer care to manually pay the bounced EMI
        3. Pay bounce charges (Rs. 500-1,000 + GST)
        4. Request re-presentation of ECS if possible
        Avoid repeat bounces as 3 consecutive bounces mark loan as NPA.

        Q: Can I change my EMI due date?
        A: Yes, EMI due date can be changed once during loan tenure.
        Request must be submitted in writing at branch.
        New date options: 1st, 5th, 10th, or 15th of month.
        Processing time: 30 days for date change to reflect.
        Applicable from next billing cycle.

        Q: How can I reduce my home loan EMI?
        A: Options to reduce EMI:
        1. Part-prepayment: Reduces outstanding principal, lowering EMI
        2. Tenure extension: Request bank to extend tenure (reduces monthly EMI)
        3. Balance transfer: Move to bank with lower interest rate
        4. Request rate revision: If your credit profile has improved

        Q: What is the difference between reducing balance and flat rate interest?
        A: Reducing balance (used by banks): Interest calculated on outstanding principal.
        As you pay EMIs, principal reduces, so interest component reduces over time.
        Flat rate (used by some NBFCs and dealers): Interest calculated on original
        principal throughout tenure. Flat rate of 7% equals approximately 13% reducing
        balance rate. Always compare on reducing balance basis.

        Q: I want to pay extra EMI to close loan faster. Is this allowed?
        A: Yes. You can make part-prepayment anytime (minimum Rs. 50,000).
        For floating rate home loans: No charges.
        For fixed rate loans: 2% charge on prepaid amount.
        You can choose to: reduce EMI amount OR reduce remaining tenure.
        Reducing tenure saves more interest — highly recommended.

        Q: What charges will I pay over my home loan tenure?
        A: Total charges on a home loan include:
        - Processing fee: 0.5-1% upfront
        - Legal and valuation charges: Rs. 5,000-15,000 upfront
        - Stamp duty and registration: 4-7% of property value (state dependent)
        - MOD (Memorandum of Deposit) charges: 0.1-0.2% of loan amount
        - Insurance premium: 0.5-2% of loan amount (recommended)
        - Annual maintenance charges: Nil for most banks
        """,
        "metadata": {"category": "faq", "subcategory": "emi_faq", "loan_type": "all", "version": "2024"}
    },

    {
        "id": "faq_005",
        "text": """
        FREQUENTLY ASKED QUESTIONS — REJECTION, APPEAL AND RE-APPLICATION

        Q: My loan was rejected. Can I apply again immediately?
        A: It is not recommended to apply immediately after rejection.
        Each application creates a hard inquiry reducing CIBIL score.
        Wait minimum 90 days, address the rejection reason, then reapply.
        Apply to only one bank at a time to avoid multiple hard inquiries.

        Q: The rejection reason given is "low credit score". My score is 695. What can I do?
        A: With 695, you are close to the 700 threshold. Steps to reach 700+ in 3-6 months:
        1. Clear any overdue payments or credit card outstanding immediately
        2. Reduce credit card usage to below 30% of limit
        3. Do not apply for any new loans or credit cards for 6 months
        4. Check CIBIL report for errors and raise dispute if found
        5. Continue paying all existing EMIs on time without fail
        After 6 months of disciplined behavior, score typically crosses 720.

        Q: Can I appeal a loan rejection?
        A: Yes. Submit appeal within 30 days of rejection letter.
        Appeal should include:
        - Written appeal letter addressing specific rejection reason
        - Supporting documents (updated salary slip, bank statement, etc.)
        - Any additional income proof or asset details
        Appeal reviewed by senior credit committee in 7-10 working days.
        Fresh application allowed after 6 months if appeal also rejected.

        Q: Bank rejected my loan saying "income insufficient". But I have extra income.
        A: Banks consider only formally documented income. To include additional income:
        - Rental income: Submit registered rent agreement + bank statement showing credits
        - Freelance income: ITR showing freelance income for last 2 years
        - Agricultural income: Land documents + bank statement
        - Spouse income: Make spouse co-applicant with income documents
        Reapply with complete income documentation for higher eligibility.

        Q: I was rejected due to existing defaults. How long before I can reapply?
        A: After clearing all defaults:
        - Minor defaults (30-60 day delay): Reapply after 6-12 months
        - Major defaults (90+ days): Reapply after 12-24 months
        - Written-off accounts: Reapply after 24-36 months with clean record
        CIBIL takes 7 years to remove settled/written-off accounts from report.
        Secured loans (gold loan, FD loan) available even with poor CIBIL.
        """,
        "metadata": {"category": "faq", "subcategory": "rejection_faq", "loan_type": "all", "version": "2024"}
    },

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 2 — MOCK CUSTOMER LOAN RECORDS
    # ══════════════════════════════════════════════════════════════════════════

    {
        "id": "cust_001",
        "text": """
        CUSTOMER LOAN RECORD — ARN: LN2024001001

        CUSTOMER DETAILS:
        Name: Rajesh Kumar Sharma
        Customer ID: CUST78234
        Age: 34 years | Occupation: Salaried (Software Engineer)
        Employer: TCS Limited, Bengaluru
        Monthly Income: Rs. 75,000 (net take-home)
        CIBIL Score: 762

        LOAN APPLICATION DETAILS:
        Application Type: Home Loan
        Application Date: 15-Jan-2024
        ARN: LN2024001001
        Loan Amount Applied: Rs. 45,00,000
        Property Location: Whitefield, Bengaluru
        Property Type: 2BHK Apartment (Under Construction)
        Builder: Prestige Group
        Property Value: Rs. 60,00,000

        LOAN SANCTION DETAILS:
        Sanctioned Amount: Rs. 45,00,000 (75% of property value)
        Interest Rate: 8.75% per annum (floating, linked to EBLR)
        Tenure: 240 months (20 years)
        Monthly EMI: Rs. 39,853
        Processing Fee Paid: Rs. 22,500

        CLAIM STATUS HISTORY:
        15-Jan-2024: APPLICATION_RECEIVED — ARN generated
        17-Jan-2024: DOCUMENTS_UNDER_REVIEW — All documents submitted
        20-Jan-2024: CREDIT_ASSESSMENT_IN_PROGRESS — CIBIL verified (762)
        25-Jan-2024: LEGAL_TECHNICAL_VERIFICATION — Property legal check initiated
        02-Feb-2024: SANCTIONED — Sanction letter issued
        05-Feb-2024: SANCTION_ACCEPTED — Customer accepted terms
        10-Feb-2024: DISBURSEMENT_IN_PROCESS — Agreement signed
        15-Feb-2024: DISBURSED — Rs. 15,00,000 (first tranche) disbursed to builder

        CURRENT STATUS: DISBURSED (Partial — Under Construction)
        Next Disbursement: On completion of 2nd floor slab (expected April 2024)
        EMI Start Date: 01-April-2024
        """,
        "metadata": {"category": "customer_record", "subcategory": "home_loan_record", "loan_type": "home_loan", "status": "disbursed", "version": "2024"}
    },

    {
        "id": "cust_002",
        "text": """
        CUSTOMER LOAN RECORD — ARN: LN2024002045

        CUSTOMER DETAILS:
        Name: Priya Venkataraman
        Customer ID: CUST45612
        Age: 28 years | Occupation: Salaried (Marketing Manager)
        Employer: Infosys BPM, Pune
        Monthly Income: Rs. 45,000 (net take-home)
        CIBIL Score: 738

        LOAN APPLICATION DETAILS:
        Application Type: Personal Loan
        Application Date: 10-Feb-2024
        ARN: LN2024002045
        Purpose: Wedding Expenses
        Loan Amount Applied: Rs. 8,00,000
        Tenure Requested: 48 months

        LOAN SANCTION DETAILS:
        Sanctioned Amount: Rs. 7,00,000 (reduced due to existing car loan EMI Rs. 8,500)
        Interest Rate: 12.50% per annum
        Tenure: 48 months
        Monthly EMI: Rs. 18,618
        Processing Fee: Rs. 7,000 + GST = Rs. 8,260

        FOIR CALCULATION:
        Monthly Income: Rs. 45,000
        Existing Car Loan EMI: Rs. 8,500
        New Personal Loan EMI: Rs. 18,618
        Total EMI: Rs. 27,118 (60.3% of income — borderline approved)

        CLAIM STATUS HISTORY:
        10-Feb-2024: APPLICATION_RECEIVED
        12-Feb-2024: DOCUMENTS_UNDER_REVIEW
        13-Feb-2024: ADDITIONAL_DOCUMENTS_REQUIRED — Bank statement for Jan 2024 missing
        14-Feb-2024: Documents submitted by customer
        16-Feb-2024: CREDIT_ASSESSMENT_IN_PROGRESS
        18-Feb-2024: SANCTIONED — Rs. 7,00,000 approved
        19-Feb-2024: SANCTION_ACCEPTED
        20-Feb-2024: DISBURSED — Amount credited to customer account

        CURRENT STATUS: DISBURSED — ACTIVE
        EMIs Paid: 2 of 48
        Outstanding Amount: Rs. 6,75,240
        Next EMI Due: 20-May-2024
        """,
        "metadata": {"category": "customer_record", "subcategory": "personal_loan_record", "loan_type": "personal_loan", "status": "active", "version": "2024"}
    },

    {
        "id": "cust_003",
        "text": """
        CUSTOMER LOAN RECORD — ARN: LN2024003112

        CUSTOMER DETAILS:
        Name: Mohammed Farouk Ahmed
        Customer ID: CUST91823
        Age: 42 years | Occupation: Self-Employed (Restaurant Owner)
        Business Name: Spice Garden Restaurant, Hyderabad
        Annual Income (as per ITR): Rs. 8,40,000
        CIBIL Score: 695 (below threshold)

        LOAN APPLICATION DETAILS:
        Application Type: Business Loan
        Application Date: 05-Mar-2024
        ARN: LN2024003112
        Purpose: Restaurant expansion — second outlet
        Loan Amount Applied: Rs. 25,00,000
        Collateral Offered: Commercial property worth Rs. 35,00,000

        ASSESSMENT NOTES:
        - CIBIL score 695 is below preferred 720 for business loans
        - Business vintage 6 years — strong
        - Last 3 years ITR shows consistent profit growth (15% YOY)
        - Collateral covers 140% of loan amount — strong security
        - One previous credit card default in 2021 (now resolved)

        CLAIM STATUS HISTORY:
        05-Mar-2024: APPLICATION_RECEIVED
        07-Mar-2024: DOCUMENTS_UNDER_REVIEW
        12-Mar-2024: ADDITIONAL_DOCUMENTS_REQUIRED
                     — GST returns for last 12 months
                     — Audited balance sheet for FY 2022-23
        16-Mar-2024: Documents resubmitted
        22-Mar-2024: CREDIT_ASSESSMENT_IN_PROGRESS — Referred to senior credit team
        28-Mar-2024: REJECTED — CIBIL score below threshold, prior default noted

        REJECTION REASON: Credit score 695 below minimum 720 required for business loans.
        Previous credit card default in 2021 flagged.

        APPEAL STATUS: Appeal submitted 05-Apr-2024
        Appeal grounds: Default was due to medical emergency (hospitalization proof attached)
                        CIBIL score improving — currently 698 (was 695 at application)
                        Strong collateral and business performance
        Appeal Review Deadline: 15-Apr-2024

        CUSTOMER ACTION RECOMMENDED:
        Improve CIBIL to 720+ (estimated 4-6 months), then reapply.
        Consider gold loan as interim funding option (no CIBIL requirement).
        """,
        "metadata": {"category": "customer_record", "subcategory": "business_loan_record", "loan_type": "business_loan", "status": "rejected_appeal_pending", "version": "2024"}
    },

    {
        "id": "cust_004",
        "text": """
        CUSTOMER LOAN RECORD — ARN: LN2023009876

        CUSTOMER DETAILS:
        Name: Sunita Ramesh Patel
        Customer ID: CUST33451
        Age: 38 years | Occupation: School Teacher (Government)
        Monthly Income: Rs. 52,000
        CIBIL Score: 789

        LOAN APPLICATION DETAILS:
        Application Type: Home Loan (Balance Transfer from HDFC Bank)
        Application Date: 20-Nov-2023
        ARN: LN2023009876
        Outstanding Loan at HDFC: Rs. 28,50,000
        Current Interest Rate at HDFC: 9.25% per annum
        New Rate Offered: 8.50% per annum
        Remaining Tenure: 168 months (14 years)

        BALANCE TRANSFER BENEFITS:
        EMI at HDFC (9.25%): Rs. 28,240
        EMI at new bank (8.50%): Rs. 27,148
        Monthly Saving: Rs. 1,092
        Total Saving over 14 years: Rs. 1,83,456

        CLAIM STATUS HISTORY:
        20-Nov-2023: APPLICATION_RECEIVED
        22-Nov-2023: DOCUMENTS_UNDER_REVIEW — NOC from HDFC requested
        28-Nov-2023: NOC received from HDFC — processing resumed
        02-Dec-2023: CREDIT_ASSESSMENT_COMPLETE — CIBIL 789, excellent profile
        05-Dec-2023: LEGAL_TECHNICAL_VERIFICATION — Property documents verified
        10-Dec-2023: SANCTIONED — Balance transfer approved at 8.50%
        12-Dec-2023: SANCTION_ACCEPTED
        18-Dec-2023: DISBURSED — Rs. 28,50,000 paid directly to HDFC Bank

        CURRENT STATUS: ACTIVE — PERFORMING
        EMIs Paid: 5 of 168
        Outstanding Amount: Rs. 27,85,432
        Next EMI Due: 05-May-2024
        Account Health: EXCELLENT
        """,
        "metadata": {"category": "customer_record", "subcategory": "balance_transfer_record", "loan_type": "home_loan", "status": "active", "version": "2024"}
    },

    {
        "id": "cust_005",
        "text": """
        CUSTOMER LOAN RECORD — ARN: LN2022005543 (CLOSED ACCOUNT)

        CUSTOMER DETAILS:
        Name: Arun Krishnaswamy
        Customer ID: CUST12098
        Age: 45 years | Occupation: Senior Manager, MNC
        Loan Type: Personal Loan (CLOSED)

        LOAN DETAILS:
        Original Loan Amount: Rs. 5,00,000
        Interest Rate: 11.5% per annum
        Original Tenure: 36 months
        Disbursement Date: 01-Mar-2022
        Planned Closure Date: 01-Mar-2025

        PREPAYMENT AND CLOSURE:
        EMIs Paid on Time: 24 of 36
        Part-Prepayment: Rs. 1,50,000 paid on 15-Feb-2024
        Foreclosure Date: 01-Mar-2024 (12 months early)
        Final Outstanding at Closure: Rs. 1,85,420
        Prepayment Charge: Rs. 3,708 (2% of outstanding)
        Total Amount Paid at Closure: Rs. 1,89,128
        Interest Saved by Early Closure: Rs. 22,340

        CLOSURE DOCUMENTS ISSUED:
        NOC Issued: 08-Mar-2024
        CIBIL Update: Submitted 10-Mar-2024 (reflect in 30-45 days)
        Closure Certificate: Dispatched by post 08-Mar-2024

        GRIEVANCE RAISED:
        Date: 20-Mar-2024
        Issue: NOC not received by post after 12 days
        Complaint ID: GR2024031245
        Resolution: Duplicate NOC issued via email 22-Mar-2024
        Status: RESOLVED

        CUSTOMER FEEDBACK: Satisfied. Requested digital NOC delivery in future.
        Account Status: CLOSED — FULLY REPAID
        """,
        "metadata": {"category": "customer_record", "subcategory": "closed_loan_record", "loan_type": "personal_loan", "status": "closed", "version": "2024"}
    },

    {
        "id": "cust_006",
        "text": """
        CUSTOMER LOAN RECORD — ARN: LN2024004321 (STRESSED ACCOUNT)

        CUSTOMER DETAILS:
        Name: Deepak Malhotra
        Customer ID: CUST67234
        Age: 36 years | Occupation: Salaried (Retail sector — layoff March 2024)
        Previous Monthly Income: Rs. 55,000
        Current Status: Unemployed (job loss March 2024)
        CIBIL Score: 701 (dropped from 745 due to 2 missed EMIs)

        LOAN DETAILS:
        Loan Type: Home Loan
        Outstanding Amount: Rs. 38,75,000
        Monthly EMI: Rs. 35,200
        EMIs Missed: 2 (March 2024 and April 2024)
        Account Status: Special Mention Account (SMA-1)

        RESTRUCTURING REQUEST:
        Date of Request: 25-Apr-2024
        Reason: Job loss due to company downsizing
        Supporting Documents: Termination letter, bank statements

        RESTRUCTURING APPROVED:
        Moratorium Period: 3 months (May, June, July 2024)
        Post-Moratorium EMI: Rs. 36,450 (slightly higher due to accrued interest)
        Revised Tenure: Extended by 4 months
        Condition: Customer must show proof of employment by August 2024

        STATUS TIMELINE:
        Mar-2024: EMI bounce — SMA-0
        Apr-2024: Second EMI bounce — SMA-1
        25-Apr-2024: Restructuring request submitted
        28-Apr-2024: Request approved by credit team
        01-May-2024: Moratorium begins — no EMI for 3 months
        Aug-2024: Customer must resume EMI or request extension

        NOTES FOR RECOVERY TEAM:
        Customer is cooperative and proactively contacted bank.
        Job search in progress — has 3 interview calls scheduled.
        No recovery action required during moratorium period.
        Follow up in August 2024.
        """,
        "metadata": {"category": "customer_record", "subcategory": "stressed_account_record", "loan_type": "home_loan", "status": "restructured", "version": "2024"}
    },

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 3 — LOAN PRODUCT COMPARISON DOCUMENTS
    # ══════════════════════════════════════════════════════════════════════════

    {
        "id": "cmp_001",
        "text": """
        LOAN PRODUCT COMPARISON — HOME LOAN vs PERSONAL LOAN vs LOAN AGAINST PROPERTY

        HOME LOAN:
        Purpose: Purchase, construction, or renovation of residential property
        Security: Property being purchased (mortgage)
        Loan Amount: Rs. 5 lakh to Rs. 10 crore
        Interest Rate: 8.5% to 10% per annum (lowest rates)
        Tenure: Up to 30 years
        Processing Time: 15-21 working days
        Tax Benefit: Yes — Section 80C (principal) and Section 24B (interest)
        Best For: Buying or building a home

        PERSONAL LOAN:
        Purpose: Any personal need (wedding, travel, medical, etc.)
        Security: None (unsecured)
        Loan Amount: Rs. 50,000 to Rs. 40 lakhs
        Interest Rate: 10.5% to 24% per annum (highest rates)
        Tenure: 1 to 5 years
        Processing Time: 24 hours to 5 days
        Tax Benefit: No (except for education-related personal loans)
        Best For: Immediate cash needs, short tenure, small amounts

        LOAN AGAINST PROPERTY (LAP):
        Purpose: Any personal or business purpose (against existing property)
        Security: Existing residential or commercial property
        Loan Amount: Up to 60-70% of property market value
        Interest Rate: 9% to 13% per annum
        Tenure: Up to 15 years
        Processing Time: 10-15 working days
        Tax Benefit: If used for business — yes; for personal — no
        Best For: Large amount requirements, business expansion

        COMPARISON SUMMARY TABLE:
        Feature          | Home Loan      | Personal Loan  | LAP
        Interest Rate    | Lowest 8.5%    | Highest 10.5%+ | Medium 9%+
        Tenure           | Longest 30 yrs | Shortest 5 yrs | Medium 15 yrs
        Processing Speed | Slowest        | Fastest        | Medium
        Amount           | Up to 10 Cr    | Up to 40 L     | 60-70% of property
        Collateral       | Required       | Not Required   | Required
        Tax Benefit      | Yes            | No             | Partial
        """,
        "metadata": {"category": "product_comparison", "subcategory": "loan_comparison", "loan_type": "all", "version": "2024"}
    },

    {
        "id": "cmp_002",
        "text": """
        LOAN PRODUCT COMPARISON — WHEN TO CHOOSE WHICH LOAN

        SCENARIO-BASED LOAN RECOMMENDATIONS:

        SCENARIO 1: Need Rs. 3 lakhs urgently for medical emergency
        RECOMMENDED: Personal Loan
        Reason: Fastest disbursement (24-48 hours), no collateral, minimal docs
        Alternative: Gold Loan (even faster if you have gold ornaments)
        Avoid: Home loan or LAP (too slow for emergency)

        SCENARIO 2: Want to buy a flat worth Rs. 70 lakhs
        RECOMMENDED: Home Loan
        Reason: Lowest interest rate, longest tenure, tax benefits
        Tip: Use joint loan with spouse for higher eligibility
        Avoid: Personal loan (too expensive and low amount)

        SCENARIO 3: Need Rs. 20 lakhs for business expansion, own a house
        RECOMMENDED: Loan Against Property (LAP) or Business Loan
        Reason: Lower rate than personal loan, higher amount possible
        LAP Rate (11%) vs Personal Loan (16%) saves significant interest
        Avoid: Personal loan for business (tax implications, high rate)

        SCENARIO 4: Need Rs. 10 lakhs for daughter's education abroad
        RECOMMENDED: Education Loan
        Reason: Lower rate, moratorium during study, tax benefit (Section 80E)
        Alternative: Personal loan (if education loan takes too long)
        Benefit: Repayment starts after course completion + 6 months

        SCENARIO 5: Need quick cash, have gold jewelry at home
        RECOMMENDED: Gold Loan
        Reason: No CIBIL check, disbursed in 30-60 minutes, lowest documentation
        Rate: 7-17% per annum, tenure up to 3 years
        Caution: Gold kept as collateral — risk if unable to repay

        SCENARIO 6: Car loan vs personal loan to buy a car
        RECOMMENDED: Car Loan (always)
        Reason: Car loan rate 8.5-14% vs personal loan 10.5-24%
        Car itself serves as collateral, reducing bank risk = lower rate
        Tax benefit: Car loan interest deductible for business owners

        SCENARIO 7: Existing home loan at 9.5%, another bank offering 8.5%
        RECOMMENDED: Balance Transfer
        Reason: 1% rate difference on Rs. 40 lakh loan saves ~Rs. 4,000/month
        Total saving over 10 remaining years: Rs. 4.8 lakhs
        Check: Processing fee and prepayment charges should not negate savings
        """,
        "metadata": {"category": "product_comparison", "subcategory": "scenario_recommendations", "loan_type": "all", "version": "2024"}
    },

    {
        "id": "cmp_003",
        "text": """
        BANK vs NBFC vs HOUSING FINANCE COMPANY — LOAN COMPARISON

        BANKS (Nationalized and Private):
        Examples: SBI, HDFC Bank, ICICI Bank, Axis Bank, Kotak Mahindra Bank
        Interest Rates: Lowest (8.5% to 12% for home/personal loans)
        Processing Time: Moderate (3-21 days depending on loan type)
        Eligibility: Strict (minimum CIBIL 700, income proof mandatory)
        Documentation: Comprehensive documentation required
        Regulation: Strictly regulated by RBI
        Best For: Customers with good CIBIL score and formal income proof
        Loan Limit: High (no upper limit for home loans)

        NBFC (Non-Banking Financial Companies):
        Examples: Bajaj Finance, Tata Capital, Mahindra Finance, L&T Finance
        Interest Rates: Moderate to high (11% to 28% for personal loans)
        Processing Time: Fast (same day to 3 days)
        Eligibility: Flexible (accept lower CIBIL scores)
        Documentation: Less documentation, digital-first process
        Regulation: Regulated by RBI but less strictly than banks
        Best For: Customers rejected by banks, faster processing needs
        Loan Limit: Personal loans up to Rs. 25-30 lakhs

        HOUSING FINANCE COMPANIES (HFCs):
        Examples: HDFC Ltd, LIC Housing Finance, PNB Housing Finance
        Interest Rates: Competitive (8.5% to 10.5%)
        Processing Time: Moderate (10-20 days)
        Eligibility: Slightly more flexible than banks for home loans
        Specialization: Only home loans and property-related loans
        Best For: Home loan customers, especially self-employed
        Unique Feature: Consider informal income (rent receipts, cash income)

        KEY DIFFERENCES:
        Feature           | Bank       | NBFC        | HFC
        Interest Rate     | Lowest     | Higher      | Competitive
        Speed             | Moderate   | Fastest     | Moderate
        CIBIL Flexibility | Strict     | Flexible    | Moderate
        Loan Types        | All types  | Most types  | Only property loans
        Deposit Insurance | Yes (DICGC)| No          | No
        RBI Regulation    | Strict     | Moderate    | Moderate
        """,
        "metadata": {"category": "product_comparison", "subcategory": "lender_comparison", "loan_type": "all", "version": "2024"}
    },

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 4 — SMALLER CHUNKED POLICY DOCUMENTS
    # ══════════════════════════════════════════════════════════════════════════

    {
        "id": "chunk_001",
        "text": """
        HOME LOAN PREPAYMENT — QUICK REFERENCE POLICY

        FLOATING RATE HOME LOAN PREPAYMENT:
        Prepayment charges: NIL (RBI mandate — no charges on floating rate loans)
        Minimum prepayment amount: Rs. 50,000
        Maximum prepayments per year: No restriction
        When to prepay: Anytime after first EMI
        What happens: Outstanding principal reduces immediately
        Choose: Reduce EMI or reduce tenure (reducing tenure saves more interest)

        FIXED RATE HOME LOAN PREPAYMENT:
        Prepayment charges: 2% on outstanding principal (within first 3 years)
        After 3 years: Charges may reduce or be waived (check loan agreement)
        Minimum amount: Rs. 50,000

        PART-PREPAYMENT vs FORECLOSURE:
        Part-prepayment: Pay partial extra amount, loan continues
        Foreclosure: Close entire loan by paying all outstanding dues
        Foreclosure charge: Same as prepayment charge (NIL for floating)

        BENEFIT CALCULATION EXAMPLE:
        Loan: Rs. 30 lakh, 20 years, 8.5%
        Part-prepayment of Rs. 2 lakh after 5 years:
        - Tenure reduces by: approximately 18 months
        - Interest saved: approximately Rs. 2.8 lakhs
        Always request updated amortization schedule after prepayment.
        """,
        "metadata": {"category": "policy_chunk", "subcategory": "prepayment", "loan_type": "home_loan", "version": "2024"}
    },

    {
        "id": "chunk_002",
        "text": """
        LOAN AGAINST FIXED DEPOSIT (FD) — QUICK GUIDE

        Loan against FD is the cheapest form of borrowing available.
        FD is pledged as collateral — no separate credit check required.

        FEATURES:
        Loan amount: Up to 90-95% of FD value
        Interest rate: FD rate + 1% to 2% (example: FD at 7% = loan at 8-9%)
        Tenure: Up to remaining FD tenure
        Processing: Same day — within hours
        CIBIL check: Not required
        Prepayment: No charges
        FD continues to earn interest during loan period

        ELIGIBILITY:
        Must have FD with the same bank
        FD must be in individual name (not minor or NRE FD for resident Indians)
        Minimum FD amount: Rs. 10,000

        BEST USED FOR:
        Emergency funds without breaking FD prematurely
        Avoiding premature FD penalty (typically 1% penalty vs 1-2% loan cost)
        Short-term cash requirement with existing FD investment

        IMPORTANT:
        If loan not repaid, bank will adjust outstanding from FD maturity amount
        FD cannot be withdrawn during loan period
        Multiple loans against same FD not allowed
        """,
        "metadata": {"category": "policy_chunk", "subcategory": "fd_loan", "loan_type": "fd_loan", "version": "2024"}
    },

    {
        "id": "chunk_003",
        "text": """
        HOME LOAN TOP-UP — POLICY AND ELIGIBILITY

        A top-up loan is an additional loan on your existing home loan.
        No need for fresh property valuation or new mortgage.

        ELIGIBILITY FOR TOP-UP LOAN:
        - Minimum 12 months of regular EMI payment on existing home loan
        - No missed or delayed EMI payments in last 12 months
        - CIBIL score must still meet minimum criteria (700+)
        - Income must support additional EMI
        - Property value must support higher LTV

        TOP-UP LOAN FEATURES:
        Interest rate: Slightly higher than existing home loan rate (0.5-1% higher)
        Tenure: Can extend to remaining home loan tenure (up to 30 years total)
        Maximum amount: Up to 70% of current property value minus outstanding loan
        Processing fee: 0.5% of top-up amount
        Processing time: Faster than fresh loan (5-7 working days)
        Purpose: Any purpose (no restriction like home loan)

        EXAMPLE:
        Current property value: Rs. 80 lakhs
        Outstanding home loan: Rs. 30 lakhs
        Maximum LTV (70%): Rs. 56 lakhs
        Available for top-up: Rs. 56 - 30 = Rs. 26 lakhs

        TAX BENEFIT ON TOP-UP:
        If used for home improvement/construction: Interest deductible under Section 24B
        If used for other purposes: No tax benefit
        Maintain documentation of purpose for tax benefit eligibility
        """,
        "metadata": {"category": "policy_chunk", "subcategory": "top_up_loan", "loan_type": "home_loan", "version": "2024"}
    },

    {
        "id": "chunk_004",
        "text": """
        NRI HOME LOAN — SPECIAL GUIDELINES

        Non-Resident Indians (NRIs) can avail home loans to purchase property in India.

        ELIGIBLE NRI PROFILES:
        - NRI (Non-Resident Indian): Indian citizen residing abroad
        - PIO (Person of Indian Origin): Foreign citizen of Indian origin
        - OCI (Overseas Citizen of India): Foreign citizen with OCI card

        ELIGIBILITY CRITERIA:
        Age: 21 to 60 years
        Minimum income: USD 1,000/month (or equivalent in foreign currency)
        Employment: Minimum 2 years abroad (salaried) or 3 years (self-employed)
        CIBIL: Indian CIBIL score if past credit history in India

        ADDITIONAL DOCUMENTS FOR NRI:
        - Valid Indian passport
        - Valid visa and residence permit of country of residence
        - Employment contract or work permit
        - Foreign bank statements for last 6 months
        - NRE/NRO account statement (Indian bank account)
        - Power of attorney in favor of Indian resident (for signing documents)

        LOAN FEATURES FOR NRI:
        Loan amount: Up to Rs. 5 crore
        LTV ratio: Up to 80% of property value
        Interest rate: Same as resident Indian rates
        Repayment: Must be through NRE/NRO account or foreign inward remittance
        EMI cannot be paid from rental income of same property
        Tenure: Up to 30 years (or retirement age, whichever is earlier)

        POWER OF ATTORNEY:
        NRI must execute POA in favor of Indian resident
        POA must be notarized and apostilled in country of residence
        POA holder can sign documents in India on NRI's behalf
        """,
        "metadata": {"category": "policy_chunk", "subcategory": "nri_loan", "loan_type": "home_loan", "version": "2024"}
    },

    {
        "id": "chunk_005",
        "text": """
        PRADHAN MANTRI AWAS YOJANA (PMAY) — CREDIT LINKED SUBSIDY SCHEME

        PMAY is a Government of India scheme providing interest subsidy on home loans
        to make housing affordable for economically weaker sections and middle-income groups.

        CATEGORIES AND SUBSIDY:

        EWS (Economically Weaker Section):
        Annual income: Up to Rs. 3 lakhs
        Interest subsidy: 6.5% on loan up to Rs. 6 lakhs
        Maximum subsidy amount: Rs. 2,67,280
        Property area: Maximum 30 sq. meters carpet area

        LIG (Lower Income Group):
        Annual income: Rs. 3 lakhs to Rs. 6 lakhs
        Interest subsidy: 6.5% on loan up to Rs. 6 lakhs
        Maximum subsidy amount: Rs. 2,67,280
        Property area: Maximum 60 sq. meters carpet area

        MIG-I (Middle Income Group I):
        Annual income: Rs. 6 lakhs to Rs. 12 lakhs
        Interest subsidy: 4% on loan up to Rs. 9 lakhs
        Maximum subsidy amount: Rs. 2,35,068
        Property area: Maximum 160 sq. meters carpet area

        MIG-II (Middle Income Group II):
        Annual income: Rs. 12 lakhs to Rs. 18 lakhs
        Interest subsidy: 3% on loan up to Rs. 12 lakhs
        Maximum subsidy amount: Rs. 2,30,156
        Property area: Maximum 200 sq. meters carpet area

        HOW SUBSIDY WORKS:
        Subsidy credited upfront to loan account, reducing outstanding principal
        Net present value of subsidy calculated at 9% discount rate
        Subsidy directly reduces loan amount — effectively reducing EMI

        ELIGIBILITY CONDITIONS:
        First-time home buyer only
        No pucca house in any family member's name anywhere in India
        Property must be in name of woman (mandatory for EWS/LIG)
        Must apply before purchasing property
        """,
        "metadata": {"category": "policy_chunk", "subcategory": "pmay_scheme", "loan_type": "home_loan", "version": "2024"}
    },

    {
        "id": "chunk_006",
        "text": """
        LOAN REPAYMENT MODES — COMPLETE GUIDE

        Banks offer multiple modes for EMI payment. Choose the most convenient one.

        1. ECS (Electronic Clearing System) / NACH (National Automated Clearing House):
        Most common mode. Auto-debit from bank account on EMI due date.
        Setup: Submit NACH mandate form with cancelled cheque.
        Ensure sufficient balance on due date to avoid bounce charges.
        Change: Submit new mandate 30 days before required change date.

        2. POST-DATED CHEQUES (PDC):
        Provide cheques dated for each EMI due date for entire tenure.
        Bank presents cheque on due date.
        Disadvantage: Need to provide large number of cheques.
        Rarely used now — ECS/NACH preferred.

        3. STANDING INSTRUCTION (SI):
        Available if loan account and savings account in same bank.
        Auto-transfer from savings to loan account.
        Most convenient for same-bank customers.

        4. ONLINE PAYMENT (Net Banking / Mobile App):
        Manual payment through bank's internet banking or mobile app.
        Transfer exact EMI amount to loan account number.
        Remember: Must be done on or before due date.
        Risk: Easy to forget — ECS is safer.

        5. NEFT/RTGS:
        Transfer from any bank to loan account via NEFT/RTGS.
        Use loan account number and bank's IFSC code.
        Useful for one-time payments or prepayments.
        NEFT available 24x7, RTGS for amounts above Rs. 2 lakhs.

        6. CASH PAYMENT AT BRANCH:
        Walk into branch and pay EMI in cash or by DD.
        Not recommended for regular EMIs — ECS more efficient.

        IMPORTANT: Always get receipt for all payments.
        Keep payment records for at least 2 years after loan closure.
        """,
        "metadata": {"category": "policy_chunk", "subcategory": "repayment_modes", "loan_type": "all", "version": "2024"}
    },

]

print(f"Total extended banking documents: {len(EXTENDED_BANKING_DOCUMENTS)}")
print("\nCategories:")
cats = {}
for d in EXTENDED_BANKING_DOCUMENTS:
    c = d["metadata"]["category"]
    cats[c] = cats.get(c, 0) + 1
for c, n in cats.items():
    print(f"  • {c}: {n} doc(s)")
