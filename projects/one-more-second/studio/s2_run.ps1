# Scene 2 (s4-s11): build, overlap_check, tech_check, record frames 0-353 (video frames 113-466), video_check, look_check --day.
# usage: powershell -File projects\one-more-second\studio\s2_run.ps1 <out name> [raw]
#   raw  = REC_POLISH=0 (for the grade search); without it the recorder polishes and grades with studio\setgrade.json
param([string]$name = "s2", [string]$mode = "")
Set-Location D:\zaiyhsvault
$env:PYTHONUTF8 = "1"; $env:REC_STUDIO = "0bf51726-7e8b-496e-9ccc-b7f986aa9f3e"; $env:STUDIO_ID = $env:REC_STUDIO
$py = ".\.venv\Scripts\python.exe"; $shots = "projects\one-more-second\studio\S2Shots.lua"; $d = "out\one-more-second\$name"
& $py projects\one-more-second\studio\build_s2.py | Out-Null
& $py scripts\roblox\overlap_check.py $shots --step 3 *> out\logs\oms_overlap.log; Get-Content out\logs\oms_overlap.log -Tail 4
& $py scripts\roblox\run_luau.py scripts\roblox\tech_check.luau 600 projects/one-more-second *> out\logs\oms_tech.log; Get-Content out\logs\oms_tech.log -Tail 2
& $py scripts\roblox\push_module.py $shots Shots | Out-Null
& $py scripts\roblox\run_luau.py scripts\roblox\shot_mix.luau 300 | Set-Content -Encoding ascii out\one-more-second\s2_shot_mix.txt
& $py scripts\roblox\shot_mix.py projects\one-more-second\shots.md out\one-more-second\s2_shot_mix.txt --part *> out\logs\oms_mix.log; Get-Content out\logs\oms_mix.log -Tail 14
if (-not (Select-String -Quiet "RESULT PASS" out\logs\oms_mix.log)) { "STOPPED: a shot is closer than its paper size (shot_mix), nothing recorded. Re-stage it on stills." ; exit 1 }
if ($mode -eq "raw") { $env:REC_POLISH = "0" } else { $env:REC_SETGRADE = "projects\one-more-second\studio\setgrade.json" }
New-Item -ItemType Directory -Force $d | Out-Null; Remove-Item "$d\*.jpg" -ErrorAction SilentlyContinue
& $py scripts\roblox\studio_rec.py $shots $d --from 0 --to 354 *> out\logs\oms_$name.log; Get-Content out\logs\oms_$name.log -Tail 1
"frames: " + (Get-ChildItem "$d\*.jpg").Count
"s4 0`ns5 50`ns6 101`ns7 168`ns8 194`ns9 236`ns10 265`ns11 308" | Set-Content -Encoding ascii out\one-more-second\s2_cuts.txt
& $py scripts\roblox\video_check.py $d --cuts out\one-more-second\s2_cuts.txt *> out\logs\oms_${name}_video.log; Get-Content out\logs\oms_${name}_video.log -Tail 10
if ($mode -ne "raw") { & $py scripts\roblox\look_check.py $d --day *> out\logs\oms_${name}_look.log; Get-Content out\logs\oms_${name}_look.log -Tail 12 }
& $py projects\one-more-second\studio\strip.py $d "out\one-more-second\${name}_strip.jpg" 4

