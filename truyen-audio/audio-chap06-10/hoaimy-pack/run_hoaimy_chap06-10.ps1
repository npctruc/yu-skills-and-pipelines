# HoaiMy chap06-10 CNND+PT tren may Ken - moi thu D:\Projects, khong ghi C:
# Giai nen zip vao D:\Projects\truyen-audio\chap06-10 (ra hoaimy-pack\), roi chay file nay.
$ErrorActionPreference = 'Continue'
$pack = $PSScriptRoot
if (-not $pack) { $pack = 'D:\Projects\truyen-audio\chap06-10\hoaimy-pack' }
$base = 'D:\Projects\truyen-audio\hoaimy'
$transfer = 'D:\Projects\yu-transfer'
foreach ($d in @("$base\tmp","$base\cache\pip","$pack\output",$transfer)) {
  New-Item -ItemType Directory -Force -Path $d | Out-Null
}
$env:TEMP = "$base\tmp"; $env:TMP = "$base\tmp"
$env:PIP_CACHE_DIR = "$base\cache\pip"
$env:PYTHONDONTWRITEBYTECODE = '1'
$py = "$base\venv\Scripts\python.exe"
if (-not (Test-Path $py)) { Write-Host "THIEU venv python: $py"; exit 1 }
foreach ($tool in @('ffmpeg','ffprobe')) {
  if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) { Write-Host "THIEU $tool tren PATH"; exit 1 }
}
$chaps = @('cnnd-chap-06','cnnd-chap-07','cnnd-chap-08','cnnd-chap-09','cnnd-chap-10',
           'pt-chap-06','pt-chap-07','pt-chap-08','pt-chap-09','pt-chap-10')
foreach ($c in $chaps) {
  if (-not (Test-Path "$pack\scripts\$c.txt")) { Write-Host "THIEU $pack\scripts\$c.txt"; exit 1 }
}
& $py "$pack\chunk_hoaimy_20.py"
if ($LASTEXITCODE -ne 0) { Write-Host "LOI chunk_hoaimy_20.py exit=$LASTEXITCODE"; exit $LASTEXITCODE }
$ok = 0
foreach ($c in $chaps) {
  $mp3 = "$pack\output\$c.mp3"; $srt = "$pack\output\$c.srt"
  if ((Test-Path $mp3) -and (Test-Path $srt) -and ((Get-Item $mp3).Length -gt 0) -and ((Get-Item $srt).Length -gt 0)) {
    Copy-Item $mp3,$srt $transfer -Force
    Write-Host "COPIED $c -> yu-transfer"
    $ok++
  } else { Write-Host "THIEU OUTPUT $c" }
}
Write-Host "HOAIMY $ok/10"
if ($ok -ne 10) { exit 1 }
Write-Host 'ALL_OK'
