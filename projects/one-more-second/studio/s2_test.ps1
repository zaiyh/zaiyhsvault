# Test stills of the scene 2 shot file (s4-s11; frame 0 = video frame 113): build, record the listed frames raw, make a contact sheet.
# usage: powershell -File projects\one-more-second\studio\s2_test.ps1 "2,20,36" [name]
param([string]$frames = "2,25,44,52,70,95,104,135,165,172,185,192,198,208,222,240,247,256,264,272,285,300,312,325,340,350", [string]$name = "s2_test")
Set-Location D:\zaiyhsvault
$env:PYTHONUTF8 = "1"; $env:REC_STUDIO = "0bf51726-7e8b-496e-9ccc-b7f986aa9f3e"; $env:REC_POLISH = "0"
& .\.venv\Scripts\python.exe projects\one-more-second\studio\build_s2.py | Out-Null
$d = "out\one-more-second\$name"
New-Item -ItemType Directory -Force $d | Out-Null; Remove-Item "$d\*.jpg" -ErrorAction SilentlyContinue
& .\.venv\Scripts\python.exe scripts\roblox\studio_rec.py projects\one-more-second\studio\S2Shots.lua $d --frames $frames *> out\logs\oms_$name.log
Get-Content out\logs\oms_$name.log -Tail 4
& .\.venv\Scripts\python.exe projects\one-more-second\studio\sheet.py $d "out\one-more-second\${name}_sheet.jpg"

