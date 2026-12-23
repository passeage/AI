[CmdletBinding(SupportsShouldProcess=$true)]
param(
    [string]$RepoRoot = "",
    [string]$InstallRoot = (Join-Path $env:USERPROFILE ".workbuddy\skills"),
    [switch]$Force
)
$ErrorActionPreference = "Stop"
if ([string]::IsNullOrWhiteSpace($RepoRoot)) {
    $scriptDir = $PSScriptRoot
    if ([string]::IsNullOrWhiteSpace($scriptDir)) {
        $scriptPath = $MyInvocation.MyCommand.Path
        if ([string]::IsNullOrWhiteSpace($scriptPath)) {
            throw "Cannot determine installer location. Pass -RepoRoot explicitly."
        }
        $scriptDir = Split-Path -Parent $scriptPath
    }
    $RepoRoot = (Resolve-Path (Join-Path $scriptDir "..\..")).Path
}
$SkillNames = @(
    "character-production",
    "base-mesh-generation",
    "human-anatomy",
    "body-sculpting",
    "face-sculpting",
    "facial-features",
    "topology-retopology",
    "uv-baking",
    "skin-pbr",
    "clothing-cloth",
    "hair-grooming",
    "character-rigging",
    "facial-expressions",
    "character-quality-audit"
)
if (-not (Test-Path -LiteralPath $InstallRoot)) {
    New-Item -ItemType Directory -Path $InstallRoot -Force | Out-Null
}
$stamp = Get-Date -Format "yyyyMMdd-HHmmss"
foreach ($name in $SkillNames) {
    $source = Join-Path $RepoRoot ("skills\" + $name)
    $target = Join-Path $InstallRoot $name
    if (-not (Test-Path -LiteralPath (Join-Path $source "SKILL.md"))) {
        throw "Missing source Skill: $source\SKILL.md"
    }
    if (Test-Path -LiteralPath $target) {
        if (-not $Force) {
            Write-Warning "Skipping existing skill (use -Force to replace): $target"
            continue
        }
        $backup = "$target.backup-$stamp"
        if ($PSCmdlet.ShouldProcess($target, "Backup existing skill to $backup")) {
            Move-Item -LiteralPath $target -Destination $backup
        }
    }
    if ($PSCmdlet.ShouldProcess($target, "Install WorkBuddy skill $name")) {
        Copy-Item -LiteralPath $source -Destination $target -Recurse
        Write-Host "Installed: $target"
    }
}
Write-Host "Done. Restart or refresh WorkBuddy Skills if the new entries are not immediately visible."
