<#
Roloc render one-touch — chay tren may Ken, chi dung D:\Projects (khong o C).
Mot lenh duy nhat: giai nen bundle -> bat server local -> mo Chrome render FAST
(WebCodecs/NVENC, timestamp tong hop dung 30fps) -> mux mix.wav chuan loudnorm
-> verify ffprobe -> don trung gian -> ghi result.json.

Vi sao nhanh hon cach cu:
- play.html ?queue=1 goi renderQueue (MediaRecorder realtime ~170s, tut ~28.5fps
  nhu v60). Script nay patch thanh renderQueueFast (da co san trong play.html
  nhung chua duoc kich hoat tu dong): encode tung frame bang WebCodecs,
  timestamp 30fps chuan, khong phu thuoc toc do realtime.
- Khong thao tac tay qua Windows Admin Center tung buoc; moi buoc ghi log
  kem timestamp vao render-onetouch.log de bao tien do cu the.

Cach goi (tren may Ken):
  powershell -ExecutionPolicy Bypass -File D:\Projects\Youtube\render-onetouch\render-onetouch.ps1 `
    -BundleZip D:\Projects\Youtube\render\incoming\render-bundle_101.zip `
    -MixWav    D:\Projects\Youtube\render\incoming\mix.wav `
    -OutMp4    D:\Projects\Youtube\101_bang-diem-tu-te_TEST.mp4
#>
param(
  [Parameter(Mandatory=$true)][string]$BundleZip,
  [Parameter(Mandatory=$true)][string]$MixWav,
  [Parameter(Mandatory=$true)][string]$OutMp4,
  [string]$RenderRoot = "D:\Projects\Youtube\render",
  [int]$Port = 8123,
  [int]$TimeoutSec = 900
)
$ErrorActionPreference = "Stop"
foreach ($p in @($BundleZip, $MixWav, $OutMp4, $RenderRoot)) {
  if ($p -notlike "D:\Projects\*") { throw "Chi duoc dung D:\Projects, tu choi: $p" }
}
$bundleDir = Join-Path $RenderRoot "bundle"
$outDir    = Join-Path $RenderRoot "out"
$logFile   = Join-Path $RenderRoot "render-onetouch.log"
$resultFile= Join-Path $RenderRoot "result.json"
function Log($m) {
  $line = (Get-Date -Format "yyyy-MM-dd HH:mm:ss") + " " + $m
  Add-Content -Path $logFile -Value $line
  Write-Output $line
}
$t0 = Get-Date
New-Item -ItemType Directory -Path $RenderRoot, $outDir -Force | Out-Null
"" | Set-Content $logFile
Log "START bundle=$BundleZip mix=$MixWav out=$OutMp4"

# 1) Giai nen bundle sach (chi trong RenderRoot)
if (Test-Path $bundleDir) { Remove-Item $bundleDir -Recurse -Force }
Expand-Archive -Path $BundleZip -DestinationPath $bundleDir -Force
if (-not (Test-Path (Join-Path $bundleDir "play.html"))) { throw "Bundle thieu play.html" }
if (-not (Test-Path (Join-Path $bundleDir "manifest.json"))) { throw "Bundle thieu manifest.json" }
Log "UNZIPPED"

# 2) Patch play.html: queue=fast -> renderQueueFast (khong sua ban goc phia Yu)
$play = Join-Path $bundleDir "play.html"
$html = Get-Content $play -Raw
if ($html -notmatch "renderQueueFast") { throw "play.html khong co renderQueueFast, dung lai" }
$html = $html -replace "get\('queue'\) === '1'\) \{\s*window\.renderQueue\('manifest\.json'\)",
                       "get('queue') === 'fast') { window.renderQueueFast('manifest.json')"
Set-Content -Path $play -Value $html -NoNewline
if ((Get-Content $play -Raw) -notmatch "queue'\) === 'fast'") { throw "Patch queue=fast that bai" }
Log "PATCHED queue=fast"

# 3) Bat server local neu chua chay (server.ps1 di kem bundle render cu)
$serverLog = Join-Path $RenderRoot "render.log"
"" | Set-Content $serverLog
$listening = $false
try { $listening = (Test-NetConnection -ComputerName localhost -Port $Port -WarningAction SilentlyContinue).TcpTestSucceeded } catch {}
if (-not $listening) {
  $serverPs1 = Join-Path (Split-Path $PSCommandPath -Parent) "server.ps1"
  if (-not (Test-Path $serverPs1)) { throw "Thieu server.ps1 canh script nay" }
  Start-Process powershell -WindowStyle Hidden -ArgumentList @(
    "-ExecutionPolicy","Bypass","-File",$serverPs1,"-Root",$bundleDir,"-Port",$Port)
  for ($i=0; $i -lt 30; $i++) {
    Start-Sleep -Milliseconds 500
    try { if ((Test-NetConnection -ComputerName localhost -Port $Port -WarningAction SilentlyContinue).TcpTestSucceeded) { break } } catch {}
  }
}
Log "SERVER port=$Port"

# 4) Mo Chrome foreground render fast, cho QUEUE_DONE trong render.log
$chrome = "C:\Program Files\Google\Chrome\Application\chrome.exe"
if (-not (Test-Path $chrome)) { $chrome = "C:\Program Files (x86)\Google\Chrome\Application\chrome.exe" }
if (-not (Test-Path $chrome)) { throw "Khong tim thay chrome.exe" }
# Dung Chrome san cua Ken (da dang nhap, GPU RTX): chi mo them 1 tab localhost,
# render xong dong tab do. Khong mo trinh duyet/profile rieng.
Start-Process $chrome -ArgumentList @("http://localhost:$Port/play.html?queue=fast")
Log "CHROME_OPENED queue=fast"
$deadline = (Get-Date).AddSeconds($TimeoutSec)
$done = $false
while ((Get-Date) -lt $deadline) {
  Start-Sleep -Seconds 3
  $tail = Get-Content $serverLog -Tail 5 -ErrorAction SilentlyContinue
  if ($tail -match "QUEUE_DONE") { $done = $true; break }
  if ($tail -match "QUEUE_ERROR|PAGE_ERROR") { throw "Render loi: $($tail -join ' | ')" }
  $prog = ($tail | Select-String "FAST_PROGRESS" | Select-Object -Last 1)
  if ($prog) { Log ("PROGRESS " + $prog.Line) }
}
if (-not $done) { throw "Render qua $TimeoutSec giay chua xong, xem $serverLog" }
Log "RENDER_DONE"

# 5) Mux: video fast mp4 (720x1280) + mix.wav -> 1080x1920 30fps, loudnorm -14, AAC 48kHz mono
$rawMp4 = Get-ChildItem $outDir -Filter *.mp4 | Sort-Object LastWriteTime -Descending | Select-Object -First 1
if (-not $rawMp4) { throw "Khong thay mp4 raw trong $outDir" }
$manifest = Get-Content (Join-Path $bundleDir "manifest.json") -Raw | ConvertFrom-Json
$total = ($manifest[0].durations | Measure-Object -Sum).Sum
& ffmpeg -y -v error -i $rawMp4.FullName -i $MixWav `
  -map 0:v -map 1:a -vf "scale=1080:1920:flags=lanczos,fps=30" `
  -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000" `
  -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p `
  -c:a aac -b:a 160k -ac 1 -t $total -movflags +faststart $OutMp4
if ($LASTEXITCODE -ne 0) { throw "ffmpeg mux loi $LASTEXITCODE" }
Log "MUX_DONE total=$([math]::Round($total,3))s"

# 6) Verify bang ffprobe, ghi result.json (bang chung that, khong doan)
$probe = & ffprobe -v error -show_entries "stream=codec_type,width,height,r_frame_rate,sample_rate,channels" `
  -show_entries "format=duration,size" -of json $OutMp4 | ConvertFrom-Json
$secs = [math]::Round(((Get-Date) - $t0).TotalSeconds, 1)
$result = [ordered]@{
  out = $OutMp4; seconds_total = $secs
  duration = [double]$probe.format.duration; size = [long]$probe.format.size
  streams = $probe.streams; finished_at = (Get-Date -Format "yyyy-MM-dd HH:mm:ss")
}
$result | ConvertTo-Json -Depth 5 | Set-Content $resultFile
Log "VERIFIED duration=$($result.duration) size=$($result.size) total=${secs}s"

# 7) Don trung gian (giu log + result), khong xoa file dich
Remove-Item $rawMp4.FullName -Force -ErrorAction SilentlyContinue
Log "CLEANED raw mp4"
Write-Output "DONE $OutMp4 ${secs}s"
