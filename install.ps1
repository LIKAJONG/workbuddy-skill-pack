$ErrorActionPreference = 'Stop'

$src = Join-Path $PSScriptRoot 'skills'
if (-not (Test-Path $src)) { throw "找不到 skills 目录: $src" }

$dest = Join-Path $HOME '.workbuddy\skills'
New-Item -ItemType Directory -Force -Path $dest | Out-Null

$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$count = 0

foreach ($dir in Get-ChildItem -Path $src -Directory) {
    $target = Join-Path $dest $dir.Name
    if (Test-Path $target) {
        $bak = Join-Path $dest ("{0}.bak-{1}" -f $dir.Name, $stamp)
        Move-Item -Path $target -Destination $bak
        Write-Host "[备份] $($dir.Name) -> $([System.IO.Path]::GetFileName($bak))"
    }
    Copy-Item -Path $dir.FullName -Destination $target -Recurse -Force
    Write-Host "[安装] $($dir.Name)"
    $count++
}

Write-Host ""
Write-Host "完成：$count 个 skill 已安装到 $dest"
Write-Host "请重启 WorkBuddy 会话以加载新技能。"
