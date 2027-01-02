param([Parameter(Mandatory=$true)][string]$Root)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
# Cell-center samples along y62 in the fixed Workbench camera witness.
# The numbers are framebuffer coordinates, not auxiliary simulation fields.
function Sample-Run([string]$Label) {
    $rows = foreach ($t in 0,8,32,64,112) {
        $f = Join-Path $Root ('Render/{0}-t{1:00}.png' -f $Label,$t)
        $b = [System.Drawing.Bitmap]::new($f)
        try {
            if ($b.Width -ne 1440 -or $b.Height -ne 900) {throw "Expected 1440x900 capture"}
            $brightWire = @(foreach ($x in 35..88) {
                $p=$b.GetPixel(150+7*$x,502)
                if ($p.G -ge 180 -and $p.B -ge 170 -and $p.G -ge $p.R+20) {$x}
            })
            $amberMesh = @(foreach ($x in 89..123) {
                $p=$b.GetPixel(150+7*$x,502)
                if ($p.R -ge 145 -and $p.R -ge $p.G+30 -and $p.B -le 130) {$x}
            })
            [ordered]@{tick=$t;cyan_wire_columns=$brightWire;amber_mesh_columns=$amberMesh}
        } finally { $b.Dispose() }
    }
    return [ordered]@{label=$Label;observations=@($rows)}
}
$result = @('SignalIntact','SignalNoSource','SignalBroken','SignalInhibited' | ForEach-Object {Sample-Run $_})
if ($result[0].observations[-1].amber_mesh_columns.Count -ne 35) {throw "Intact output did not turn amber"}
foreach ($i in 1,2,3) {
    foreach ($row in $result[$i].observations) {
        if ($row.amber_mesh_columns.Count -ne 0) {throw "A control reached the output"}
    }
}
$result | ConvertTo-Json -Depth 6

