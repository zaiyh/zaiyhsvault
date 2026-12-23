# Test stills of one scene's shot file (S<n>Shots.lua, built by build_s<n>.py): record the listed frames raw, make a contact sheet.
# usage: powershell -File projects\one-more-second\studio\scene_test.ps1 4 "2,20,36"
param([string]$n, [string]$frames)
Set-Location D:\zaiyhsvault
$env:PYTHONUTF8 = "1"; $env:REC_STUDIO = "0bf51726-7e8b-496e-9ccc-b7f986aa9f3e"; $env:REC_POLISH = "0"
& .\.venv\Scripts\python.exe projects\one-more-second\studio\build_s$n.py | Out-Null
$d = "out\one-more-second\s${n}_test"
New-Item -ItemType Directory -Force $d | Out-Null; Remove-Item "$d\*.jpg" -ErrorAction SilentlyContinue
& .\.venv\Scripts\python.exe scripts\roblox\studio_rec.py projects\one-more-second\studio\S${n}Shots.lua $d --frames $frames *> out\logs\oms_s${n}_test.log
Get-Content out\logs\oms_s${n}_test.log -Tail 4
& .\.venv\Scripts\python.exe projects\one-more-second\studio\sheet.py $d "out\one-more-second\s${n}_test_sheet.jpg"
