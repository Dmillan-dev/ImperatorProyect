[CmdletBinding()]
param(
    [ValidateSet("Status", "Offline", "Rehearse")]
    [string]$Mode = "Status",
    [string]$DecisionPath
)
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
if ($Mode -eq "Rehearse") {
    $arguments = @((Join-Path $PSScriptRoot "tfg/rehearse-local.py"))
    if ($DecisionPath) { $arguments += @("--decision", $DecisionPath) }
} else {
    $arguments = @((Join-Path $PSScriptRoot "operations.py"), $Mode.ToLowerInvariant())
    if ($DecisionPath) { $arguments += @("--decision", $DecisionPath) }
}
& python @arguments
exit $LASTEXITCODE
