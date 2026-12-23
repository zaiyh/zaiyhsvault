# The run and walk played as consecutive frames (0.1 s apart) for the side-by-side with Old Souls (stage 4 rule, 2026-12-23).
# usage: powershell -File projects\one-more-second\studio\gait_test.ps1 ["0,1,2..."]
param([string]$frames = "0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47")
Set-Location D:\zaiyhsvault
$env:PYTHONUTF8 = "1"; $env:REC_STUDIO = "0bf51726-7e8b-496e-9ccc-b7f986aa9f3e"; $env:REC_POLISH = "0"
$h = "D:\zaiyhsvault\projects\one-more-second\studio"
$head = ([IO.File]::ReadAllText("$h\OMSGateStills.lua") -split "---------------------------------------------------------------- sets")[0]
$act = "local Act = (function()`n" + [IO.File]::ReadAllText("D:\zaiyhsvault\library\actions\R6Actions.lua") + "`nend)()`n"
[IO.File]::WriteAllText("$h\GaitTest.lua", $head + $act + [IO.File]::ReadAllText("$h\gait.lua") + [IO.File]::ReadAllText("$h\gait_test_body.lua"), (New-Object Text.UTF8Encoding $false))
$d = "out\one-more-second\gait_test"
New-Item -ItemType Directory -Force $d | Out-Null; Remove-Item "$d\*.jpg" -ErrorAction SilentlyContinue
& .\.venv\Scripts\python.exe scripts\roblox\studio_rec.py projects\one-more-second\studio\GaitTest.lua $d --frames $frames *> out\logs\oms_gait_test.log
Get-Content out\logs\oms_gait_test.log -Tail 3
& .\.venv\Scripts\python.exe projects\one-more-second\studio\sheet.py $d "out\one-more-second\gait_test_sheet.jpg"
