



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




# ពិនិត្យ RAM ក្នុង Windows
+ Get-CimInstance Win32_PhysicalMemory |
Select-Object Manufacturer, Capacity, Speed, PartNumber

# ពិនិត្យ RAM សរុប និង RAM ដែលនៅទំនេរ
+ Get-CimInstance Win32_OperatingSystem |
Select-Object TotalVisibleMemorySize, FreePhysicalMemory

# ដើម្បីបម្លែងទៅ GB៖
+ Get-CimInstance Win32_OperatingSystem |
ForEach-Object {
    [PSCustomObject]@{
        TotalGB = [math]::Round($_.TotalVisibleMemorySize / 1MB, 2)
        FreeGB  = [math]::Round($_.FreePhysicalMemory / 1MB, 2)
    }
}


image (https://graded-cs-resources.github.io/IB-Computer-Science-Notes/paper1/np2.3_architecture.html?utm_source=chatgpt.com)





