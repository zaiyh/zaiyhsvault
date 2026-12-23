# Look-gate stills for one set: push the moods, record the six cast stills RAW, search a grade, then (graded) record
# them again and run tune_check + look_check.
# usage: powershell -File projects\one-more-second\studio\gate_set.ps1 <set> <raw|search|graded> [tries] [day]
param([string]$set, [string]$step = "raw", [int]$n = 40, [string]$tod = "")
$day = if ($tod -eq "day") { "--day" } else { "" }   # PowerShell reads a literal --day as a parameter name
Set-Location D:\zaiyhsvault
$env:PYTHONUTF8 = "1"; $env:REC_STUDIO = "0bf51726-7e8b-496e-9ccc-b7f986aa9f3e"
$py = ".\.venv\Scripts\python.exe"; $g = "out\one-more-second\gate"
function Set-Gate {
  & $py scripts\roblox\push_module.py projects\one-more-second\studio\OMSMoods.lua OMSMoods | Out-Null
  $f = "$env:TEMP\oms_gateset.luau"; "workspace:SetAttribute(`"GateSet`", `"$set`") return `"GateSet $set`"" | Set-Content -Encoding ascii $f
  & $py scripts\roblox\run_luau.py $f 60
}
if ($step -eq "raw") {
  Set-Gate; $env:REC_POLISH = "0"; $d = "$g\${set}_raw"
  New-Item -ItemType Directory -Force $d | Out-Null; Remove-Item "$d\*.jpg" -ErrorAction SilentlyContinue
  & $py scripts\roblox\studio_rec.py projects\one-more-second\studio\OMSGateStills.lua $d --frames 0,1,2,3,4,5 | Select-Object -Last 1
}
if ($step -eq "search") {
  $a = @("scripts\roblox\tune_search.py", "$g\${set}_raw", "--n", "$n"); if ($day) { $a += $day }
  & $py @a *> out\logs\oms_tune_$set.log; Get-Content out\logs\oms_tune_$set.log -Tail 16
}
if ($step -eq "graded") {
  Set-Gate; $env:REC_SETGRADE = "projects\one-more-second\studio\setgrade.json"; $d = "$g\$set"
  New-Item -ItemType Directory -Force $d | Out-Null; Remove-Item "$d\*.jpg" -ErrorAction SilentlyContinue
  & $py scripts\roblox\studio_rec.py projects\one-more-second\studio\OMSGateStills.lua $d --frames 0,1,2,3,4,5 | Select-Object -Last 1
  $t = @("scripts\roblox\tune_check.py", $d); if ($day) { $t += $day }
  & $py @t *> out\logs\oms_tunecheck_$set.log; Get-Content out\logs\oms_tunecheck_$set.log -Tail 18
  $l = @("scripts\roblox\look_check.py", $d); if ($day) { $l += $day }
  & $py @l *> out\logs\oms_lookcheck_$set.log; Get-Content out\logs\oms_lookcheck_$set.log -Tail 10
  & $py projects\one-more-second\studio\gate_sheet.py $d | Out-Null
}
