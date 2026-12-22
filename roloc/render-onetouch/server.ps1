param([string]$Root = "D:\Projects\Youtube\render\bundle", [int]$Port = 8123)
$listener = New-Object System.Net.HttpListener
$listener.Prefixes.Add("http://localhost:$Port/")
$listener.Prefixes.Add("http://ken-laptop:$Port/")
$listener.Start()
Write-Output "SERVING $Root on $Port"
$mime = @{ ".html"="text/html"; ".js"="text/javascript"; ".mjs"="text/javascript"; ".json"="application/json"; ".css"="text/css"; ".png"="image/png"; ".jpg"="image/jpeg" }
while ($listener.IsListening) {
  try {
    $ctx = $listener.GetContext()
    $path = [System.Uri]::UnescapeDataString($ctx.Request.Url.AbsolutePath.TrimStart('/'))
    try { Add-Content -Path (Join-Path (Split-Path $Root -Parent) 'render.log') -Value ((Get-Date -Format 'HH:mm:ss') + ' REQ ' + $ctx.Request.HttpMethod + ' /' + $path) } catch {}
    if ($path -eq 'log') {
      $logFile = Join-Path (Split-Path $Root -Parent) 'render.log'
      Add-Content -Path $logFile -Value ((Get-Date -Format 'HH:mm:ss') + ' ' + $ctx.Request.QueryString['m'])
      $msg = [System.Text.Encoding]::UTF8.GetBytes('OK')
      $ctx.Response.ContentLength64 = $msg.Length
      $ctx.Response.OutputStream.Write($msg, 0, $msg.Length)
      $ctx.Response.OutputStream.Close()
      continue
    }
    if ($ctx.Request.HttpMethod -eq 'POST' -and $path -eq 'upload') {
      $name = [System.IO.Path]::GetFileName($ctx.Request.QueryString['name'])
      $outDir = Join-Path (Split-Path $Root -Parent) 'out'
      New-Item -ItemType Directory -Path $outDir -Force | Out-Null
      $dest = Join-Path $outDir $name
      $fs = [System.IO.File]::Create($dest)
      $ctx.Request.InputStream.CopyTo($fs)
      $fs.Close()
      $msg = [System.Text.Encoding]::UTF8.GetBytes("SAVED $name")
      $ctx.Response.ContentLength64 = $msg.Length
      $ctx.Response.OutputStream.Write($msg, 0, $msg.Length)
      $ctx.Response.OutputStream.Close()
      continue
    }
    if ([string]::IsNullOrEmpty($path)) { $path = "play.html" }
    $file = Join-Path $Root $path
    if (Test-Path $file -PathType Leaf) {
      $bytes = [System.IO.File]::ReadAllBytes($file)
      $ext = [System.IO.Path]::GetExtension($file).ToLower()
      $ctx.Response.ContentType = if ($mime.ContainsKey($ext)) { $mime[$ext] } else { "application/octet-stream" }
      $ctx.Response.ContentLength64 = $bytes.Length
      $ctx.Response.OutputStream.Write($bytes, 0, $bytes.Length)
    } else {
      $ctx.Response.StatusCode = 404
    }
    $ctx.Response.OutputStream.Close()
  } catch { }
}
