$ErrorActionPreference='Continue'
$ff = (Get-Command ffmpeg -ErrorAction SilentlyContinue).Source
if (-not $ff) { $wg = Get-ChildItem "$env:LOCALAPPDATA\Microsoft\WinGet\Packages\Gyan.FFmpeg*\*\bin\ffmpeg.exe" -ErrorAction SilentlyContinue | Select-Object -First 1; if ($wg) { $ff=$wg.FullName } }
if (-not $ff) { foreach ($p in @('E:\Program\ffmpeg\bin\ffmpeg.exe','D:\Program\ffmpeg\bin\ffmpeg.exe','C:\ffmpeg\bin\ffmpeg.exe')) { if (Test-Path $p) { $ff=$p; break } } }
Write-Output "FFMPEG=$ff"
if (-not $ff) { exit 2 }
New-Item -ItemType Directory -Path 'D:\Projects\Youtube\Final_Videos' -Force | Out-Null
Get-ChildItem 'D:\Projects\Youtube\render\out\*.webm' | Where-Object { $_.BaseName -match '^0(3[1-9]|40)_' } | ForEach-Object {
  $slug = $_.BaseName
  $mix = "D:\Projects\Youtube\mixes\$slug.wav"
  $out = "D:\Projects\Youtube\Final_Videos\$slug.mp4"
  if ((Test-Path $mix) -and -not (Test-Path $out)) {
    & $ff -y -v error -i $_.FullName -i $mix -map 0:v -map 1:a -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -r 30 -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000" -c:a aac -b:a 160k -shortest -movflags +faststart $out
    Write-Output "MUXED $slug"
  }
}
Get-ChildItem 'D:\Projects\Youtube\Final_Videos\*.mp4' | ForEach-Object { Write-Output ("FINAL {0} {1}" -f $_.Name, $_.Length) }

$probe = Join-Path (Split-Path $ff -Parent) 'ffprobe.exe'
Get-ChildItem 'D:\Projects\Youtube\Final_Videos\*.mp4' | Where-Object { $_.BaseName -match '^0(3[1-9]|40)_' } | Sort-Object Name | ForEach-Object {
  $info = & $probe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate -show_entries format=duration -of csv=p=0 $_.FullName
  Write-Output ("VERIFY {0} {1} {2}" -f $_.Name, $_.Length, ($info -join ' '))
}
