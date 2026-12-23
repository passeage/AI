$ErrorActionPreference = "Continue"
Write-Host "=== AI Blender Cinematic Studio: Environment Check ===" -ForegroundColor Cyan
Write-Host ("OS: " + (Get-CimInstance Win32_OperatingSystem).Caption)
Write-Host ("PowerShell: " + $PSVersionTable.PSVersion)
foreach ($cmd in @("git", "node", "npm", "python", "py")) {
    $found = Get-Command $cmd -ErrorAction SilentlyContinue
    if ($found) { Write-Host ("{0}: {1}" -f $cmd, $found.Source) }
    else { Write-Host ("{0}: not found" -f $cmd) }
}
$foundBlender = $false
foreach ($base in @("$env:ProgramFiles\Blender Foundation", "$env:LOCALAPPDATA\Programs\Blender Foundation")) {
    if (Test-Path $base) {
        Get-ChildItem $base -Directory -ErrorAction SilentlyContinue | ForEach-Object {
            $exe = Join-Path $_.FullName "blender.exe"
            if (Test-Path $exe) { Write-Host ("Blender: " + $exe); $foundBlender = $true }
        }
    }
}
if (-not $foundBlender) { Write-Host "Blender not found in common install paths." }
$nvidia = Get-Command nvidia-smi -ErrorAction SilentlyContinue
if ($nvidia) { & $nvidia.Source } else { Write-Host "nvidia-smi not found." }
Write-Host "Check complete. No system changes were made." -ForegroundColor Green
