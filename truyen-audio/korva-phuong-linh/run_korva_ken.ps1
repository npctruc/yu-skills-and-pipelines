# Korva Phuong Linh tren may Ken - moi thu trong D:\Projects, khong ghi C
# Chay: powershell -NoProfile -ExecutionPolicy Bypass -File D:\Projects\truyen-audio\korva\run_korva_ken.ps1
$ErrorActionPreference = 'Stop'
$base = 'D:\Projects\truyen-audio\korva'
$transfer = 'D:\Projects\yu-transfer'
New-Item -ItemType Directory -Force "$base\tmp","$base\cache","$base\output","$base\scripts" | Out-Null
$env:TEMP = "$base\tmp"; $env:TMP = "$base\tmp"
$env:HF_HOME = "$base\cache\hf"; $env:PIP_CACHE_DIR = "$base\cache\pip"; $env:UV_CACHE_DIR = "$base\cache\uv"
$py = "$base\venv\Scripts\python.exe"
if (-not (Test-Path $py)) {
  # dung uv san co neu co, khong thi python he thong tao venv trong D
  $uv = Get-ChildItem 'D:\Projects\truyen-audio\tmp' -Filter 'uv.exe' -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1
  if ($uv) { & $uv.FullName venv "$base\venv" --seed } else { python -m venv "$base\venv" }
}
& $py -m pip install --upgrade pip
# GPU truoc (RTX 4060), loi thi CPU
& $py -m pip install korvatts onnxruntime-gpu
if ($LASTEXITCODE -ne 0) { & $py -m pip install korvatts onnxruntime }
& $py -c "import onnxruntime as o; print(o.get_available_providers())"
# 14 chap con lai: htst02-05 pt01-05 stth01-05 (cnnd1-5 + htst1 da co HoaiMy)
$chaps = @('htst-chap-02','htst-chap-03','htst-chap-04','htst-chap-05',
           'pt-chap-01','pt-chap-02','pt-chap-03','pt-chap-04','pt-chap-05',
           'stth-chap-01','stth-chap-02','stth-chap-03','stth-chap-04','stth-chap-05')
foreach ($c in $chaps) {
  $txt = "$base\scripts\$c.txt"; $wav = "$base\output\$c.wav"; $srt = "$base\output\$c.srt"
  if (-not (Test-Path $txt)) { Write-Host "THIEU $txt"; continue }
  if ((Test-Path $wav) -and (Test-Path $srt)) { Write-Host "SKIP $c"; }
  else {
    $t0 = Get-Date
    & $py "$base\korva_chapter.py" $txt $wav $srt --device auto 2>&1 | Tee-Object "$base\output\$c.log"
    Write-Host "$c xong trong $((Get-Date)-$t0)"
  }
  Copy-Item $wav,$srt,"$wav.json" $transfer -Force
  Write-Host "COPIED $c -> yu-transfer"
}
Write-Host 'ALL_OK'
