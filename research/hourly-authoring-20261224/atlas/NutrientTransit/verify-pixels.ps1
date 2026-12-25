param([Parameter(Mandatory)][string]$Root)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$r=[ordered]@{}
foreach($name in 'FedIntact','FedGap','NoFeed','NoTip'){
    $path=Join-Path $Root "Render/$name-t400.png"
    $im=[Drawing.Bitmap]::new($path)
    try {
        $at=$im.GetPixel(949,466)
        $bottom=$im.GetPixel(949,578)
        $r[$name]=[ordered]@{above_gap_rgb=@($at.R,$at.G,$at.B);outlet_rgb=@($bottom.R,$bottom.G,$bottom.B)}
    } finally {$im.Dispose()}
}
function Live($rgb){return ($rgb[0] -ge 120 -and $rgb[1] -ge 170)}
if(!(Live $r.FedIntact.outlet_rgb) -or (Live $r.FedIntact.above_gap_rgb) -or
   !(Live $r.FedGap.above_gap_rgb) -or (Live $r.FedGap.outlet_rgb) -or
   (Live $r.NoFeed.above_gap_rgb) -or (Live $r.NoFeed.outlet_rgb) -or !(Live $r.NoTip.outlet_rgb)){
     throw 'Native graphical packet controls did not match'
}
$r | ConvertTo-Json -Depth 4
