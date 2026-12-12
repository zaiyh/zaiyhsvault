# Review sheet: push Shots.lua, render one frame per shot (at fraction F of each shot), split the sheet for viewing.
# usage (studio folder): powershell -File scripts\roblox\rec_mids.ps1 <Shots.lua> <sheet.jpg> [F] [firstShot] [lastShot]
param($shots, $sheet, $f = 0.6, $first = 1, $last = 999)
$py = ".venv\Scripts\python.exe"
& $py scripts\roblox\studio_rec.py $shots out\sky-drill\review --push-only | Out-Null
$mids = & $py -c "import sys;sys.path.insert(0,r'scripts\roblox');from studio_mcp import Studio;s=Studio(studio_id='3d1b6c90-5281-44a0-945d-9d8aae713e1a');m=s.luau('return require(game.ServerStorage.Shots).mids($f)').split(',');print(','.join(m[$first-1:$last]));s.close()"
if (-not $mids) { Write-Output "no frames (module error?)"; exit 1 }
& $py scripts\roblox\studio_rec.py $shots out\sky-drill\review --frames $mids --sheet $sheet *> out\logs\rec_sheet.log
Get-Content out\logs\rec_sheet.log -Tail 3
& $py -c "from PIL import Image; im=Image.open(r'$sheet'); w,h=im.size; [im.crop((0,y,w,min(h,y+1000))).resize((w//2,min(1000,h-y)//2)).save(r'$sheet'.replace('.jpg',f'_{k}.jpg')) for k,y in enumerate(range(0,h,1000))]"
