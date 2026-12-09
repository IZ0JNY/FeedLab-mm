<#
  Builds FeedLab for Windows:
    build\FeedLab-mm\            portable folder (embedded Python + packages + app)
    dist\mm-FeedLab-<ver>-portable.zip
    dist\mm-FeedLab-Setup-<ver>.exe   (if Inno Setup is installed)

  Requirements: Windows 10/11 x64, a regular Python 3.x x64 on PATH (same minor version as -PyVersion),
  internet access. Usage (PowerShell):  .\windows\build.ps1 [-Version 0.3.0] [-PyVersion 3.13.9]
#>
param(
  [string]$Version = "",
  [string]$PyVersion = "",
  [string]$Edition = ""          # "PRO": test edition with Palace (own name, folder and AppId, next to mm-FeedLab)
)
$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue"
$root  = Split-Path $PSScriptRoot -Parent
$build = Join-Path $root "build\FeedLab-mm"
$dist  = Join-Path $root "dist"

if (-not $Version) {
  $Version = (Select-String -Path "$root\pyproject.toml" -Pattern '^version = "(.+)"').Matches[0].Groups[1].Value
}
if (-not $PyVersion) { $PyVersion = (python -c "import platform; print(platform.python_version())").Trim() }
$tag = ($PyVersion.Split(".")[0..1] -join "")
$prog = if ($Edition) { "FeedLab $Edition" } else { "mm-FeedLab" }       # name shown in the launchers and texts
Write-Host "$prog $Version  -  Python $PyVersion (embedded)"

if (Test-Path $build) { Remove-Item -Recurse -Force $build }
New-Item -ItemType Directory -Force $build, $dist | Out-Null

# 1. embedded Python
$zip = Join-Path $env:TEMP "python-$PyVersion-embed-amd64.zip"
if (-not (Test-Path $zip)) {
  Invoke-WebRequest "https://www.python.org/ftp/python/$PyVersion/python-$PyVersion-embed-amd64.zip" -OutFile $zip
}
Expand-Archive $zip -DestinationPath "$build\python"
# search path: stdlib zip, site-packages (with .pth processing) and the app folder
Set-Content -Encoding ascii "$build\python\python$tag._pth" "python$tag.zip`r`n.`r`nLib\site-packages`r`n..\app`r`nimport site`r`n"

# 2. packages (installed by a regular Python of the same version into the embedded site-packages)
python -m pip install --upgrade pip
python -m pip install --target "$build\python\Lib\site-packages" --no-warn-script-location `
  -r "$root\requirements-desktop.txt" pip setuptools
if ($LASTEXITCODE -ne 0) { throw "pip install failed" }
if ($Edition) {
  # Palace (FEM in frequenza, FeedLab-core): Gmsh for the tetrahedral mesh
  python -m pip install --target "$build\python\Lib\site-packages" --no-warn-script-location "gmsh>=4.13"
  if ($LASTEXITCODE -ne 0) { throw "pip install gmsh failed" }
  # Palace on another Linux machine (home PC, a friend's PC, online server) over SSH: paramiko
  python -m pip install --target "$build\python\Lib\site-packages" --no-warn-script-location "paramiko>=3.4"
  if ($LASTEXITCODE -ne 0) { throw "pip install paramiko failed" }
  # QR code for the phone notifications (ntfy) in the Server tab
  python -m pip install --target "$build\python\Lib\site-packages" --no-warn-script-location "segno>=1.6"
  if ($LASTEXITCODE -ne 0) { throw "pip install segno failed" }
  # the gmsh DLL is in the wheel's "data" and with --target it does not land next to gmsh.py
  $sp = "$build\python\Lib\site-packages"
  if (-not (Get-ChildItem "$sp" -Filter "gmsh*.dll" -ErrorAction SilentlyContinue)) {
    $dll = Get-ChildItem -Recurse "$build\python" -Filter "gmsh*.dll" -ErrorAction SilentlyContinue | Select-Object -First 1
    if (-not $dll) {
      $wd = Join-Path $env:TEMP "gmshwhl"; Remove-Item -Recurse -Force $wd -ErrorAction SilentlyContinue
      $gv = (Get-ChildItem "$sp" -Directory -Filter "gmsh-*.dist-info" | Select-Object -First 1).Name -replace '^gmsh-(.*)\.dist-info$','$1'
      python -m pip download --no-deps --only-binary=:all: -d $wd "gmsh==$gv"
      if ($LASTEXITCODE -ne 0) { throw "gmsh wheel download failed" }
      $whl = Get-ChildItem $wd -Filter "gmsh-*.whl" | Select-Object -First 1
      Copy-Item $whl.FullName "$wd\g.zip"; Expand-Archive "$wd\g.zip" -DestinationPath "$wd\x"
      $dll = Get-ChildItem -Recurse "$wd\x" -Filter "gmsh*.dll" | Select-Object -First 1
    }
    if (-not $dll) { throw "gmsh DLL not found" }
    Copy-Item $dll.FullName "$sp\"
    Write-Host "gmsh DLL: $($dll.Name) -> site-packages"
  }
}

# 3. the app
New-Item -ItemType Directory -Force "$build\app" | Out-Null
Copy-Item -Recurse "$root\feedlab" "$build\app\feedlab"
if ($Edition) { Set-Content -Encoding ascii "$build\app\feedlab\EDITION" "$Edition $Version" }
# the engine shared by the FeedLab programs (git submodule core/), next to the program package
Copy-Item -Recurse "$root\core\feedlab_core" "$build\app\feedlab_core"
Copy-Item -Recurse "$root\.streamlit" "$build\app\.streamlit"
Copy-Item -Recurse "$root\docs" "$build\app\docs"
# the PDFs are enough: the manual sources (screenshots, scripts) stay in the repository
Remove-Item -Recurse -Force "$build\app\docs\manual\img", "$build\app\docs\manual\tools", "$build\app\docs\web" -ErrorAction SilentlyContinue
Copy-Item "$root\feedlab_main.py", "$root\README.md", "$root\LICENSE" "$build\app\"
Copy-Item "$root\LICENSE" "$build\LICENSE.txt"
# icon: mm-FeedLab's orange one; the PRO edition the same with a gold «PRO» plate (windows/make_icon.py feedlab_pro),
# copied under the same name so that installer, shortcuts and window all pick it up
$ico = if ($Edition -eq "PRO") { "feedlab_pro.ico" } else { "feedlab.ico" }
Copy-Item "$root\windows\$ico" "$build\feedlab.ico"
# PRO: also under its own name, used by installer, shortcuts and window (a new file name: Windows' icon cache
# kept showing the old icon of the same path, 2026-12-09)
if ($Edition) { Copy-Item "$root\windows\$ico" "$build\$ico" }
Get-ChildItem -Recurse -Directory -Filter "__pycache__" "$build\app" | Remove-Item -Recurse -Force

# 4. launchers. The Python interpreters are used exactly as published by python.org, with the Python
# Software Foundation's digital signature intact: a renamed / re-iconed copy (formerly FeedLab.exe, made with
# rcedit) has a broken signature and is what antivirus heuristics flag. The FeedLab icon comes from the
# shortcuts (and from the window, set at run time).
Set-Content -Encoding ascii "$build\$prog.bat" "@start `"`" `"%~dp0python\pythonw.exe`" -m feedlab.desktop %*`r`n"
Set-Content -Encoding ascii "$build\$prog (browser).bat" "@start `"`" `"%~dp0python\pythonw.exe`" -m feedlab.desktop --browser`r`n"
Set-Content -Encoding utf8 "$build\LEGGIMI.txt" @"
$prog $Version - Laboratorio di Progettazione di feed/illuminatori a microonde
Avvio: doppio clic su "$prog.bat" (finestra propria) oppure "$prog (browser).bat".
openEMS (opzionale, per la deep analysis full-wave): scheda "Full-wave openEMS" > Installazione.
Progetto: https://github.com/IZ0JNY/FeedLab-mm
"@

# 5. precompile and self-test with the embedded interpreter
& "$build\python\python.exe" -m compileall -q "$build\app\feedlab" "$build\app\feedlab_core" | Out-Null
& "$build\python\python.exe" -m feedlab.desktop --selftest
if ($LASTEXITCODE -ne 0) { throw "self-test failed" }

# 6. portable zip
$appdir = if ($Edition) { "FeedLab-$Edition" } else { "mm-FeedLab" }   # PRO: «FeedLab PRO» everywhere (Ivan 9/12/2026)
$portable = Join-Path $dist "$appdir-$Version-portable.zip"
if (Test-Path $portable) { Remove-Item $portable }
Compress-Archive -Path $build -DestinationPath $portable -CompressionLevel Optimal

# 7. installer
$iscc = (Get-Command iscc -ErrorAction SilentlyContinue).Source
if (-not $iscc) {
  foreach ($p in @("${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe", "$env:ProgramFiles\Inno Setup 6\ISCC.exe",
                   "$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe")) { if (Test-Path $p) { $iscc = $p } }
}
if ($iscc) {
  if ($Edition) {
    & $iscc "/DMyAppVersion=$Version" "/DMyAppName=FeedLab $Edition" "/DMyAppDir=$appdir" `
      "/DMyOldAppName=mm-FeedLab $Edition" "/DMyOldAppDir=mm-FeedLab-$Edition" `
      "/DMyAppIdGuid=5E2B7C91-3D4A-4F6B-8A1E-9C0D2F3B4A5C" "/DMyAppUserModelID=IZ0JNY.FeedLab$Edition" `
      "/DMyAppIcon=$ico" `
      "$root\windows\feedlab.iss"
  } else {
    & $iscc "/DMyAppVersion=$Version" "$root\windows\feedlab.iss"
  }
  if ($LASTEXITCODE -ne 0) { throw "Inno Setup failed" }
} else {
  Write-Warning "Inno Setup non trovato: creato solo lo zip portatile."
}
# 8. SHA-256 checksums of what is published (users can check the download: Get-FileHash <file>)
$sums = Get-ChildItem $dist -File | Where-Object { $_.Name -like "mm-FeedLab-*" -or $_.Name -like "FeedLab-*" } | ForEach-Object {
  "{0}  {1}" -f (Get-FileHash $_.FullName -Algorithm SHA256).Hash.ToLower(), $_.Name }
Set-Content -Encoding ascii (Join-Path $dist "SHA256SUMS.txt") $sums
Get-ChildItem $dist | Format-Table Name, Length
