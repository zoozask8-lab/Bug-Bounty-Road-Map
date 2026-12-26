Linux & Command Line for Bug Bounty Hunter
ផែនទីសិក្សាពី Beginner → Advanced

បើអ្នកចង់ក្លាយជា Bug Bounty Hunter អ្នកត្រូវចេះ Linux និង Command Line ឱ្យបានរឹងមាំ ព្រោះវាជាជំនាញមូលដ្ឋានសម្រាប់ធ្វើការងារដូចជា៖
- ប្រើប្រាស់ Linux សម្រាប់ Security Testing។
- ស្វែងរកព័ត៌មានអំពី Target (Reconnaissance)។
- ប្រើប្រាស់ Tools ដូចជា Nmap, Burp Suite, FFUF, Nuclei និង SQLmap។
- វិភាគ HTTP Requests និង Responses។
- សរសេរ Script ដើម្បីស្វ័យប្រវត្តិកម្មការងារ។
- គ្រប់គ្រង Files, Directories, Users និង Permissions។
- វិភាគ Logs និងស្វែងរកកំហុសសុវត្ថិភាព។
គោលដៅរបស់យើង៖ មិនមែនគ្រាន់តែចេះវាយ Command ប៉ុណ្ណោះទេ ប៉ុន្តែត្រូវយល់ថា Command នីមួយៗធ្វើអ្វី ហេតុអ្វីត្រូវប្រើ និងអាចយកទៅអនុវត្តក្នុង Bug Bounty យ៉ាងដូចម្តេច។
1. Complete Linux Roadmap
Beginner → Advanced
 Bug Bounty Focused

Phase 01: Linux Fundamentals
គ្រឹះសំខាន់បំផុត — ត្រូវចេះមុនប្រើ Tools
1. What is Linux?
2. Linux Distributions (Ubuntu, Debian, Kali Linux)
3. Linux vs Windows
4. Linux Architecture (Basic Overview)
5. Linux Kernel
6. Linux Shell
7. Terminal vs Shell
8. CLI vs GUI
9. Understanding Linux File System
10. Linux Directory Structure (/, /home, /etc, /var, /tmp, /usr, /root)
Phase 02: Essential Command Line
រៀន Commands សម្រាប់ធ្វើការជាមួយ Linux រៀងរាល់ថ្ងៃ។
1. pwd — Print Working Directory
2. ls — List Directory Contents
3. cd — Change Directory
4. mkdir — Make Directory
5. rmdir — Remove Directory
6. touch — Create Files
7. cp — Copy Files
8. mv — Move/Rename Files
9. rm — Remove Files
10. file — Identify File Types
11. clear — Clear Terminal
12. history — Command History
13. man — Manual Pages
14. which — Locate Commands
15. whereis — Locate Binary and Related Files
16. type — Identify Command Types
Phase 03: File Viewing & Text Processing
សំខាន់ខ្លាំងសម្រាប់ Bug Bounty
1. cat
2. less
3. more
4. head
5. tail
6. grep
7. find
8. locate
9. wc
10. sort
11. uniq
12. cut
13. tr
14. sed
15. awk
16. tee
17. xargs
18. diff
ការអនុវត្តក្នុង Bug Bounty៖
- ស្វែងរក Subdomains ពី File។
- ស្វែងរក URLs ដែលមាន Parameter។
- ចម្រាញ់ URLs ដែលមានពាក្យ admin, api, login។
- លុបទិន្នន័យស្ទួន។
- រៀបចំ និងវិភាគលទ្ធផលពី Recon Tools។
Phase 04: Users, Groups & Permissions
1. Understanding Linux Users
2. Understanding Groups
3. whoami
4. id
5. who
6. w
7. useradd
8. usermod
9. userdel
10. passwd
11. groups
12. groupadd
13. chmod
14. chown
15. chgrp
16. umask
17. sudo
18. Understanding /etc/passwd
19. Understanding /etc/shadow
20. SUID, SGID & Sticky Bit
Bug Bounty Connection: ស្វែងយល់ពី Linux permissions និងការកំណត់សិទ្ធិដែលមិនត្រឹមត្រូវ (Misconfiguration)។
Phase 05: Linux Process & System Management
1. Understanding Processes
2. Understanding PID & PPID
3. ps
4. top
5. htop
6. pgrep
7. kill
8. pkill
9. killall
10. jobs
11. bg
12. fg
13. free
14. uptime
15. uname
16. hostname
17. lscpu
18. lsmem
19. df
20. du
Phase 06: Linux Networking Commands
Critical for Bug Bounty
1. Understanding Network Interfaces
2. Understanding IP Address
3. Understanding MAC Address
4. Understanding Ports
5. TCP vs UDP
6. DNS Fundamentals
7. ip
8. ping
9. ss
10. netstat
11. ip route
12. traceroute
13. tracepath
14. curl
15. wget
16. dig
17. nslookup
18. host
19. whois
20. nc (Netcat)
21. tcpdump
22. openssl s_client
ការអនុវត្តក្នុង Bug Bounty៖
- ពិនិត្យ DNS Records។
- ពិនិត្យ HTTP Response Headers។
- សាកល្បងការតភ្ជាប់ទៅកាន់ Web Server។
- ពិនិត្យ TLS/SSL Certificate។
- ស្វែងយល់ពី Ports និង Services។
Phase 07: Package Management & Software Installation
1. Understanding Package Managers
2. APT Package Manager
3. apt update
4. apt upgrade
5. apt install
6. apt remove
7. apt purge
8. dpkg
9. snap
10. Installing Security Tools
11. Updating Security Tools
12. Managing Software Repositories
Bug Bounty Connection: ដំឡើង និងគ្រប់គ្រង Tools ដូចជា Nmap, Burp Suite, FFUF និង Gobuster។
Phase 08: Archive & Compression
1. Understanding Archives
2. tar
3. gzip
4. gunzip
5. zip
6. unzip
7. xz
8. 7z
ការអនុវត្ត៖ Extract Wordlists, បង្រួម Files និងគ្រប់គ្រងទិន្នន័យ Recon។
Phase 09: Linux Environment & Shell
1. Understanding Environment Variables
2. env
3. printenv
4. export
5. echo
6. PATH
7. Understanding Shell Configuration
8. .bashrc
9. .profile
10. Aliases
11. Command Substitution
12. Wildcards
13. Quoting
14. Redirection (>, >>, <)
15. Pipes (|)
16. Standard Input, Output & Error
17. Exit Status
18. Command Chaining (&&, ||, ;)
Bug Bounty Connection: បង្កើត Workflow ដើម្បីដំណើរការ Recon Commands ច្រើនជាប់គ្នា។
Phase 10: Bash Scripting
Advanced Practical Skills
1. What is Bash Scripting?
2. Creating Bash Scripts
3. Shebang (#!/bin/bash)
4. Variables
5. User Input (read)
6. Output (echo, printf)
7. If / Else / Elif
8. Case Statements
9. For Loops
10. While Loops
11. Functions
12. Arguments ($1, $2, $@, $#)
13. Exit Codes
14. Arrays
15. String Manipulation
16. Error Handling
17. Debugging Bash Scripts
18. Cron Jobs
Bug Bounty Projects:
- សរសេរ Script ពិនិត្យ HTTP Status Codes។
- សរសេរ Script រៀបចំ URLs។
- សរសេរ Script ពិនិត្យ Subdomains ដែលអ្នកមានសិទ្ធិធ្វើតេស្ត។
- ស្វ័យប្រវត្តិកម្មការងារ Recon។
Phase 11: Advanced Linux Networking & Web Commands
1. HTTP Fundamentals
2. HTTP Methods
3. HTTP Status Codes
4. HTTP Request & Response
5. HTTP Headers
6. Cookies
7. Authentication
8. DNS Records
9. DNS Enumeration
10. curl Advanced Usage
11. wget Advanced Usage
12. openssl
13. nc
14. tcpdump
15. Proxy Fundamentals
16. Understanding TLS/SSL
Phase 12: Logs & System Troubleshooting
1. Understanding Linux Logs
2. /var/log
3. journalctl
4. dmesg
5. logger
6. tail -f
7. systemctl
8. service
9. crontab
10. System Troubleshooting
Phase 13: Git & Developer Tools
1. Understanding Git
2. git init
3. git clone
4. git status
5. git add
6. git commit
7. git push
8. git pull
9. git branch
10. git log
11. git diff
12. git grep
13. GitHub Fundamentals
Bug Bounty Connection: ទាញយក Security Tools ពី GitHub និងគ្រប់គ្រង Scripts របស់ខ្លួន។
2. Linux Tools ដែល Bug Bounty Hunter គួរចេះ


1. Kali Linux

Linux Distribution ដែលមាន Security Tools ជាច្រើន។




2. Nmap

Network Discovery និង Port Scanning។




3. Burp Suite

Web Application Security Testing។




4. FFUF

Web Fuzzing និង Content Discovery។




5. Nuclei

Vulnerability Scanning ដោយប្រើ Templates។




6. SQLmap

Automated SQL Injection Testing។



3. តើគួររៀនតាមលំដាប់ណា?
ខ្ញុំណែនាំឱ្យរៀនតាមលំដាប់នេះ៖
លំដាប់	មុខវិជ្ជា	អាទិភាព
1	Linux Fundamentals	ខ្ពស់បំផុត
2	Essential Commands	ខ្ពស់បំផុត
3	File & Text Processing	ខ្ពស់បំផុត
4	Users & Permissions	ខ្ពស់
5	Networking Commands	ខ្ពស់បំផុត
6	Process Management	ខ្ពស់
7	Bash Scripting	ខ្ពស់
8	HTTP & Web Commands	ខ្ពស់បំផុត
9	Git & Package Management	មធ្យម
10	Logs & Troubleshooting	មធ្យម
4. តើគួររៀនលើប្រព័ន្ធអ្វី?


Ubuntu

ល្អសម្រាប់អ្នកចាប់ផ្ដើមរៀន Linux និង Command Line។
Recommended for beginners




Kali Linux

សម្រាប់ Security Testing និង Bug Bounty Tools។




WSL

អាចប្រើ Linux Terminal នៅលើ Windows ដោយមិនចាំបាច់ដំឡើង Linux ជា OS ដាច់ដោយឡែក។



ដោយសារអ្នកប្រើ Windows Desktop ខ្ញុំណែនាំឱ្យចាប់ផ្ដើមជាមួយ WSL Ubuntu ជាមុន។ ពេលមានមូលដ្ឋានរឹងមាំ អ្នកអាចប្រើ Kali Linux ក្នុង Virtual Machine បាន។
5. របៀបរៀនមួយមេរៀនឱ្យចេះពិតប្រាកដ
រាល់ Command ដែលយើងរៀន ត្រូវមាន 8 ចំណុច៖
1. Definition: តើវាជាអ្វី?
2. Purpose: ប្រើសម្រាប់ធ្វើអ្វី?
3. Syntax: របៀបសរសេរ Command។
4. Options: ជម្រើសដែលអាចប្រើបាន។
5. Examples: ឧទាហរណ៍ជាក់ស្ដែង។
6. Output: ពន្យល់លទ្ធផលដែលបង្ហាញ។
7. Bug Bounty Application: ប្រើក្នុងការងារ Bug Bounty ដូចម្ដេច?
8. Practice & Quiz: លំហាត់អនុវត្ត និងសំណួរតេស្ត។
កុំរៀនដោយគ្រាន់តែចម្លង Command ទុកក្នុងសៀវភៅ។ ត្រូវវាយផ្ទាល់ យល់ Output និងពន្យល់ឡើងវិញដោយខ្លួនឯង។