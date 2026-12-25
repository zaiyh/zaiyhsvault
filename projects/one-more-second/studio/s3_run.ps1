# Scene 3 (s12-s22): build, overlap_check, tech_check, record frames 0-430 (video frames 467-897), video_check, look_check --day.
# usage: powershell -File projects\one-more-second\studio\s3_run.ps1 <out name> [raw]
#   raw  = REC_POLISH=0 (for the grade search); without it the recorder polishes and grades with studio\setgrade.json
param([string]$name = "s3", [string]$mode = "")
Set-Location D:\zaiyhsvault
$env:PYTHONUTF8 = "1"; $env:REC_STUDIO = "0bf51726-7e8b-496e-9ccc-b7f986aa9f3e"; $env:STUDIO_ID = $env:REC_STUDIO
$py = ".\.venv\Scripts\python.exe"; $shots = "projects\one-more-second\studio\S3Shots.lua"; $d = "out\one-more-second\$name"
& $py projects\one-more-second\studio\build_s3.py | Out-Null
& $py scripts\roblox\overlap_check.py $shots --step 3 *> out\logs\oms_overlap.log; Get-Content out\logs\oms_overlap.log -Tail 4
& $py scripts\roblox\run_luau.py scripts\roblox\tech_check.luau 600 projects/one-more-second *> out\logs\oms_tech.log; Get-Content out\logs\oms_tech.log -Tail 2
& $py scripts\roblox\push_module.py $shots Shots | Out-Null
& $py scripts\roblox\run_luau.py scripts\roblox\shot_mix.luau 300 | Set-Content -Encoding ascii out\one-more-second\s3_shot_mix.txt
& $py scripts\roblox\shot_mix.py projects\one-more-second\shots.md out\one-more-second\s3_shot_mix.txt --part *> out\logs\oms_mix.log; Get-Content out\logs\oms_mix.log -Tail 14
if (-not (Select-String -Quiet "RESULT PASS" out\logs\oms_mix.log)) { "STOPPED: a shot is closer than its paper size (shot_mix), nothing recorded. Re-stage it on stills." ; exit 1 }
if ($mode -eq "raw") { $env:REC_POLISH = "0" } else { $env:REC_SETGRADE = "projects\one-more-second\studio\setgrade.json" }
New-Item -ItemType Directory -Force $d | Out-Null; Remove-Item "$d\*.jpg" -ErrorAction SilentlyContinue
& $py scripts\roblox\studio_rec.py $shots $d --from 0 --to 431 *> out\logs\oms_$name.log; Get-Content out\logs\oms_$name.log -Tail 1
"frames: " + (Get-ChildItem "$d\*.jpg").Count
"s12 0`ns13 31`ns14 61`ns15 108`ns16 153`ns17 181`ns18 206`ns19 252`ns20 295`ns21 330`ns22 378" | Set-Content -Encoding ascii out\one-more-second\s3_cuts.txt
& $py scripts\roblox\video_check.py $d --cuts out\one-more-second\s3_cuts.txt *> out\logs\oms_${name}_video.log; Get-Content out\logs\oms_${name}_video.log -Tail 10
if ($mode -ne "raw") { & $py scripts\roblox\look_check.py $d --day *> out\logs\oms_${name}_look.log; Get-Content out\logs\oms_${name}_look.log -Tail 12 }
& $py projects\one-more-second\studio\strip.py $d "out\one-more-second\${name}_strip.jpg" 4


