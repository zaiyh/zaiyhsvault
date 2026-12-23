# Test stills of the V1 shot file: build, record the listed frames raw, make a contact sheet.
# usage: powershell -File projects\one-more-second\studio\v1_test.ps1 "2,20,36" [name]
param([string]$frames = "2,20,36,45,57,60,72,86,90,98,106,110", [string]$name = "v1_test")
Set-Location D:\zaiyhsvault
$env:PYTHONUTF8 = "1"; $env:REC_STUDIO = "0bf51726-7e8b-496e-9ccc-b7f986aa9f3e"; $env:REC_POLISH = "0"
& .\.venv\Scripts\python.exe projects\one-more-second\studio\build_v1.py | Out-Null
$d = "out\one-more-second\$name"
New-Item -ItemType Directory -Force $d | Out-Null; Remove-Item "$d\*.jpg" -ErrorAction SilentlyContinue
& .\.venv\Scripts\python.exe scripts\roblox\studio_rec.py projects\one-more-second\studio\V1Shots.lua $d --frames $frames *> out\logs\oms_$name.log
Get-Content out\logs\oms_$name.log -Tail 4
& .\.venv\Scripts\python.exe projects\one-more-second\studio\sheet.py $d "out\one-more-second\${name}_sheet.jpg"
