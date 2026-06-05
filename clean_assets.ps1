Add-Type -AssemblyName System.Drawing
$avatarDir = "c:\game\home\static\user\img\avatar"
$files = Get-ChildItem -Path $avatarDir -Filter "*.png"

foreach ($file in $files) {
    Write-Host "Processing $($file.Name)..."
    try {
        $img = [System.Drawing.Bitmap]::FromFile($file.FullName)
        $newImg = New-Object System.Drawing.Bitmap($img.Width, $img.Height)
        $g = [System.Drawing.Graphics]::FromImage($newImg)
        
        # Transparent background for the new image
        $g.Clear([System.Drawing.Color]::Transparent)
        
        $attributes = New-Object System.Drawing.Imaging.ImageAttributes
        # This is a bit complex in PS, let's try a simpler per-pixel way if performance allows
        # For 32x32 it's very fast
        
        for ($x = 0; $x -lt $img.Width; $x++) {
            for ($y = 0; $y -lt $img.Height; $y++) {
                $color = $img.GetPixel($x, $y)
                # If color is white or near-white, make it transparent
                if ($color.R -gt 240 -and $color.G -gt 240 -and $color.B -gt 240) {
                    $newImg.SetPixel($x, $y, [System.Drawing.Color]::Transparent)
                } else {
                    $newImg.SetPixel($x, $y, $color)
                }
            }
        }
        
        $img.Dispose()
        $newImg.Save($file.FullName, [System.Drawing.Imaging.ImageFormat]::Png)
        $newImg.Dispose()
        Write-Host "Fixed $($file.Name)"
    } catch {
        Write-Host "Failed to process $($file.Name): $($_.Exception.Message)"
    }
}
