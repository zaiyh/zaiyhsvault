# One scene's full pass (S<n>Shots.lua): build, overlap_check, tech_check, and ONLY if both pass: record every frame,
# video_check, look_check (graded passes), strip. The recording does not start on a failed check.
# usage: powershell -File projects\one-more-second\studio\scene_run.ps1 4 s4_raw raw [--day]
#   raw = REC_POLISH=0; without it the recorder polishes and grades with studio\setgrade.json
param([string]$n, [string]$name, [string]$mode = "", [string]$day = "")
Set-Location D:\zaiyhsvault
$env:PYTHONUTF8 = "1"; $env:REC_STUDIO = "0bf51726-7e8b-496e-9ccc-b7f986aa9f3e"; $env:STUDIO_ID = $env:REC_STUDIO
$py = ".\.venv\Scripts\python.exe"; $shots = "projects\one-more-second\studio\S${n}Shots.lua"; $d = "out\one-more-second\$name"
$b = & $py projects\one-more-second\studio\build_s$n.py; $b
$count = [int]([regex]::Match($b, "(\d+) frames").Groups[1].Value)
& $py scripts\roblox\overlap_check.py $shots --step 3 *> out\logs\oms_overlap.log; Get-Content out\logs\oms_overlap.log -Tail 3
if (-not (Select-String -Quiet "RESULT: PASS" out\logs\oms_overlap.log)) { Select-String "^(FIX|LENS)" out\logs\oms_overlap.log | ForEach-Object Line; "STOPPED: overlap_check did not pass, nothing recorded"; exit 1 }
& $py scripts\roblox\run_luau.py scripts\roblox\tech_check.luau 600 projects/one-more-second *> out\logs\oms_tech.log; Get-Content out\logs\oms_tech.log -Tail 2
if (-not (Select-String -Quiet "RESULT: PASS" out\logs\oms_tech.log)) { "STOPPED: tech_check did not pass, nothing recorded"; exit 1 }
& $py scripts\roblox\push_module.py $shots Shots | Out-Null
& $py scripts\roblox\run_luau.py scripts\roblox\shot_mix.luau 300 | Set-Content -Encoding ascii out\one-more-second\s${n}_shot_mix.txt
& $py scripts\roblox\shot_mix.py projects\one-more-second\shots.md out\one-more-second\s${n}_shot_mix.txt --part *> out\logs\oms_mix.log; Get-Content out\logs\oms_mix.log -Tail 14
if (-not (Select-String -Quiet "RESULT PASS" out\logs\oms_mix.log)) { "STOPPED: a shot is closer than its paper size (shot_mix), nothing recorded. Re-stage it on stills." ; exit 1 }
if ($mode -eq "raw") { $env:REC_POLISH = "0" } else { $env:REC_SETGRADE = "projects\one-more-second\studio\setgrade.json" }
New-Item -ItemType Directory -Force $d | Out-Null; Remove-Item "$d\*.jpg" -ErrorAction SilentlyContinue
& $py scripts\roblox\studio_rec.py $shots $d --from 0 --to $count *> out\logs\oms_$name.log; Get-Content out\logs\oms_$name.log -Tail 1
"frames: " + (Get-ChildItem "$d\*.jpg").Count
& $py scripts\roblox\video_check.py $d --cuts out\one-more-second\s${n}_cuts.txt *> out\logs\oms_${name}_video.log; Get-Content out\logs\oms_${name}_video.log -Tail 10
if ($mode -ne "raw") { if ($day) { & $py scripts\roblox\look_check.py $d --day *> out\logs\oms_${name}_look.log } else { & $py scripts\roblox\look_check.py $d *> out\logs\oms_${name}_look.log }; Get-Content out\logs\oms_${name}_look.log -Tail 12 }
& $py projects\one-more-second\studio\strip.py $d "out\one-more-second\${name}_strip.jpg" 4
