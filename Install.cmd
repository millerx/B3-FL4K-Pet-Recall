@echo off
setlocal
cd /d "%~dp0"
set "game=%ProgramFiles(x86)%\Steam\steamapps\common\Borderlands 3"
if not "%~1"=="" set "game=%~f1"
if not exist "%game%\OakGame\Binaries\Win64\Borderlands3.exe" (
 echo Cannot find Borderlands 3. Drag its game folder onto this installer.
 goto failed
)
echo Installing FL4K Pet Recall into "%game%"
powershell.exe -NoProfile -Command "$ErrorActionPreference='Stop'; if(Get-Process Borderlands3 -ErrorAction SilentlyContinue){throw 'Close Borderlands 3 before installing.'}; function Get-RecallDigest($p){[BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash([IO.File]::ReadAllBytes($p))).Replace('-','')}; $root=$env:game; $mods=Join-Path $root 'sdk_mods'; $dll=Join-Path $root 'OakGame\Binaries\Win64\dsound.dll'; $target=Join-Path $mods 'PetRecall.sdkmod'; $src=(Resolve-Path -LiteralPath '.\PetRecall.sdkmod').Path; if(Test-Path -LiteralPath (Join-Path $mods 'PetRecall')){throw 'An unpacked PetRecall folder already exists.'}; if(!(Test-Path -LiteralPath (Join-Path $mods 'mods_base.sdkmod'))){if((Test-Path -LiteralPath $dll) -or (Test-Path -LiteralPath $mods)){throw 'Existing loader or SDK files detected. See the manual setup instructions.'}; Write-Host 'Downloading the official BL3 Oak SDK v1.11 from GitHub...'; $zip=[IO.Path]::GetTempFileName(); try{[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12; (New-Object Net.WebClient).DownloadFile('https://github.com/bl-sdk/oak-mod-manager/releases/download/v1.11/bl3-sdk.zip',$zip); if((Get-RecallDigest $zip) -ne '7b709130353ea50b58294cc2ecb54b124160b8c9bdf89634a1f5386f67de4055'){throw 'SDK verification failed.'}; Add-Type -AssemblyName System.IO.Compression.FileSystem; [IO.Compression.ZipFile]::ExtractToDirectory($zip,$root)}finally{Remove-Item -LiteralPath $zip}}; if(!(Test-Path -LiteralPath $dll)){throw 'Missing SDK loader. See the manual setup instructions.'}; if(Test-Path -LiteralPath $target){if((Get-RecallDigest $src) -ne (Get-RecallDigest $target)){throw 'A different PetRecall.sdkmod already exists. Move it aside first.'}}else{[IO.File]::Copy($src,$target)}"
if errorlevel 1 goto failed
echo Ready. Launch BL3, enable FL4K Pet Recall in MODS, then press P on foot.
pause
exit /b 0
:failed
echo Installation stopped. See the message above and the setup guide.
pause
exit /b 1

