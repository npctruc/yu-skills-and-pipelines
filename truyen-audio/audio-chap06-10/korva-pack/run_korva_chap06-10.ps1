# Korva Phuong Linh chap06-10 HTST+STTH tren may Ken - moi thu D:\Projects, khong ghi C:
# Giai nen zip vao D:\Projects\truyen-audio\chap06-10 (ra korva-pack\), roi chay file nay.
# venv/model/cache dung san o D:\Projects\truyen-audio\korva; scripts/output nam trong pack.
$ErrorActionPreference = 'Continue'
$pack = $PSScriptRoot
if (-not $pack) { $pack = 'D:\Projects\truyen-audio\chap06-10\korva-pack' }
$base = 'D:\Projects\truyen-audio\korva'
$transfer = 'D:\Projects\yu-transfer'
foreach ($d in @("$base\tmp","$base\cache\hf","$base\cache\pip","$base\cache\uv","$pack\output",$transfer)) {
  New-Item -ItemType Directory -Force -Path $d | Out-Null
}
$env:TEMP = "$base\tmp"; $env:TMP = "$base\tmp"
$env:HF_HOME = "$base\cache\hf"; $env:PIP_CACHE_DIR = "$base\cache\pip"; $env:UV_CACHE_DIR = "$base\cache\uv"
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:PATH = "$base\venv\Lib\site-packages\nvidia\cu13\bin\x86_64;$base\venv\Lib\site-packages\nvidia\cudnn\bin;$env:PATH"
$py = "$base\venv\Scripts\python.exe"
if (-not (Test-Path $py)) { Write-Host "THIEU venv python: $py"; exit 1 }
if (-not (Test-Path "$pack\korva_chapter.py")) { Write-Host "THIEU $pack\korva_chapter.py"; exit 1 }
$chaps = @('htst-chap-06','htst-chap-07','htst-chap-08','htst-chap-09','htst-chap-10',
           'stth-chap-06','stth-chap-07','stth-chap-08','stth-chap-09','stth-chap-10')
$ok = 0
foreach ($c in $chaps) {
  $txt = "$pack\scripts\$c.txt"; $wav = "$pack\output\$c.wav"; $srt = "$pack\output\$c.srt"
  if (-not (Test-Path $txt)) { Write-Host "THIEU $txt"; continue }
  if ((Test-Path $wav) -and (Test-Path $srt) -and (Test-Path "$wav.json") -and ((Get-Item $wav).Length -gt 0)) {
    Write-Host "SKIP $c"
  } else {
    $t0 = Get-Date
    & $py "$pack\korva_chapter.py" $txt $wav $srt --device auto
    if ($LASTEXITCODE -ne 0) { Write-Host "LOI $c exit=$LASTEXITCODE"; continue }
    Write-Host "$c xong trong $((Get-Date)-$t0)"
  }
  if ((Test-Path $wav) -and (Test-Path $srt) -and (Test-Path "$wav.json")) {
    Copy-Item $wav,$srt,"$wav.json" $transfer -Force
    Write-Host "COPIED $c -> yu-transfer"
    $ok++
  } else { Write-Host "THIEU OUTPUT $c (wav/srt/json)" }
}
Write-Host "KORVA $ok/10"
if ($ok -ne 10) { exit 1 }
Write-Host 'ALL_OK'
