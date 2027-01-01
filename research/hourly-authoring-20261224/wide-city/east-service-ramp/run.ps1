param([ValidateSet('candidate','stock','portal')][string]$Arm='candidate',[ValidateSet('upper','lower')][string]$Route='upper',[switch]$Render)
$ErrorActionPreference='Stop'
$root=$PSScriptRoot
$runtime=Join-Path $HOME 'Dot-Matterworks-20261229-1633'
$project=Join-Path $runtime 'godot'
$exe=Join-Path $runtime 'Godot_v4.7-stable_win64_console.exe'
$prior=Join-Path $HOME 'wide-city-dec31-2120-east-underpass\deck-only'
$env:WIDE_FIXTURE=$root
$env:WIDE_RECIPE="$root\$Arm-frame.json"
$env:WIDE_ARM=$Arm;$env:WIDE_ROUTE=$Route;$env:CLASP_RENDER=if($Render){'1'}else{'0'}
$slot=Join-Path $root ($Arm+ $(if($Render){'-portal-visual'}else{'-'+$Route}))
foreach($name in 'Data','Local','Temp'){New-Item -ItemType Directory -Path (Join-Path $slot $name) -Force | Out-Null}
$env:APPDATA=Join-Path $slot Data;$env:LOCALAPPDATA=Join-Path $slot Local;$env:TEMP=Join-Path $slot Temp;$env:TMP=$env:TEMP;$env:USERPROFILE=$env:APPDATA;$env:CLASP_WIDE_PROOF=$slot
$a=@('--path',$project,'--audio-driver','Dummy','--rendering-method','gl_compatibility','--script',(Join-Path $root 'route.gd'),'--log-file',(Join-Path $slot 'native.log'))
if($Render){
 Add-Type -Path (Join-Path $HOME 'ACAC-Native-Dab-20261220/isolated-desktop.cs')
 $lease=[Threading.Mutex]::new($false,'Local\CyberSand-Acac-Native-Capture-Intake-v1');$locked=$false
 try{try{$locked=$lease.WaitOne(0)}catch [Threading.AbandonedMutexException]{$locked=$true};if(!$locked){Write-Output 'GPU lease occupied';exit 0};[AcacHidden]::Run($exe,((@($exe)+$a|%{'"'+$_+'"'}) -join ' '),$project,180000)}finally{if($locked){$lease.ReleaseMutex()};$lease.Dispose()}
}else{
 $line=((@('--headless')+$a)|%{'"'+$_+'"'}) -join ' '
 $p=Start-Process $exe -ArgumentList $line -WorkingDirectory $project -WindowStyle Hidden -RedirectStandardOutput (Join-Path $slot 'out.txt') -RedirectStandardError (Join-Path $slot 'err.txt') -PassThru -Wait
 if($p.ExitCode -notin 0,3){throw "native exit $($p.ExitCode)"}; Write-Output "native exit $($p.ExitCode)"
}
Get-Content (Join-Path $slot 'native.log') -Tail 4


