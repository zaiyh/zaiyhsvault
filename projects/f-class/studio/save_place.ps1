# saves ONLY our own Studio window: finds it by title, checks it is really in front, then presses Ctrl+S
param([string]$name = 'f-class')
Add-Type -AssemblyName System.Windows.Forms
Add-Type 'using System;using System.Runtime.InteropServices;public class W{[DllImport("user32.dll")]public static extern bool SetForegroundWindow(IntPtr h);[DllImport("user32.dll")]public static extern IntPtr GetForegroundWindow();[DllImport("user32.dll")]public static extern bool ShowWindow(IntPtr h,int n);[DllImport("user32.dll")]public static extern bool IsIconic(IntPtr h);}'
$p = @(Get-Process RobloxStudioBeta | Where-Object { $_.MainWindowTitle -like "*\$name.rbxlx*" }); if ($p.Count -ne 1) { "found $($p.Count) windows"; exit 1 }
$h = $p[0].MainWindowHandle; $f = "$PSScriptRoot\place\$name.rbxlx"; $b = (Get-Item $f).LastWriteTime
[void][W]::ShowWindow($h, 6); Start-Sleep -Milliseconds 400; [void][W]::ShowWindow($h, 9); Start-Sleep -Milliseconds 400
[void](New-Object -ComObject WScript.Shell).AppActivate($p[0].Id); [void][W]::SetForegroundWindow($h); Start-Sleep -Milliseconds 600
if ([W]::GetForegroundWindow() -ne $h) { 'our window did not come to the front: nothing pressed'; exit 1 }
[System.Windows.Forms.SendKeys]::SendWait('^s')
for ($i = 0; $i -lt 180; $i++) { Start-Sleep -Seconds 1; if ((Get-Item $f).LastWriteTime -gt $b) { break } }
do { $z = (Get-Item $f).Length; Start-Sleep -Seconds 2 } while ((Get-Item $f).Length -ne $z)
$g = Get-Item $f; "$($g.Length) bytes, $($g.LastWriteTime)"

