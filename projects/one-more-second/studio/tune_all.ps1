# Grade search for each set's raw look stills (out\one-more-second\gate\<set>_raw), street first (V1 needs it).
# 160 tries took about an hour a set on this PC (2026-12-23), so 40 tries each; logs in out\logs\oms_tune_<set>.log
# usage: powershell -File projects\one-more-second\studio\tune_all.ps1 [tries]
param([int]$n = 40)
Set-Location D:\zaiyhsvault
$env:PYTHONUTF8 = "1"
foreach ($p in @(@("mapledusk", ""), @("corridor", "--day"), @("room12", "--day"), @("entry", ""), @("hall", ""), @("storage", ""))) {
  $s = $p[0]; $a = @("scripts\roblox\tune_search.py", "out\one-more-second\gate\${s}_raw", "--n", "$n"); if ($p[1]) { $a += $p[1] }
  $sw = [Diagnostics.Stopwatch]::StartNew()
  & .\.venv\Scripts\python.exe @a *> out\logs\oms_tune_$s.log
  "$s exit $LASTEXITCODE $([int]$sw.Elapsed.TotalSeconds)s"
}
