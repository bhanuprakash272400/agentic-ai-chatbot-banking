"""
banking_data.py
Unstructured banking domain data for Loan Claims Chatbot RAG ingestion.
Covers: Home Loan, Personal Loan, Car Loan, Gold Loan, Education Loan,
        Business Loan, Claim Process, EMI, Grievance, Fraud, KYC, etc.
"""

BANKING_DOCUMENTS = [

    # ── HOME LOAN ─────────────────────────────────────────────────────────────

    {
        "id": "hl_001",
        "text": """
        HOME LOAN OVERVIEW AND ELIGIBILITY CRITERIA

        A home loan is a secured loan provided by banks and financial institutions
        to help individuals purchase, construct, or renovate a residential property.
        The property itself serves as collateral for the loan.

        ELIGIBILITY CRITERIA FOR SALARIED INDIVIDUALS:
        - Minimum age: 21 years at the time of loan application
        - Maximum age: 65 years at the time of loan maturity
        - Minimum monthly income: Rs. 25,000 per month (net take-home)
        - Minimum work experience: 2 years total, with at least 6 months in current organization
        - Minimum CIBIL score: 700 and above
        - Loan-to-Value (LTV) ratio: Up to 80% of property market value
        - Maximum loan tenure: 30 years
        - Debt-to-Income ratio: EMI should not exceed 50% of monthly net income

        ELIGIBILITY CRITERIA FOR SELF-EMPLOYED INDIVIDUALS:
        - Minimum age: 25 years
        - Maximum age: 70 years at loan maturity
        - Minimum annual income: Rs. 3,00,000 per annum (as per ITR)
        - Business vintage: Minimum 3 years in same business
        - Minimum CIBIL score: 700
        - ITR filing: Mandatory for last 3 years

        LOAN AMOUNT:
        - Minimum: Rs. 5,00,000
        - Maximum: Rs. 10,00,00,000 (10 crore) depending on income and property value
        - Up to 80% of property value for loans above Rs. 75 lakhs
        - Up to 85% of property value for loans up to Rs. 75 lakhs
        - Up to 90% of property value for loans up to Rs. 30 lakhs
        """,
        "metadata": {"category": "home_loan", "subcategory": "eligibility", "loan_type": "home_loan"}
    },

    {
        "id": "hl_002",
        "text": """
        HOME LOAN INTEREST RATES AND TYPES

        TYPES OF INTEREST RATES:
        1. FLOATING RATE HOME LOAN:
           - Rate linked to RBI Repo Rate (External Benchmark Lending Rate - EBLR)
           - Current rate: 8.50% to 9.75% per annum (varies by credit profile)
           - Rate changes with RBI policy decisions
           - No prepayment charges applicable
           - Recommended for long tenure loans

        2. FIXED RATE HOME LOAN:
           - Rate fixed for initial 2-5 years, then converts to floating
           - Current rate: 9.25% to 10.50% per annum
           - Prepayment charge: 2% on outstanding principal for first 3 years
           - Suitable for customers expecting rate hike

        INTEREST RATE BASED ON CREDIT SCORE:
        - CIBIL 750 and above: Best rate (8.50% onwards)
        - CIBIL 700-749: Standard rate (8.75% onwards)
        - CIBIL 650-699: Higher rate (9.25% onwards)
        - Below CIBIL 650: Loan may be rejected or require co-applicant

        PROCESSING FEES:
        - 0.5% to 1% of loan amount
        - Minimum: Rs. 5,000
        - Maximum: Rs. 50,000
        - GST applicable on processing fees: 18%
        - Non-refundable once application is processed
        """,
        "metadata": {"category": "home_loan", "subcategory": "interest_rates", "loan_type": "home_loan"}
    },

    {
        "id": "hl_003",
        "text": """
        HOME LOAN DOCUMENTS REQUIRED

        FOR SALARIED APPLICANTS:
        Identity Proof (any one):
        - Aadhaar Card
        - PAN Card (mandatory)
        - Passport
        - Voter ID Card
        - Driving License

        Address Proof (any one):
        - Aadhaar Card
        - Utility Bills (electricity, water, gas - not older than 3 months)
        - Bank Statement with address
        - Passport

        Income Documents:
        - Latest 3 months salary slips
        - Form 16 for last 2 years
        - Bank statements for last 6 months (salary account)
        - Employment letter / appointment letter

        FOR SELF-EMPLOYED APPLICANTS:
        - PAN Card (mandatory)
        - Aadhaar Card
        - ITR with computation for last 3 years
        - CA certified balance sheet and P&L for last 3 years
        - Business registration certificate
        - GST registration certificate (if applicable)
        - Bank statements for last 12 months (business account)
        - Partnership deed / MOA / AOA (as applicable)

        PROPERTY DOCUMENTS:
        - Sale deed / Agreement to sell
        - Property title documents (chain of title for last 30 years)
        - Encumbrance certificate
        - Approved building plan
        - Occupancy certificate (for ready property)
        - Property tax receipts
        - NOC from society/builder
        - Valuation report from bank-approved valuer

        ADDITIONAL DOCUMENTS:
        - Passport-size photographs (4 copies)
        - Completely filled loan application form
        - Cheque for processing fee
        """,
        "metadata": {"category": "home_loan", "subcategory": "documents", "loan_type": "home_loan"}
    },

    {
        "id": "hl_004",
        "text": """
        HOME LOAN APPLICATION AND DISBURSEMENT PROCESS

        STAGE 1 - APPLICATION SUBMISSION (Day 1):
        Customer submits completed loan application form with all required documents
        at the branch or through online portal. Application Reference Number (ARN)
        is generated immediately. Customer receives SMS and email confirmation
        with ARN for future tracking.

        STAGE 2 - DOCUMENT VERIFICATION (Day 2-3):
        Bank's loan processing team verifies all submitted documents for
        authenticity, completeness, and compliance. Any discrepancies or missing
        documents are communicated to the customer within 48 hours.
        Customer must provide additional documents within 7 working days.

        STAGE 3 - CREDIT ASSESSMENT (Day 3-5):
        CIBIL score check and credit history analysis. Assessment of income,
        existing EMIs, debt-to-income ratio. Evaluation of employment stability
        and repayment capacity. Legal and technical verification of property initiated.

        STAGE 4 - PROPERTY VALUATION AND LEGAL CHECK (Day 5-10):
        Bank-appointed valuer visits property and submits valuation report.
        Legal team verifies property title, ownership, and encumbrance.
        Search for any existing loans or disputes on the property.
        Minimum property valuation time: 5 working days.

        STAGE 5 - LOAN SANCTION (Day 10-15):
        Credit committee reviews application and approves loan amount.
        Sanction letter issued with approved amount, interest rate, tenure, and EMI.
        Customer must accept sanction letter within 30 days.
        Sanction letter validity: 3 months from date of issue.

        STAGE 6 - LOAN AGREEMENT EXECUTION (Day 15-18):
        Customer signs loan agreement and mortgage deed.
        Stamp duty and registration charges paid by customer.
        Post-dated cheques or ECS mandate collected.
        Insurance policy (home loan protection plan) recommended.

        STAGE 7 - LOAN DISBURSEMENT (Day 18-21):
        For ready property: Full amount disbursed directly to seller/builder.
        For under-construction property: Disbursement in stages as per
        construction progress. Amount credited to seller's account.
        Customer receives disbursement confirmation via SMS and email.

        TOTAL PROCESSING TIME:
        - Ready property: 15-21 working days
        - Under-construction: 21-30 working days
        - Balance transfer cases: 10-15 working days
        """,
        "metadata": {"category": "home_loan", "subcategory": "process", "loan_type": "home_loan"}
    },

    # ── PERSONAL LOAN ─────────────────────────────────────────────────────────

    {
        "id": "pl_001",
        "text": """
        PERSONAL LOAN - COMPLETE GUIDE

        A personal loan is an unsecured loan (no collateral required) provided
        for personal financial needs such as medical emergencies, wedding expenses,
        travel, home renovation, debt consolidation, or any other personal purpose.

        ELIGIBILITY CRITERIA:
        FOR SALARIED INDIVIDUALS:
        - Age: 21 to 60 years
        - Minimum monthly income: Rs. 20,000 (metro cities), Rs. 15,000 (other cities)
        - Minimum CIBIL score: 720
        - Minimum work experience: 1 year total, 3 months in current job
        - Employer category: Government, PSU, MNC, or listed private company preferred

        FOR SELF-EMPLOYED INDIVIDUALS:
        - Age: 25 to 65 years
        - Minimum annual income: Rs. 2,40,000 as per ITR
        - Business vintage: Minimum 2 years
        - Minimum CIBIL score: 720
        - Must file ITR for at least 2 years

        LOAN DETAILS:
        - Minimum loan amount: Rs. 50,000
        - Maximum loan amount: Rs. 40,00,000 (40 lakhs)
        - Interest rate: 10.50% to 24% per annum
        - Loan tenure: 12 months to 60 months (1 to 5 years)
        - Processing fee: 1% to 3% of loan amount + GST
        - No collateral or guarantor required
        - Disbursement: Within 24-72 hours of approval
        - Instant personal loan available for pre-approved customers

        PURPOSES ALLOWED:
        - Medical emergency
        - Wedding expenses
        - Home renovation
        - Travel and vacation
        - Education expenses
        - Debt consolidation
        - Purchase of consumer durables
        - Any other personal purpose (no business use)
        """,
        "metadata": {"category": "personal_loan", "subcategory": "overview", "loan_type": "personal_loan"}
    },

    {
        "id": "pl_002",
        "text": """
        PERSONAL LOAN REJECTION REASONS AND HOW TO IMPROVE ELIGIBILITY

        TOP REASONS FOR PERSONAL LOAN REJECTION:

        1. LOW CIBIL SCORE (Below 700):
        Credit score reflects your credit history and repayment behavior.
        Late payments, defaults, or high credit utilization reduce CIBIL score.
        How to improve: Pay all EMIs on time, reduce credit card outstanding,
        avoid multiple loan applications simultaneously. Score improvement
        takes minimum 6-12 months.

        2. INSUFFICIENT INCOME:
        Monthly EMI should not exceed 40-50% of net monthly income.
        If existing EMIs plus new EMI exceeds 50% of income, loan gets rejected.
        How to improve: Add co-applicant with income, reduce existing EMIs,
        apply for lower loan amount.

        3. HIGH DEBT-TO-INCOME RATIO:
        If you already have multiple loans (home loan, car loan, credit cards),
        the bank may consider you over-leveraged.
        How to improve: Close some existing loans before applying.

        4. JOB INSTABILITY:
        Frequent job changes or employment in non-preferred sectors.
        How to improve: Complete minimum tenure in current job (6 months minimum).

        5. INCOMPLETE DOCUMENTATION:
        Missing or incorrect documents cause rejection.
        How to improve: Submit all required documents correctly before applying.

        6. AGE CRITERIA NOT MET:
        Below 21 or above 60 years for salaried, above 65 for self-employed.

        7. LOAN ENQUIRY OVERLOAD:
        Multiple loan applications in short period show credit hungry behavior.
        Each inquiry reduces CIBIL score by 5-10 points.
        How to improve: Wait 6 months between applications.

        APPEAL PROCESS AFTER REJECTION:
        - Customer can appeal within 30 days of rejection
        - Submit appeal letter with supporting documents addressing rejection reason
        - Appeal reviewed by senior credit committee within 10 working days
        - Fresh application allowed after 90 days if appeal also rejected
        """,
        "metadata": {"category": "personal_loan", "subcategory": "rejection", "loan_type": "personal_loan"}
    },

    # ── CAR LOAN ──────────────────────────────────────────────────────────────

    {
        "id": "cl_001",
        "text": """
        CAR LOAN / AUTO LOAN - COMPLETE INFORMATION

        ELIGIBILITY:
        - Salaried: Age 21-65, minimum salary Rs. 15,000/month, CIBIL 680+
        - Self-employed: Age 25-65, minimum income Rs. 1,80,000/year, CIBIL 680+
        - NRI customers eligible with additional documentation

        LOAN FEATURES:
        - New car loan: Up to 90% of ex-showroom price or on-road price
        - Used car loan: Up to 80% of valuation (car not older than 10 years)
        - Minimum loan amount: Rs. 1,00,000
        - Maximum loan amount: No upper limit (depends on car value and income)
        - Interest rate (new car): 8.50% to 14% per annum
        - Interest rate (used car): 12% to 18% per annum
        - Tenure (new car): 12 to 84 months (1 to 7 years)
        - Tenure (used car): 12 to 60 months (1 to 5 years)
        - Processing fee: 0.5% to 1% of loan amount, minimum Rs. 1,500

        DOWN PAYMENT REQUIREMENT:
        - New car: Minimum 10% of on-road price
        - Used car: Minimum 20% of vehicle valuation

        DOCUMENTS FOR CAR LOAN:
        - PAN Card and Aadhaar Card
        - Salary slips (3 months) or ITR (2 years for self-employed)
        - Bank statements (6 months)
        - Car quotation from authorized dealer
        - Driving license (optional but preferred)
        - Form 60/61 if PAN not available

        INSURANCE REQUIREMENT:
        - Comprehensive motor insurance mandatory
        - Bank to be added as hypothecation in RC book
        - Insurance must be renewed annually throughout loan tenure

        DISBURSEMENT:
        - Loan amount directly disbursed to car dealer/seller
        - RC book with hypothecation to bank within 30 days of delivery
        """,
        "metadata": {"category": "car_loan", "subcategory": "overview", "loan_type": "car_loan"}
    },

    # ── EDUCATION LOAN ────────────────────────────────────────────────────────

    {
        "id": "el_001",
        "text": """
        EDUCATION LOAN - GUIDELINES AND POLICY

        ELIGIBILITY:
        - Student must be Indian national
        - Admission to recognized college/university in India or abroad
        - Age: Generally 16 to 35 years
        - Co-applicant (parent/guardian) mandatory
        - Minimum academic performance: 50% in last qualifying exam

        LOAN COVERAGE - EXPENSES COVERED:
        - Tuition fees and college/university fees
        - Examination, library, and laboratory fees
        - Purchase of books, equipment, instruments, uniforms
        - Caution deposit and building fund (refundable)
        - Travel expenses for studies abroad
        - Laptop/computer if required for the course
        - Study tours and project work expenses
        - Hostel/accommodation charges

        LOAN LIMITS:
        - For studies in India: Up to Rs. 10,00,000 (10 lakhs)
        - For studies abroad: Up to Rs. 20,00,000 (20 lakhs)
        - Premier institutes (IIT, IIM, AIIMS): Up to Rs. 40,00,000
        - Loans above Rs. 7.5 lakhs require collateral security

        INTEREST RATES:
        - Up to Rs. 4 lakhs: 10.5% to 12% per annum
        - Rs. 4 lakhs to Rs. 7.5 lakhs: 11% to 13% per annum
        - Above Rs. 7.5 lakhs: 11.5% to 13.5% per annum
        - 0.5% concession for girl students
        - 1% concession if interest paid during moratorium period

        REPAYMENT:
        - Moratorium period: Course duration + 6 months (or 1 year after getting job)
        - Repayment tenure: Up to 15 years after moratorium
        - Simple interest during moratorium period
        - Government subsidy available for students from economically weaker sections

        TAX BENEFIT:
        - Interest paid on education loan eligible for deduction under Section 80E
        - No maximum limit on deduction
        - Available for 8 consecutive years
        """,
        "metadata": {"category": "education_loan", "subcategory": "overview", "loan_type": "education_loan"}
    },

    # ── GOLD LOAN ─────────────────────────────────────────────────────────────

    {
        "id": "gl_001",
        "text": """
        GOLD LOAN - INSTANT LIQUIDITY AGAINST GOLD

        Gold loan is a secured loan where customers pledge their gold ornaments
        or coins as collateral to get instant funds from the bank.

        ELIGIBILITY:
        - Age: 18 to 70 years
        - Any Indian resident (salaried, self-employed, farmer, housewife, student)
        - No minimum income requirement
        - No CIBIL score requirement
        - Gold purity: Minimum 18 karat to 24 karat

        LOAN FEATURES:
        - Loan amount: Rs. 5,000 to Rs. 1,00,00,000 (1 crore)
        - Loan-to-Value (LTV): Up to 75% of gold market value
        - Interest rate: 7% to 17% per annum
        - Tenure: 3 months to 36 months
        - Processing time: Within 30-60 minutes
        - No processing fee for loans up to Rs. 25,000

        GOLD ACCEPTED:
        - Gold ornaments (necklaces, bangles, rings, earrings, etc.)
        - Gold coins issued by banks (up to 50 grams)
        - Gold bars NOT accepted
        - Stones embedded in ornaments are not valued

        REPAYMENT OPTIONS:
        1. Regular EMI: Pay principal + interest monthly
        2. Bullet repayment: Pay principal + interest at end of tenure
        3. Interest-only EMI: Pay only interest monthly, principal at end
        4. Overdraft facility: Pay interest only on amount used

        GOLD SAFETY:
        - Gold stored in bank's secure vault with insurance
        - Customer receives detailed receipt for pledged gold
        - Gold returned within 24 hours of loan closure

        DOCUMENTS REQUIRED:
        - Aadhaar Card and PAN Card
        - Passport-size photograph
        - Gold ornaments for valuation
        - Address proof (if Aadhaar not updated)
        """,
        "metadata": {"category": "gold_loan", "subcategory": "overview", "loan_type": "gold_loan"}
    },

    # ── BUSINESS LOAN ─────────────────────────────────────────────────────────

    {
        "id": "bl_001",
        "text": """
        BUSINESS LOAN AND MSME LOAN POLICY

        Business loans are provided to entrepreneurs, MSMEs, and corporates
        for working capital, business expansion, equipment purchase, or
        other business-related financial needs.

        TYPES OF BUSINESS LOANS:
        1. Working Capital Loan: For day-to-day business operations
        2. Term Loan: For asset purchase, expansion, or long-term investment
        3. Overdraft Facility: Credit limit for business operations
        4. Letter of Credit: For import/export businesses
        5. MSME Loan: Specifically for micro, small, medium enterprises
        6. Mudra Loan: Government-backed loan for small businesses

        MUDRA LOAN CATEGORIES:
        - Shishu: Up to Rs. 50,000 (for new businesses)
        - Kishore: Rs. 50,001 to Rs. 5,00,000 (for growing businesses)
        - Tarun: Rs. 5,00,001 to Rs. 10,00,000 (for established businesses)

        ELIGIBILITY:
        - Business vintage: Minimum 2 years (3 years for higher amounts)
        - Annual turnover: Minimum Rs. 10 lakhs
        - Profitability: Business must show profit for last 2 years
        - CIBIL score: Business and promoter score both considered
        - GST registration mandatory for loans above Rs. 20 lakhs
        - Minimum promoter age: 21 years, Maximum: 70 years

        LOAN AMOUNT AND RATES:
        - Minimum: Rs. 1,00,000
        - Maximum: Rs. 50,00,00,000 (50 crore) for large businesses
        - Interest rate: 10% to 22% depending on risk profile
        - Processing fee: 1% to 2% of loan amount

        COLLATERAL:
        - Up to Rs. 10 lakhs: Collateral free under CGTSME scheme
        - Above Rs. 10 lakhs: Property, machinery, or other assets as collateral
        - Personal guarantee of promoters mandatory
        """,
        "metadata": {"category": "business_loan", "subcategory": "overview", "loan_type": "business_loan"}
    },

    # ── EMI AND REPAYMENT ─────────────────────────────────────────────────────

    {
        "id": "emi_001",
        "text": """
        EMI CALCULATION, REPAYMENT POLICIES AND PREPAYMENT RULES

        EMI (Equated Monthly Installment) is the fixed monthly payment made
        by a borrower to the lender to repay the loan over the tenure period.

        EMI FORMULA:
        EMI = P × r × (1+r)^n / ((1+r)^n - 1)
        Where:
        P = Principal loan amount
        r = Monthly interest rate (Annual rate / 12 / 100)
        n = Number of monthly installments (tenure in months)

        EMI EXAMPLES:
        - Rs. 10,00,000 at 8.5% for 10 years = EMI of Rs. 12,399
        - Rs. 10,00,000 at 8.5% for 20 years = EMI of Rs. 8,678
        - Rs. 10,00,000 at 8.5% for 30 years = EMI of Rs. 7,689
        - Rs. 5,00,000 personal loan at 12% for 3 years = EMI of Rs. 16,607
        - Rs. 8,00,000 car loan at 9% for 5 years = EMI of Rs. 16,607

        PREPAYMENT POLICY:
        Home Loans (Floating Rate): No prepayment charges (RBI mandate)
        Home Loans (Fixed Rate): 2% on outstanding amount within first 3 years
        Personal Loans: 2% to 5% prepayment charge (varies by bank)
        Car Loans: 1% to 5% prepayment charge
        Education Loans: No prepayment charges
        Gold Loans: No prepayment charges

        PART-PREPAYMENT RULES:
        - Minimum part-prepayment amount: Rs. 50,000
        - Maximum 2 part-prepayments allowed per year (some banks)
        - Benefits: Reduces tenure (recommended) or reduces EMI

        LOAN RESTRUCTURING:
        - Available for customers facing financial hardship
        - Tenure extension up to 5 years additional
        - EMI reduction by extending tenure
        - 3-6 month EMI moratorium available in genuine cases
        - Credit score impact: Loan restructuring reflects in CIBIL

        BALANCE TRANSFER:
        - Transfer existing high-interest loan to lower interest rate bank
        - Minimum 12 EMIs paid in current bank required
        - Processing fee applicable at new bank
        - CIBIL check done by new bank
        - Saves significant interest over remaining tenure

        EMI BOUNCE CHARGES:
        - First bounce: Rs. 500 to Rs. 1,000 + GST
        - Subsequent bounces: Rs. 1,000 to Rs. 2,000 + GST
        - 3 consecutive bounces may lead to loan being marked NPA
        """,
        "metadata": {"category": "emi_repayment", "subcategory": "policy", "loan_type": "all"}
    },

    # ── CLAIM STATUS ──────────────────────────────────────────────────────────

    {
        "id": "cs_001",
        "text": """
        LOAN CLAIM STATUS TRACKING AND MANAGEMENT

        Every loan application is assigned a unique Application Reference Number (ARN)
        upon submission. Customers can track their loan claim status using this ARN
        through the bank's website, mobile app, or by calling customer care.

        LOAN CLAIM STATUS TYPES AND MEANINGS:

        STATUS: APPLICATION_RECEIVED
        Meaning: Application successfully submitted and ARN generated.
        Next step: Documents will be verified within 48 hours.
        Customer action: Keep original documents ready for verification.

        STATUS: DOCUMENTS_UNDER_REVIEW
        Meaning: Bank team is verifying submitted documents.
        Expected time: 2-3 working days.
        Customer action: Respond immediately to any document queries.

        STATUS: CREDIT_ASSESSMENT_IN_PROGRESS
        Meaning: CIBIL check and income assessment being done.
        Expected time: 2-3 working days.
        Customer action: No action needed, wait for update.

        STATUS: LEGAL_TECHNICAL_VERIFICATION
        Meaning: Property valuation and legal check in progress (for home loans).
        Expected time: 5-7 working days.
        Customer action: Ensure property owner is available for valuer visit.

        STATUS: ADDITIONAL_DOCUMENTS_REQUIRED
        Meaning: Bank needs more documents or clarification.
        Customer action: Submit requested documents within 7 working days.
        Note: Non-submission will lead to application cancellation.

        STATUS: SANCTIONED
        Meaning: Loan approved and sanction letter ready.
        Customer action: Accept sanction letter within 30 days.
        Next step: Proceed to loan agreement signing.

        STATUS: SANCTION_ACCEPTED
        Meaning: Customer accepted sanction terms.
        Next step: Sign loan agreement and mortgage documents.

        STATUS: DISBURSEMENT_IN_PROCESS
        Meaning: Loan amount being processed for transfer.
        Expected time: 1-3 working days.
        Customer action: Ensure recipient bank account details are correct.

        STATUS: DISBURSED
        Meaning: Loan amount successfully transferred.
        Customer action: Confirm receipt. First EMI due on specified date.

        STATUS: REJECTED
        Meaning: Application declined due to eligibility or risk criteria.
        Customer action: Check rejection reason letter. Can appeal within 30 days.

        STATUS: CANCELLED
        Meaning: Application cancelled (by customer or due to non-submission of docs).
        Customer action: Fresh application required.

        HOW TO TRACK STATUS:
        - Online portal: www.bank.com/loan-status with ARN and date of birth
        - Mobile app: Loans section → Track Application
        - SMS: Send LOANSTATUS <ARN> to 56161
        - Customer care: 1800-XXX-XXXX (toll-free, 24x7)
        - Branch visit: With ARN number and identity proof
        """,
        "metadata": {"category": "claim_status", "subcategory": "tracking", "loan_type": "all"}
    },

    # ── KYC AND COMPLIANCE ────────────────────────────────────────────────────

    {
        "id": "kyc_001",
        "text": """
        KYC (KNOW YOUR CUSTOMER) REQUIREMENTS FOR LOAN APPLICATIONS

        KYC is a mandatory regulatory requirement by RBI for all banking and
        financial transactions. Every loan applicant must complete KYC verification.

        KYC DOCUMENTS ACCEPTED:

        OFFICIALLY VALID DOCUMENTS (OVD) FOR IDENTITY PROOF:
        1. Aadhaar Card (most preferred - biometric verification)
        2. PAN Card (mandatory for loan above Rs. 50,000)
        3. Passport (also serves as address proof)
        4. Voter Identity Card
        5. Driving License
        6. NREGA Job Card with photograph

        ADDRESS PROOF DOCUMENTS:
        1. Aadhaar Card (if current address is updated)
        2. Passport (current address page)
        3. Driving License (current address)
        4. Utility bills - electricity, water, gas, telephone (not older than 3 months)
        5. Bank account statement (not older than 3 months)
        6. Registered rent agreement
        7. Property tax receipt

        VIDEO KYC (V-KYC):
        - Available for existing bank customers
        - Conducted via bank's secure video platform
        - Customer shows original documents to camera
        - Reduces branch visit requirement
        - Available from 9 AM to 7 PM on working days

        AADHAR-BASED E-KYC:
        - Instant KYC using Aadhaar OTP authentication
        - No physical documents required
        - Customer consent mandatory for Aadhaar data sharing
        - Available for digital loan applications

        KYC RENEWAL:
        - Low risk customers: Every 10 years
        - Medium risk customers: Every 8 years
        - High risk customers: Every 2 years
        - Bank will notify customer before KYC expiry

        FOREIGN NATIONALS AND NRI:
        - Passport mandatory
        - Visa and residence permit required
        - Additional documents for country of residence
        - OCI/PIO card acceptable for Indian-origin customers
        """,
        "metadata": {"category": "kyc_compliance", "subcategory": "kyc", "loan_type": "all"}
    },

    # ── GRIEVANCE AND ESCALATION ──────────────────────────────────────────────

    {
        "id": "gr_001",
        "text": """
        CUSTOMER GRIEVANCE REDRESSAL POLICY FOR LOAN CUSTOMERS

        The bank is committed to providing the highest level of service to loan
        customers. If a customer is dissatisfied with any aspect of loan service,
        they can raise a complaint through the following channels:

        LEVEL 1 - CUSTOMER CARE (First Point of Contact):
        - Toll-free number: 1800-XXX-XXXX (available 24x7)
        - Email: loansupport@bank.com
        - Live chat on bank website and mobile app
        - Expected resolution: Within 3 working days
        - Complaint ID generated for tracking

        LEVEL 2 - BRANCH MANAGER:
        - Visit nearest branch with complaint ID and documents
        - Write to Branch Manager with complaint details
        - Expected resolution: Within 5 working days
        - Suitable for complex disputes requiring document verification

        LEVEL 3 - NODAL OFFICER / GRIEVANCE REDRESSAL OFFICER:
        - Contact only if Level 1 and Level 2 unsatisfactory
        - Email: nodalofficer@bank.com
        - Write to: Nodal Officer, Loans Division, Head Office
        - Expected resolution: Within 7 working days
        - Final internal escalation before external bodies

        LEVEL 4 - BANKING OMBUDSMAN (External):
        - Approach RBI's Banking Ombudsman if bank fails to resolve in 30 days
        - Website: https://cms.rbi.org.in
        - No fee for filing complaint with Ombudsman
        - Covers disputes related to loan sanctioning, disbursement, charges, etc.

        COMMON LOAN GRIEVANCES HANDLED:
        - Delay in loan processing or disbursement
        - Wrong interest rate applied
        - Unauthorized charges or fees
        - Incorrect EMI deduction
        - Delay in releasing mortgage documents after loan closure
        - Wrong information in credit bureau report
        - Unfair loan rejection without proper reason
        - Harassment by recovery agents (against RBI guidelines)

        RECOVERY AGENT COMPLAINTS:
        If any recovery agent behaves rudely or uses intimidation tactics,
        customer can immediately report to:
        - Bank's nodal officer
        - Local police station
        - RBI's complaint portal
        Recovery agents must follow RBI's Code of Conduct for collection.
        Bank is responsible for the conduct of its recovery agents.

        TURNAROUND TIME COMMITMENT:
        - Acknowledgment of complaint: Within 24 hours
        - SMS/Email confirmation with complaint reference number
        - Status updates every 3 days via SMS
        - Final resolution communicated in writing
        """,
        "metadata": {"category": "grievance", "subcategory": "redressal", "loan_type": "all"}
    },

    # ── INSURANCE AND PROTECTION ──────────────────────────────────────────────

    {
        "id": "ins_001",
        "text": """
        LOAN INSURANCE AND PROTECTION PLANS

        LOAN PROTECTION INSURANCE:
        Loan protection insurance (also called credit life insurance) ensures that
        the outstanding loan amount is repaid by the insurance company in case of
        the borrower's death or permanent disability during the loan tenure.

        HOME LOAN PROTECTION PLAN:
        - Coverage: Outstanding home loan amount
        - Premium: Single premium paid upfront (can be added to loan)
        - Coverage events: Death, permanent total disability
        - Optional coverage: Terminal illness, critical illness
        - Premium range: 0.5% to 2% of loan amount (depends on age, health)
        - Benefit: Family does not lose the house if borrower dies
        - Tax benefit: Premium deductible under Section 80C

        PERSONAL LOAN PROTECTION:
        - Coverage: Outstanding personal loan balance
        - Premium: Monthly premium deducted from EMI or paid separately
        - Coverage: Death and disability
        - Not mandatory but strongly recommended

        PROPERTY INSURANCE FOR HOME LOANS:
        - Insurance of the property structure is mandatory
        - Coverage: Fire, earthquake, flood, natural disasters
        - Customer can choose their own insurance provider
        - Bank's interest to be noted in the policy
        - Minimum coverage: Outstanding loan amount

        LIFE INSURANCE ASSIGNMENT:
        - Existing life insurance policy can be assigned to bank
        - Covers loan outstanding in case of borrower's death
        - Policy must have sufficient sum assured
        - Assignment released after loan closure

        CREDIT SHIELD INSURANCE:
        - Available with personal loans and car loans
        - Covers EMI for up to 12 months in case of job loss
        - Waiting period: 3 months after policy inception
        - Premium: Rs. 1,000 to Rs. 3,000 per year
        """,
        "metadata": {"category": "insurance", "subcategory": "loan_protection", "loan_type": "all"}
    },

    # ── CIBIL AND CREDIT SCORE ────────────────────────────────────────────────

    {
        "id": "cibil_001",
        "text": """
        CIBIL SCORE AND CREDIT REPORT - COMPLETE GUIDE FOR LOAN APPLICANTS

        CIBIL (Credit Information Bureau India Limited) score is a 3-digit number
        ranging from 300 to 900 that represents a person's creditworthiness.
        It is calculated based on credit history, repayment behavior, and
        credit utilization across all loans and credit cards.

        CIBIL SCORE RANGES AND THEIR IMPACT:
        - 750-900 (Excellent): Best interest rates, easy approval, high loan amounts
        - 700-749 (Good): Approved at standard rates, good eligibility
        - 650-699 (Fair): Approved with higher rates, may need co-applicant
        - 600-649 (Poor): Difficult to get loan, may get from NBFCs at high rates
        - Below 600 (Very Poor): Loan rejection likely, need to rebuild credit

        FACTORS AFFECTING CIBIL SCORE:
        1. Payment History (35% weightage): On-time EMI and credit card payments
        2. Credit Utilization (30% weightage): Credit card usage vs limit
        3. Credit Age (15% weightage): Length of credit history
        4. Credit Mix (10% weightage): Mix of secured and unsecured loans
        5. New Credit Inquiries (10% weightage): Multiple loan applications

        HOW TO IMPROVE CIBIL SCORE:
        - Pay all EMIs on due date without any delay
        - Keep credit card utilization below 30% of credit limit
        - Do not close old credit cards (reduces credit age)
        - Avoid multiple loan applications in short period
        - Check CIBIL report regularly for errors and dispute them
        - Clear any outstanding defaults or settlements
        - Maintain a healthy mix of secured and unsecured credit

        TIME TO IMPROVE SCORE:
        - Minor improvement: 3-6 months
        - Moderate improvement: 6-12 months
        - Significant improvement (from 600 to 750): 12-24 months

        FREE CIBIL SCORE CHECK:
        - Visit www.cibil.com for one free report per year
        - Check through bank's mobile app (free for account holders)
        - Third-party apps: PaisaBazaar, BankBazaar, etc.

        DISPUTE RESOLUTION FOR INCORRECT CIBIL ENTRIES:
        - Raise dispute on CIBIL website with proof
        - Resolution time: 30-45 days
        - Bank must update CIBIL within 30 days of loan closure
        - Wrongful entries can be corrected with proper documentation
        """,
        "metadata": {"category": "cibil_credit", "subcategory": "credit_score", "loan_type": "all"}
    },

    # ── LOAN CLOSURE AND NOC ──────────────────────────────────────────────────

    {
        "id": "lc_001",
        "text": """
        LOAN CLOSURE PROCESS AND NO OBJECTION CERTIFICATE (NOC)

        LOAN CLOSURE PROCEDURE:
        When a customer repays the full outstanding loan amount (either through
        regular EMIs completing the tenure or through prepayment), the loan
        account is closed and the customer is entitled to receive closure documents.

        STEPS FOR LOAN CLOSURE:

        STEP 1 - REQUEST FORECLOSURE STATEMENT:
        Customer requests foreclosure statement from bank which shows exact
        outstanding principal, accrued interest, and applicable charges.
        Statement validity: 7 to 15 days from date of issue.

        STEP 2 - PAYMENT OF OUTSTANDING AMOUNT:
        Pay the foreclosure amount through NEFT, RTGS, demand draft, or
        at bank branch. Retain payment proof/receipt.
        Prepayment charges applicable for certain loan types (see EMI policy).

        STEP 3 - LOAN ACCOUNT CLOSURE CONFIRMATION:
        Bank processes closure within 3-5 working days after payment receipt.
        Customer receives SMS and email confirmation of loan closure.
        Loan account status updated to "Closed" in bank records.

        STEP 4 - COLLECTION OF DOCUMENTS:
        For Home Loans and other secured loans, customer must collect:
        - Original property documents submitted at time of loan
        - No Objection Certificate (NOC)
        - Deed of reconveyance (for mortgage)
        - CIBIL/credit bureau update confirmation

        NO OBJECTION CERTIFICATE (NOC):
        - NOC confirms that customer has no outstanding dues
        - Issued within 7-15 working days of loan closure
        - NOC required for: Property sale, new loan from another bank,
          visa applications, legal purposes
        - Duplicate NOC available if original lost (charges apply)
        - NOC valid indefinitely (no expiry)

        CIBIL UPDATE AFTER CLOSURE:
        - Bank must update loan status to "Closed" in CIBIL within 30-45 days
        - Customer should verify CIBIL report after 45 days
        - If not updated, raise dispute with CIBIL with closure proof

        LIEN REMOVAL FOR CAR LOANS:
        - Bank sends endorsement letter to RTO for hypothecation removal
        - RC book updated with "Hypothecation Terminated" at RTO
        - Customer must visit RTO with bank's endorsement letter and RC book

        HOME LOAN CLOSURE CHECKLIST:
        ✓ Original sale deed and title documents
        ✓ Original mortgage deed with bank's cancellation
        ✓ All original documents submitted during processing
        ✓ NOC from bank on letterhead
        ✓ Form 35 (for RTO in case of car loan)
        ✓ CIBIL update within 45 days
        """,
        "metadata": {"category": "loan_closure", "subcategory": "noc_process", "loan_type": "all"}
    },

    # ── INTEREST RATE CHANGES AND RBI POLICY ─────────────────────────────────

    {
        "id": "rbi_001",
        "text": """
        RBI POLICY, REPO RATE AND IMPACT ON LOAN INTEREST RATES

        The Reserve Bank of India (RBI) is India's central bank that regulates
        monetary policy, including interest rates that affect all bank loans.

        KEY RBI RATES AND THEIR MEANING:

        REPO RATE:
        The rate at which RBI lends money to commercial banks.
        When repo rate increases: Home loan and other floating rate loan interest
        rates increase, leading to higher EMIs.
        When repo rate decreases: Loan interest rates decrease, benefiting borrowers.
        Current repo rate: 6.50% (as of latest RBI policy review)

        EXTERNAL BENCHMARK LENDING RATE (EBLR):
        Since October 2019, all new floating rate home loans are linked to RBI's
        repo rate. Banks add a spread (margin) to repo rate to determine EBLR.
        EBLR = Repo Rate + Bank's Spread + Risk Premium
        Any change in repo rate is passed on to borrowers within 3 months.

        MARGINAL COST OF FUNDS BASED LENDING RATE (MCLR):
        Used for loans sanctioned before October 2019.
        Reset frequency: 6 months to 1 year (as per loan agreement).
        MCLR changes are not immediate - they apply at next reset date.

        IMPACT OF RATE CHANGES ON EXISTING BORROWERS:
        When RBI increases repo rate by 0.25%:
        - EMI on Rs. 50 lakh home loan for 20 years increases by ~Rs. 850/month
        - Or tenure increases by ~6-8 months (if EMI kept same)
        Banks generally increase tenure first to avoid immediate EMI burden.

        CUSTOMER OPTIONS WHEN INTEREST RATES CHANGE:
        1. Accept higher EMI (loan closes on original date)
        2. Accept extended tenure (EMI remains same, loan takes longer)
        3. Make part-prepayment to reduce outstanding principal
        4. Balance transfer to bank offering lower rate

        INTEREST RATE RESET NOTIFICATION:
        Bank must notify customers in advance of any interest rate changes.
        Notification sent via SMS, email, and annual loan statement.
        Customer has right to switch from fixed to floating rate (and vice versa)
        at applicable conversion charges.
        """,
        "metadata": {"category": "rbi_policy", "subcategory": "interest_rates", "loan_type": "all"}
    },

    # ── FRAUD PREVENTION ──────────────────────────────────────────────────────

    {
        "id": "fr_001",
        "text": """
        LOAN FRAUD PREVENTION AND CUSTOMER SAFETY GUIDELINES

        TYPES OF LOAN FRAUDS TO BE AWARE OF:

        1. FAKE LOAN AGENTS:
        Fraudsters pose as bank agents offering easy loans with no documentation.
        They collect processing fees or security deposits and disappear.
        Red flag: Asking for cash payment or payment to personal account.
        Protection: Only deal with bank's official representatives. Verify
        agent ID through bank's official customer care number.

        2. PHISHING LOAN OFFERS:
        Fake emails/SMS claiming pre-approved loans at very low interest.
        Links redirect to fake websites to steal personal and banking information.
        Protection: Never click links in unsolicited SMS/email. Access bank
        only through official app or by typing URL directly.

        3. DOCUMENT FRAUD:
        Using fake income documents, fake property papers, or borrowed documents
        to obtain loans illegally. This is a criminal offense under IPC.
        Consequences: Criminal prosecution, immediate loan recall, CIBIL blacklisting.

        4. IDENTITY THEFT LOANS:
        Fraudsters use stolen Aadhaar, PAN, and personal details to apply for loans.
        Protection: Monitor CIBIL report regularly. Set Aadhaar lock on UIDAI website.
        Report immediately if unknown loan appears in CIBIL report.

        5. LOAN APP FRAUD:
        Unregulated lending apps offering instant loans that charge exorbitant interest
        and use illegal recovery methods.
        Protection: Only borrow from RBI-regulated banks and NBFCs.
        Check RBI's list of registered lenders.

        REPORTING LOAN FRAUD:
        - Bank's fraud helpline: 1800-XXX-FRAUD (toll-free)
        - Email: fraudalert@bank.com
        - Cybercrime portal: www.cybercrime.gov.in (for online fraud)
        - Local police station: For immediate action
        - RBI sachet portal: sachet.rbi.org.in (for unauthorized lending)

        WHAT BANK WILL NEVER ASK:
        - OTP or PIN through phone/email/SMS
        - Password or account credentials
        - Cash advance or security deposit for loan approval
        - Payment to personal bank account
        If anyone asks for these, it is definitely fraud. Report immediately.
        """,
        "metadata": {"category": "fraud_prevention", "subcategory": "customer_safety", "loan_type": "all"}
    },

    # ── LOAN RESTRUCTURING AND MORATORIUM ─────────────────────────────────────

    {
        "id": "rst_001",
        "text": """
        LOAN RESTRUCTURING, MORATORIUM AND FINANCIAL HARDSHIP SUPPORT

        Banks provide support to genuine customers facing temporary financial
        difficulties through various restructuring options.

        MORATORIUM (EMI HOLIDAY):
        A temporary suspension of EMI payments for a defined period.
        Interest continues to accrue during moratorium period.
        Available for: Job loss, medical emergency, natural disaster, business closure.

        MORATORIUM FEATURES:
        - Duration: 3 to 6 months (extensible in genuine cases)
        - Interest accrual: Simple interest during moratorium
        - Accrued interest: Added to outstanding principal after moratorium
        - CIBIL impact: If RBI-mandated, no negative impact; otherwise may reflect
        - Application: Written request with supporting documents

        LOAN RESTRUCTURING OPTIONS:
        1. TENURE EXTENSION:
           - Extend loan tenure to reduce monthly EMI
           - Maximum extension: 5 years beyond original tenure
           - Total tenure cap: 30 years for home loans
           - Results in higher total interest payment

        2. INTEREST RATE REDUCTION:
           - For genuinely distressed accounts
           - Requires approval from senior credit committee
           - Temporary reduction for 12-24 months

        3. PARTIAL PRINCIPAL WAIVER:
           - Rare, only for NPA (Non-Performing Asset) accounts
           - Requires extensive documentation and approval
           - One-time settlement option available

        4. EMI REDUCTION:
           - Combination of tenure extension and rate adjustment
           - Monthly payment reduced to manageable level

        DOCUMENTS FOR RESTRUCTURING REQUEST:
        - Written application explaining financial hardship
        - Job loss: Termination letter, separation letter
        - Medical emergency: Hospital bills, medical certificates
        - Business closure: CA certificate, GST cancellation
        - Income reduction proof: Latest salary slips, bank statements
        - Current income and expense statement

        WHAT HAPPENS TO ACCOUNT DURING RESTRUCTURING:
        - Loan account marked as "Restructured" in bank records
        - CIBIL report shows "Restructured" status (lenders can see this)
        - Regular account status restored after restructuring period ends
        - Customer must maintain new EMI payments consistently

        ONE-TIME SETTLEMENT (OTS):
        For severely stressed accounts where full repayment is not possible:
        - Bank agrees to accept a lump sum lower than total outstanding
        - Difference written off by bank
        - CIBIL reflects "Settled" status (negative for 7 years)
        - Should be last resort only
        """,
        "metadata": {"category": "restructuring", "subcategory": "hardship_support", "loan_type": "all"}
    },

]

# Total document count
print(f"Total banking documents loaded: {len(BANKING_DOCUMENTS)}")
