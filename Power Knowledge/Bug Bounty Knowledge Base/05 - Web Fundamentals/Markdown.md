Web Application Fundamentals for Bug Bounty & Cybersecurity
បើគោលដៅរបស់អ្នកគឺក្លាយជា Bug Bounty Hunter / Web Application Penetration Tester អ្នកត្រូវយល់ពី Web Application ឱ្យបានស៊ីជម្រៅ មុននឹងចាប់ផ្ដើមស្វែងរក Vulnerabilities។

Web Application Fundamentals គឺជាមូលដ្ឋានសំខាន់ដែលជួយឱ្យអ្នកយល់ថា៖
- Website ដំណើរការយ៉ាងដូចម្ដេច?
- Browser ទាក់ទងជាមួយ Server ដោយរបៀបណា?
- ទិន្នន័យធ្វើដំណើររវាង Client និង Server យ៉ាងដូចម្ដេច?
- User Login និង Authentication ដំណើរការយ៉ាងដូចម្ដេច?
- Database រក្សាទុកទិន្នន័យយ៉ាងដូចម្ដេច?
- Vulnerabilities កើតឡើងនៅផ្នែកណាខ្លះ?
ខាងក្រោមនេះជាផែនទីសិក្សាពី Beginner ទៅ Advanced ដែលផ្ដោតលើ Bug Bounty។
Web Application Fundamentals Roadmap
Learning Roadmap
1. Introduction to Web Applications
   
   ស្គាល់ Web Application និងរបៀបដំណើរការ។
2. Web Architecture
   
   Client, Server, Frontend, Backend និង Database។
3. How the Web Works
   
   Browser, DNS, IP, Domain និង Web Communication។
4. HTTP & HTTPS Fundamentals
   
   Request, Response, Methods, Headers និង Status Codes។
5. URL & URI Structure
   
   URL, Parameters, Query Strings និង URL Encoding។
6. Frontend Fundamentals
   
   HTML, CSS, JavaScript និង DOM។
7. Backend Fundamentals
   
   Server-side Processing, Routing និង Middleware។
8. Web Data & Serialization
   
   JSON, XML, Form Data និង Content Types។
9. Cookies & Sessions
   
   Browser Storage និង Session Management។
10. Authentication & Authorization
    
    Login, Identity, Roles និង Permissions។
11. API Fundamentals
    
    REST API, API Endpoints និង API Security។
12. Database Fundamentals
    
    SQL, Database Relationships និង Data Handling។
13. Browser Security Mechanisms
    
    SOP, CORS, CSP និង Browser Security។
14. Web Application Security Architecture
    
    Security Boundaries, Trust Boundaries និង Attack Surface។

Phase 01: Introduction to Web Applications
Beginner
linkedin.com


មេរៀនត្រូវសិក្សា៖
1. What is the Internet?
2. What is the World Wide Web (WWW)?
3. What is a Website?
4. What is a Web Application?
5. Website vs Web Application
6. Static Website vs Dynamic Website
7. Web Browser
8. Web Server
9. Web Client
10. Web Application Components
11. How Web Applications Work
12. Common Types of Web Applications
ត្រូវយល់ឱ្យច្បាស់៖
ពាក្យ	អត្ថន័យ
Internet	បណ្ដាញដែលភ្ជាប់កុំព្យូទ័រទូទាំងពិភពលោក
WWW	ប្រព័ន្ធឯកសារ និងធនធានដែលអាចចូលប្រើតាម Internet
Website	គេហទំព័រដែលមានទំព័រមួយឬច្រើន
Web Application	កម្មវិធីដែលដំណើរការតាម Web Browser
Browser	កម្មវិធីសម្រាប់ចូលប្រើ Website
Web Server	ប្រព័ន្ធដែលទទួល និងឆ្លើយតបនឹង Request
Security Connection:
- Web Application Attack Surface
- Client-side vs Server-side Vulnerabilities
- Static vs Dynamic Application Security
Phase 02: Web Application Architecture
Very Important
altexsoft.com


មេរៀនត្រូវសិក្សា៖
1. Client-Server Architecture
2. Three-Tier Architecture
3. Two-Tier Architecture
4. Frontend Architecture
5. Backend Architecture
6. Database Layer
7. Presentation Layer
8. Application Layer
9. Data Layer
10. Request-Response Architecture
11. Monolithic Architecture
12. Microservices Architecture
13. Reverse Proxy
14. Load Balancer
15. Web Application Deployment Architecture
ឧទាហរណ៍៖

នៅពេលអ្នកចូលទៅកាន់ Website មួយ៖
Client / Browser

User interacts with website

Web Server / Backend

Processes requests and business logic

Database

Stores and retrieves data


Security Connection:
- Frontend Security
- Backend Security
- Database Security
- Trust Boundaries
- Attack Surface Mapping
Phase 03: How the Web Works
មេរៀនត្រូវសិក្សា៖
1. How Browser Works
2. Browser Rendering Process
3. DNS (Domain Name System)
4. Domain Names
5. Subdomains
6. IP Addresses
7. IPv4 & IPv6
8. DNS Resolution
9. TCP Fundamentals
10. TCP Three-Way Handshake
11. Ports & Protocols
12. TLS Handshake
13. HTTPS Communication
14. Web Hosting
15. Web Infrastructure
ឧទាហរណ៍៖

អ្នកវាយ URL៖

https://example.com

ដំណើរការទូទៅ៖
1. Browser ទទួល URL។
2. Browser ស្វែងរក IP តាម DNS ប្រសិនបើចាំបាច់។
3. បង្កើតការតភ្ជាប់ទៅ Server។
4. បង្កើត HTTPS/TLS Secure Connection។
5. Browser ផ្ញើ HTTP Request។
6. Server ដំណើរការ Request។
7. Server ផ្ញើ HTTP Response។
8. Browser បង្ហាញ Website។
Security Connection:
- DNS Misconfiguration
- Subdomain Takeover Fundamentals
- TLS Misconfiguration
- Network Communication Security
Phase 04: HTTP & HTTPS Fundamentals
Critical for Bug Bounty
blog.anands.dev


នេះជាផ្នែកដែលអ្នកត្រូវចេះខ្លាំង ព្រោះ Burp Suite ប្រើសម្រាប់សង្កេត និងវិភាគ HTTP Traffic។

A. HTTP Fundamentals
1. What is HTTP?
2. HTTP Request
3. HTTP Response
4. HTTP Request Structure
5. HTTP Response Structure
6. HTTP Methods
7. HTTP Status Codes
8. HTTP Headers
9. HTTP Message Body
10. HTTP Versions
B. HTTP Methods
Method	មុខងារ
GET	ទាញយកទិន្នន័យ
POST	ផ្ញើទិន្នន័យ
PUT	ជំនួស Resource
PATCH	កែប្រែផ្នែកខ្លះ
DELETE	លុប Resource
HEAD	ទទួល Headers ដោយគ្មាន Response Body
OPTIONS	សួរអំពី Methods ដែលអាចប្រើបាន
C. HTTP Status Codes
Code	Meaning
200	OK
201	Created
301	Moved Permanently
302	Found
400	Bad Request
401	Unauthorized
403	Forbidden
404	Not Found
405	Method Not Allowed
500	Internal Server Error
502	Bad Gateway
503	Service Unavailable
D. HTTP Headers
- Host
- User-Agent
- Accept
- Content-Type
- Content-Length
- Authorization
- Cookie
- Set-Cookie
- Origin
- Referer
- Cache-Control
- Content-Security-Policy
Security Connection:
- HTTP Request Smuggling
- Host Header Injection
- Header Injection
- Cache Poisoning
- Security Header Misconfiguration
Phase 05: URL & URI Fundamentals
មេរៀនត្រូវសិក្សា៖
1. What is URL?
2. What is URI?
3. URL Structure
4. Scheme
5. Host
6. Port
7. Path
8. Query Parameters
9. Fragment Identifier
10. URL Encoding
11. Percent Encoding
12. URL Parsing
13. Relative vs Absolute URL
14. Path Normalization
ឧទាហរណ៍៖
https://example.com:443/products?id=10&category=books


Component	Value
Scheme	https
Host	example.com
Port	443
Path	/products
Query	id=10&category=books
Security Connection:
- Open Redirect
- Path Traversal
- Parameter Manipulation
- IDOR
- URL Parsing Issues
Phase 06: Frontend Fundamentals
Important
HTML
1. HTML Structure
2. HTML Elements
3. HTML Attributes
4. Forms
5. Input Fields
6. Links
7. Iframes
8. DOM Structure
CSS
1. CSS Selectors
2. CSS Box Model
3. CSS Layout
4. CSS Positioning
5. CSS Responsive Design
JavaScript
1. JavaScript Fundamentals
2. DOM Manipulation
3. Browser Events
4. Event Listeners
5. Fetch API
6. XMLHttpRequest
7. JSON
8. LocalStorage
9. SessionStorage
10. Cookies
11. JavaScript Source Code Analysis
12. Browser APIs
Security Connection:
- Reflected XSS
- Stored XSS
- DOM-based XSS
- Client-side Validation Bypass
- Sensitive Data Exposure
- DOM Clobbering Fundamentals
Phase 07: Backend Fundamentals
Important
មេរៀនត្រូវសិក្សា៖
1. What is Backend?
2. Server-side Programming
3. Server-side Rendering
4. Request Handling
5. Response Handling
6. Routing
7. Middleware
8. Input Validation
9. Output Encoding
10. File Upload Handling
11. Error Handling
12. Environment Variables
13. Logging
14. Business Logic
15. Server-side Security
Security Connection:
- Server-Side Request Forgery
- Command Injection
- Server-side Template Injection
- File Upload Vulnerabilities
- Path Traversal
- Business Logic Vulnerabilities
Phase 08: Web Data & Serialization
មេរៀនត្រូវសិក្សា៖
1. What is Data Serialization?
2. JSON
3. XML
4. HTML Form Data
5. URL Encoded Data
6. Multipart Form Data
7. Content-Type
8. MIME Types
9. Base64 Encoding
10. Character Encoding
11. Unicode
12. Data Validation
13. Data Parsing
Security Connection:
- XML External Entity (XXE)
- Insecure Deserialization
- Mass Assignment
- Parameter Pollution
- Content-Type Confusion
Phase 09: Cookies & Sessions
Critical
medium.com


មេរៀនត្រូវសិក្សា៖
1. What are Cookies?
2. How Cookies Work
3. Cookie Structure
4. Set-Cookie Header
5. Session Management
6. Session ID
7. Session Lifecycle
8. Session Expiration
9. Persistent vs Session Cookies
10. Cookie Attributes
11. HttpOnly
12. Secure
13. SameSite
14. Domain Attribute
15. Path Attribute
Security Connection:
- Session Hijacking
- Session Fixation
- Insecure Cookie Configuration
- Cross-Site Request Forgery
- Session Management Vulnerabilities
Phase 10: Authentication & Authorization
មេរៀនត្រូវសិក្សា៖
1. Authentication vs Authorization
2. User Registration
3. User Login
4. Password Hashing
5. Password Reset
6. Multi-Factor Authentication
7. Session-Based Authentication
8. Token-Based Authentication
9. JSON Web Token (JWT)
10. OAuth 2.0
11. OpenID Connect
12. Role-Based Access Control
13. Attribute-Based Access Control
14. Access Control Models
15. Privilege Management
Security Connection:
- Authentication Bypass
- Broken Authentication
- Broken Access Control
- IDOR / BOLA
- Privilege Escalation
- Account Takeover
Phase 11: API Fundamentals
mailtarget.co


មេរៀនត្រូវសិក្សា៖
1. What is API?
2. What is REST API?
3. API Architecture
4. API Endpoints
5. REST Principles
6. HTTP Methods in API
7. API Request
8. API Response
9. JSON Data
10. Query Parameters
11. Path Parameters
12. API Authentication
13. API Authorization
14. API Rate Limiting
15. API Versioning
16. GraphQL Fundamentals
17. WebSocket Fundamentals
Security Connection:
- Broken Object Level Authorization (BOLA)
- Broken Function Level Authorization (BFLA)
- Excessive Data Exposure
- Mass Assignment
- Unrestricted Resource Consumption
- API Authentication Issues
Phase 12: Database Fundamentals
មេរៀនត្រូវសិក្សា៖
1. What is Database?
2. Relational Database
3. SQL vs NoSQL
4. Database Tables
5. Rows & Columns
6. Primary Key
7. Foreign Key
8. Relationships
9. SQL Queries
10. Database Operations (CRUD)
11. Database Authentication
12. Database Permissions
13. Database Connection
14. Database Transactions
15. Database Backup
Security Connection:
- SQL Injection
- NoSQL Injection
- Database Exposure
- Excessive Database Privileges
- Sensitive Data Exposure
Phase 13: Browser Security Mechanisms
Very Important
មេរៀនត្រូវសិក្សា៖
1. Browser Security Model
2. Same-Origin Policy (SOP)
3. Cross-Origin Resource Sharing (CORS)
4. Content Security Policy (CSP)
5. Cross-Origin Resource Policy (CORP)
6. Cross-Origin Opener Policy (COOP)
7. Cross-Origin Embedder Policy (COEP)
8. Mixed Content
9. Secure Contexts
10. Browser Sandbox
11. Clickjacking Protection
12. Subresource Integrity (SRI)
Security Connection:
- CORS Misconfiguration
- Cross-Site Scripting
- Clickjacking
- Cross-Origin Data Leakage
- CSP Bypass Fundamentals
Phase 14: Web Application Security Architecture
នេះជាដំណាក់កាល Advanced ដែលអ្នកត្រូវចេះភ្ជាប់ចំណេះដឹងទាំងអស់ពីមុន។

មេរៀនត្រូវសិក្សា៖
1. Security Architecture
2. Attack Surface
3. Trust Boundaries
4. Security Boundaries
5. Input Trust vs Untrusted Input
6. Client-side vs Server-side Trust
7. Input Validation
8. Output Encoding
9. Secure Communication
10. Access Control Architecture
11. Security Misconfiguration
12. Error Handling & Information Disclosure
13. Logging & Monitoring
14. Rate Limiting
15. Secure Software Design
តារាងភ្ជាប់ Fundamentals ទៅនឹង Vulnerabilities
នេះជាផ្នែកសំខាន់ដើម្បីឱ្យអ្នកយល់ថា ត្រូវរៀន Fundamentals មួយណា ដើម្បីយល់ពី Vulnerability មួយណា។
Fundamentals	Vulnerability
HTML + JavaScript + DOM	XSS
HTTP Request + Response	Request Smuggling
URL + Parameters	Open Redirect
Cookies + Sessions	Session Hijacking
Authentication	Authentication Bypass
Authorization	IDOR / BOLA
SQL + Database	SQL Injection
XML	XXE
Server-side Requests	SSRF
File Handling	File Upload Vulnerability
Browser Security	CORS Misconfiguration
Backend Logic	Business Logic Flaws
ឧបករណ៍សម្រាប់អនុវត្ត


Burp Suite

សម្រាប់ចាប់យក និងវិភាគ HTTP Requests/Responses។
Official Website



Chrome DevTools

សម្រាប់ពិនិត្យ DOM, Network, Storage និង JavaScript។
Documentation



Postman

សម្រាប់សិក្សា និងសាកល្បង API។
Official Website



OWASP Juice Shop

សម្រាប់អនុវត្ត Web Application Security។
Official Website


របៀបរៀនមួយមេរៀនឱ្យចេះពិតប្រាកដ
ខ្ញុំណែនាំឱ្យប្រើទម្រង់ខាងក្រោមសម្រាប់មេរៀននីមួយៗ៖
1. Definition: និយមន័យជាភាសាខ្មែរ។
2. Purpose: ហេតុអ្វីបានជាត្រូវមានវា?
3. Key Concepts: គោលគំនិតសំខាន់ៗ។
4. How It Works: ដំណើរការរបស់វា។
5. Technical Terms: ពាក្យបច្ចេកទេសជាភាសាអង់គ្លេស និងអត្ថន័យខ្មែរ។
6. Architecture / Diagram: គំនូសបង្ហាញដំណើរការ។
7. Practical Examples: ឧទាហរណ៍ជាក់ស្ដែង។
8. Security Connection: វាពាក់ព័ន្ធនឹង Vulnerabilities អ្វីខ្លះ?
9. Hands-on Practice: អនុវត្តផ្ទាល់។
10. Common Mistakes: កំហុសដែលអ្នកចាប់ផ្ដើមរៀនជួបប្រទះ។
11. Exercises: លំហាត់អនុវត្ត។
12. Quiz: សំណួរតេស្តចំណេះដឹង។
គោលការណ៍៖ អនុវត្តលើ Website ឬ Lab ដែលអ្នកមានសិទ្ធិធ្វើតេស្តប៉ុណ្ណោះ។
ផែនការសិក្សាដែលខ្ញុំណែនាំ
ដោយអ្នកកំពុងរៀន Vanilla JavaScript និងមានមូលដ្ឋាន HTML/CSS រួចហើយ ខ្ញុំណែនាំឱ្យផ្ដោតលើ Web Application Fundamentals ទាំង 14 Phases ខាងលើ ហើយកុំរំលង HTTP, Cookies, Sessions, Authentication និង API។
លំដាប់ដែលគួរចាប់ផ្ដើម
Phase 01 → Phase 14
រៀនតាមលំដាប់ និងធ្វើលំហាត់មុនបន្តទៅ Phase បន្ទាប់។

មេរៀនដំបូងដែលត្រូវរៀន៖

Lesson 01 — What is a Web Application?

Lesson 02 — Website vs Web Application

Lesson 03 — Static vs Dynamic Web Applications

Lesson 04 — Web Application Components

Lesson 05 — How Web Applications Work