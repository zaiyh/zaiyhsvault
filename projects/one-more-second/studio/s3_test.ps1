# Test stills of the scene 3 shot file (s12-s22; frame 0 = video frame 467): build, record the listed frames raw, make a contact sheet.
# usage: powershell -File projects\one-more-second\studio\s3_test.ps1 "2,20,36" [name]
param([string]$frames = "3,15,28,33,45,58,65,80,100,112,125,150,156,168,178,183,195,204,210,225,248,255,270,292,298,312,326,334,350,376,382,400,425", [string]$name = "s3_test")
Set-Location D:\zaiyhsvault
$env:PYTHONUTF8 = "1"; $env:REC_STUDIO = "0bf51726-7e8b-496e-9ccc-b7f986aa9f3e"; $env:REC_POLISH = "0"
& .\.venv\Scripts\python.exe projects\one-more-second\studio\build_s3.py | Out-Null
$d = "out\one-more-second\$name"
New-Item -ItemType Directory -Force $d | Out-Null; Remove-Item "$d\*.jpg" -ErrorAction SilentlyContinue
& .\.venv\Scripts\python.exe scripts\roblox\studio_rec.py projects\one-more-second\studio\S3Shots.lua $d --frames $frames *> out\logs\oms_$name.log
Get-Content out\logs\oms_$name.log -Tail 4
& .\.venv\Scripts\python.exe projects\one-more-second\studio\sheet.py $d "out\one-more-second\${name}_sheet.jpg"


