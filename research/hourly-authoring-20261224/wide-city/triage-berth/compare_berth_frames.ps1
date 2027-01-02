param(
    [Parameter(Mandatory=$true)][string]$Stock,
    [Parameter(Mandatory=$true)][string]$Candidate
)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
# Fixed 1440x900 Workbench witness view. The rectangle encloses both posts,
# the air clearance and the physical deck, excluding chrome and rulers.
$region = [System.Drawing.Rectangle]::new(450, 298, 435, 300)
function Compare-Frame([string]$Name) {
    $lhs = Join-Path $Stock $Name
    $rhs = Join-Path $Candidate $Name
    $a = [System.Drawing.Bitmap]::new($lhs)
    try {
        $b = [System.Drawing.Bitmap]::new($rhs)
        try {
            if ($a.Width -ne 1440 -or $a.Height -ne 900 -or $b.Width -ne 1440 -or $b.Height -ne 900) {
                throw "Expected a matched 1440x900 witness frame: $Name"
            }
            $changed = 0
            $minX=1440; $minY=900; $maxX=-1; $maxY=-1
            for ($y=$region.Top; $y -lt $region.Bottom; $y++) {
                for ($x=$region.Left; $x -lt $region.Right; $x++) {
                    if ($a.GetPixel($x,$y).ToArgb() -ne $b.GetPixel($x,$y).ToArgb()) {
                        $changed++
                        if ($x -lt $minX) { $minX=$x }
                        if ($x -gt $maxX) { $maxX=$x }
                        if ($y -lt $minY) { $minY=$y }
                        if ($y -gt $maxY) { $maxY=$y }
                    }
                }
            }
            $delta = if ($changed) { @($minX,$minY,$maxX,$maxY) } else { $null }
            return [ordered]@{ frame=$Name; changed_pixels=$changed; changed_bounds_inclusive=$delta;
                stock_sha256=(Get-FileHash -LiteralPath $lhs).Hash.ToLowerInvariant();
                candidate_sha256=(Get-FileHash -LiteralPath $rhs).Hash.ToLowerInvariant() }
        } finally { $b.Dispose() }
    } finally { $a.Dispose() }
}
$decor = Compare-Frame '00-approach-decor.png'
$play = Compare-Frame '01-approach-play-only.png'
[ordered]@{ framebuffer=@(1440,900); roi=@($region.X,$region.Y,$region.Width,$region.Height);
    decorated=$decor; play_only=$play } | ConvertTo-Json -Depth 5
if ($decor.changed_pixels -le 0 -or $play.changed_pixels -ne 0) {
    throw 'Expected a visible rear-only delta and exact Play-only ROI.'
}
