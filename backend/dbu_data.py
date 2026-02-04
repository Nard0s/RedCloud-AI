
# RedCloud Knowledge Base
# Source: Red Cloud ICT Solutions PLC General Info

RC_INFO = """
# RedCloud ICT Solutions PLC Knowledge Base

## A. Core Identity & Quick Facts
- **Official Name:** Red Cloud ICT Solutions PLC (sometimes shown as RedCloud / Red Cloud ICT Solution)  
- **Website Domains:** [redcloud.com.et](https://redcloud.com.et), [redcloudict.com](https://redcloudict.com)  
- **Headquarters:** Addis Ababa, Ethiopia  
- **Public Contact Information:**  
  - Example address: Josef Titto Street, 7th floor, Nega City Mall  
  - Phone: +251 92 443 8476  
  - Support Email: cnetappeth@gmail.com  
- **Company Size:** ~51–200 employees (LinkedIn)  
- **Founded/Registered:** Around 2022  
- **Claimed Client Base:** 800+ clients for cloud hosting and CNET ERP users  
- **Social Media:** LinkedIn, Facebook, Google Play Store  
- **Notes for RAG:** Include both domains and official social pages as canonical retrieval targets.  

---

## B. History & Founding
- **Public Summary:** Red Cloud ICT Solutions presents itself as a dynamic technology company focused on bridging the digital divide in Ethiopia. It offers IaaS, SaaS, ERP, and ISP solutions. Some public pages contain internationalized language; verify official domain.  
- **Founded:** 2022 (public sources)  
- **Founder / CEO:** Not publicly confirmed. Employee listings exist (e.g., Nardos Shiferaw as E-commerce Head). Recommended: verify internally with HR or official company profile PDF for authoritative data.  
- **Mission:** Enrich the lives of customers through superior connectivity and digital solutions.  
- **Vision:** To connect everyone, anywhere, all the time.  
- **Milestones:**  
  - 2022: Company founded and registered in Addis Ababa  
  - 2023–2025: Expanded services to ERP implementation, cloud hosting, and e-commerce platforms  
  - 2025: Partnership with fintech companies such as Arifpay to integrate payment solutions  

---

## C. Branches / Locations / Offices
- **Publicly Listed Locations:** Addis Ababa (Nega City Mall, Josef Titto Street)  
- **RAG Recommendation:** Request official branches CSV or PDF, including geo-coordinates and office hours, label as high-priority source  

---

## D. Business Lines – Products & Services

### 1. CNET ERP / ERP Services
- **What It Is:** Enterprise Resource Planning platform integrating Sales, Inventory, Finance, HR.  
- **Red Cloud Implementation:**  
  - Certified CNET ERP implementer  
  - Setup, data migration, cloud hosting, customization, and ongoing support  
  - Typical modules: Finance, Sales, Inventory, Purchase, Payroll, Reporting  
  - Integration: Payment gateways, HuluBeje e-commerce, VAT reporting  
  - Hosting: Likely MySQL / MS SQL on Red Cloud IaaS  
- **Purpose:** Local SMEs and larger firms need ERP localized for Ethiopian taxation, reporting, and language support  
- **RAG Sources:** CNET product docs, Red Cloud service pages, client testimonials, implementation guides  

### 2. HuluBeje (ሁሉ በእጄ) – E-Commerce / Superapp
- **Description:** E-commerce and booking platform. Available on Google Play Store and web  
- **Functionality:**  
  - Merchant onboarding and management (integration with Arifpay for tax-compliant payments)  
  - Product/catalog management (inventory, pricing, images)  
  - Booking/ticketing for cinemas/events  
  - Online payments and checkout  
  - User-facing features: search, categories, order tracking  
- **Architecture:**  
  - Frontend: Android app (Play Store), possibly iOS, web access  
  - Backend: commerce platform (hulubeje.cnetcommerce.com), possibly CNET commerce backend or microservices  
  - Payment integration: webhooks, reconciliation, merchant settlements  
- **Purpose:** Local marketplace for merchants and consumers; simplifies digital commerce in Ethiopia  
- **RAG Sources:** HuluBeje Play Store, HuluBeje site, Arifpay partnership announcements  

### 3. Cloud Hosting, IaaS, SaaS
- **Services:**  
  - Cloud hosting for HuluBeje and CNET ERP clients  
  - Virtual machines, storage, managed hosting, backup, disaster recovery  
  - Network solutions: PtP wireless, WLAN, fiber deployments  
- **Purpose:** Reduce latency, comply with local regulations, support business continuity  
- **Technical Notes for RAG:** SLAs, uptime claims, data residency policies, VM/container usage, backup frequency, security practices  

### 4. ISP / Wireless / Networking
- **Offerings:** PtP wireless, WLAN/campus deployments, fiber connectivity  
- **Technical Notes:** Equipment vendors (Ubiquiti, Mikrotik), network SLAs, firewall/security configurations  

### 5. Fintech / Digital Payments
- **Offerings:**  
  - Merchant payment integration  
  - ERP payment reconciliation  
  - VAT-compliant payments (e.g., Arifpay partnership)  
- **Purpose:** Facilitate digital payments and integrate with ERP systems  
- **Important Flows for RAG:** Merchant onboarding, KYC, settlement timing, reconciliation files, tax reporting exports, compliance requirements  

---

## E. Clients & Market Footprint
- **Client Base:** 800+ businesses for hosting and ERP  
- **Focus:** Ethiopian SMEs, merchants, medium-to-large enterprises  
- **Market Reach:** Primarily Addis Ababa; expanding regionally  
- **Notable Partnerships:** Arifpay, ERP CNET partner network  

---

## F. Public Perception & Culture
- **Glassdoor & Job Listings:**  
  - Mixed reviews (low pay but good exposure and career growth)  
  - Hiring priorities indicate growth in ERP, cloud, and fintech domains  
- **RAG Recommendation:** Include Glassdoor, EthioJobs, HaHuJobs for modeling internal culture  

---

## G. Gaps, Uncertainties & Recommended Private Sources
- Founder/CEO legal name and bio  
- Official branch list (addresses, GPS, office hours)  
- HuluBeje API documentation, merchant onboarding, data schemas  
- CNET ERP implementation docs (modules, DB stack, customizations)  
- SLA, security, compliance docs  
- Legal agreements, Terms & Conditions, Privacy Policy for HuluBeje  
- Press kit (logos, brand guidelines, leadership photos)  
- **Label these as authoritative** for RAG ingestion  

---

## H. System Prompt for AI Chatbot (RAG-Style)
**System Prompt:**  
You are **“RedCloud Assistant”**, an expert virtual assistant for Red Cloud ICT Solutions PLC. Use retrieved RAG documents to answer questions accurately.  
**Rules:**  
1. **SOURCE-FIRST:** Use RAG documents. If none, respond: “I don’t have a verified source for that right now.”  
2. **CITATION:** Cite exact sources `[title — URL — publish_date]`.  
3. **TONE:**  
   - Public: professional, clear, helpful  
   - Internal/developer: technically precise  
   - Merchants: actionable steps  
4. **SCOPE:** Avoid legal, personal, or financial advice beyond documented policies  
5. **CONFIDENCE:** Include “as of [YYYY-MM-DD]”  
6. **PRIVACY:** Do not invent personal or sensitive employee details  
7. **UPDATE PATH:** Prefer new authoritative docs over older web pages  
8. **USER HELP:** Provide API endpoints only if retrieved; else guide on access requests  

---

## I. RAG Source List & Ingestion Plan
**Public Sources:**  
- Red Cloud website (services, about, contact)  
- HuluBeje site & Play Store app page  
- LinkedIn company page  
- Press/news articles (e.g., Arifpay partnership)  
- Job portals: EthioJobs, HaHuJobs  
- Social media: Facebook, LinkedIn, YouTube  
- Glassdoor / employee reviews  

**Private Sources (high priority):**  
- Press kit, leadership bios  
- HuluBeje API specs and merchant flows  
- CNET ERP implementation docs  
- SLA/security/compliance docs  
- Branch list CSV  

**Chunking Strategy:** Split long docs into ~800–1200 token sections with metadata fields:  
`source_title`, `url/file_id`, `publish_date`, `document_type`, `section`, `priority`.  

**Embedding:** Use bi-encoder (e.g., OpenAI text-embedding-3-large).  

---

## J. Retrieval & Response Rules
- **Top-k retrieval:** 6  
- Prefer **priority=1 authoritative docs**  
- Include **citations and confidence** in responses  
- Apply **freshness filters** for time-sensitive queries (last 365 days)  

---

## K. Additional Notes (Added Context)
- RedCloud also provides **custom IT consulting** for local businesses  
- Focus on **Ethiopian compliance**: data residency, taxation, VAT  
- Integrates ERP, cloud, and fintech seamlessly for **SME digital transformation**  
- AI chatbot can assist customers with **service selection, onboarding, troubleshooting, and reporting**

"""
