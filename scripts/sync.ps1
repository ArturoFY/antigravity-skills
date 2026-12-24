<#
.SYNOPSIS
    Syncs skills from this repository into Antigravity's global skills directory
    ($HOME\.gemini\config\skills) so they work across all projects on Windows.

.EXAMPLE
    .\scripts\sync.ps1
    .\scripts\sync.ps1 -Pull
    .\scripts\sync.ps1 -Target "C:\path\to\project\.agents\skills"
#>
[CmdletBinding()]
param(
    [switch]$Pull,
    [string]$Target = (Join-Path $HOME ".gemini\config\skills")
)

$ErrorActionPreference = "Stop"

$RepoRoot = Split-Path -Parent $PSScriptRoot
$SkillsSrc = Join-Path $RepoRoot "skills"

if ($Pull) {
    Write-Host "Pulling latest skills from git..."
    git -C $RepoRoot pull --ff-only
}

if (-not (Test-Path $Target)) {
    New-Item -ItemType Directory -Path $Target -Force | Out-Null
}

$count = 0
Get-ChildItem -Path $SkillsSrc -Directory | ForEach-Object {
    $skillFile = Join-Path $_.FullName "SKILL.md"
    if (Test-Path $skillFile) {
        $dest = Join-Path $Target $_.Name
        if (Test-Path $dest) {
            Remove-Item -Path $dest -Recurse -Force
        }
        Copy-Item -Path $_.FullName -Destination $dest -Recurse -Force
        Write-Host "  [copied] $($_.Name) -> $dest"
        $count++
    }
}

Write-Host ""
Write-Host "Synced $count skill(s) to $Target."
