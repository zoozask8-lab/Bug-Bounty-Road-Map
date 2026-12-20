



Computer System

1. System Information 
 + ចុច Windows + R រួចវាយ ( msinfo32 )
អ្នកនឹងឃើញព័ត៌មានដូចជា៖
- OS Name
- System Manufacturer
- System Model
- Processor
- BIOS Version
- Installed Physical Memory (RAM)

2. Task Manager 
 + Ctrl + Shift + Esc
ចូលទៅកាន់ Tab Performance។
ពិនិត្យ៖
- CPU
- Memory
- Disk
- GPU
- Network

CPU

+ Get-CimInstance Win32_Processor |
Select-Object Name, NumberOfCores, NumberOfLogicalProcessors, MaxClockSpeed

វានឹងបង្ហាញ៖
- Name = ឈ្មោះ CPU
- NumberOfCores = ចំនួន Core
- NumberOfLogicalProcessors = ចំនួន Logical Processors
- MaxClockSpeed = ល្បឿនអតិបរមាដែលបានរាយការណ៍ដោយប្រព័ន្ធ

+ Get-CimInstance Win32_Processor |
Select-Object Name, Manufacturer, ProcessorId

image (https://graded-cs-resources.github.io/IB-Computer-Science-Notes/paper1/np2.3_architecture.html?utm_source=chatgpt.com)





