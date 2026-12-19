param([string]$Dest)
$ErrorActionPreference = 'Stop'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$ProgressPreference = 'SilentlyContinue'

$zip = Join-Path $env:TEMP 'ffmpeg_ls.zip'
$tmp = Join-Path $env:TEMP 'ffmpeg_ls_x'
if (Test-Path $zip) { Remove-Item $zip -Force }
if (Test-Path $tmp) { Remove-Item $tmp -Recurse -Force }

$urls = @(
  'https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip',
  'https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-win64-gpl.zip'
)
foreach ($u in $urls) {
  try { Invoke-WebRequest -Uri $u -OutFile $zip; if (Test-Path $zip) { break } } catch { }
}
if (-not (Test-Path $zip)) { exit 1 }

Expand-Archive -LiteralPath $zip -DestinationPath $tmp -Force
foreach ($n in 'ffmpeg.exe', 'ffprobe.exe') {
  $f = Get-ChildItem $tmp -Recurse -Filter $n | Select-Object -First 1
  if ($f) { Copy-Item $f.FullName (Join-Path $Dest $n) -Force }
}
Remove-Item $zip -Force -ErrorAction SilentlyContinue
Remove-Item $tmp -Recurse -Force -ErrorAction SilentlyContinue
if (-not (Test-Path (Join-Path $Dest 'ffmpeg.exe'))) { exit 2 }
exit 0
