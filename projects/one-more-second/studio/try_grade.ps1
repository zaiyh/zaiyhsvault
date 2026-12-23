# Try a grade on a raw recording without recording again: grade every 4th raw frame offline (regrade.py), then run
# tune_check and look_check on the result. Both checks log to checks.json as usual, so finish with a real graded pass.
# A set with no entry in setgrade.json yet starts from the recorder's defaults.
# usage: powershell -File projects\one-more-second\studio\try_grade.ps1 <raw_name> <set> [--day] KEY=v KEY=v ...
param([string]$raw, [string]$set)
Set-Location D:\zaiyhsvault; $env:PYTHONUTF8 = "1"; $py = ".\.venv\Scripts\python.exe"
$day = @($args | Where-Object { $_ -eq "--day" }); $kv = @($args | Where-Object { $_ -ne "--day" })
$out = "out\one-more-second\${raw}_try"; $step = if ($env:TRY_STEP) { $env:TRY_STEP } else { 4 }   # TRY_STEP=1 for a folder of six gate stills
& $py projects\one-more-second\studio\regrade.py out\one-more-second\$raw $out projects\one-more-second\studio\setgrade.json $set $step @kv
& $py scripts\roblox\tune_check.py $out @day *> out\logs\oms_try_tune.log
Get-Content out\logs\oms_try_tune.log | Where-Object { $_ -match "PASS|FAIL" } | ForEach-Object { ($_ -replace "\s{2,}", " ") }
& $py scripts\roblox\look_check.py $out @day *> out\logs\oms_try_look.log
Get-Content out\logs\oms_try_look.log | Where-Object { $_ -match "PASS|FAIL" } | ForEach-Object { ($_ -replace "\s{2,}", " ") }
