# Registers the "AI - daily-brief" scheduled task (run in an Admin PowerShell).
$project = "C:\ai\agents\daily-brief"
$uv = (Get-Command uv).Source

$action = New-ScheduledTaskAction -Execute $uv `
    -Argument "run --project $project daily-brief" -WorkingDirectory $project
$trigger = New-ScheduledTaskTrigger -Daily -At 6:00
$principal = New-ScheduledTaskPrincipal -UserId "$env:USERDOMAIN\$env:USERNAME" `
    -LogonType S4U -RunLevel Limited
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable `
    -ExecutionTimeLimit (New-TimeSpan -Minutes 30) `
    -RestartCount 2 -RestartInterval (New-TimeSpan -Minutes 10)

Register-ScheduledTask -TaskName "AI - daily-brief" -Action $action -Trigger $trigger `
    -Principal $principal -Settings $settings -Force