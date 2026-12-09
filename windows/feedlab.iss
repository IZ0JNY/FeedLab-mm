; mm-FeedLab installer (Inno Setup 6). Built by windows\build.ps1 from build\FeedLab-mm.
#ifndef MyAppVersion
  #define MyAppVersion "0.0.0"
#endif
; edition (build.ps1 -Edition PRO): its own name, folder, AppId and taskbar id, next to mm-FeedLab
#ifndef MyAppName
  #define MyAppName "mm-FeedLab"
#endif
#ifndef MyAppIdGuid
  #define MyAppIdGuid "A697F772-0A2E-40A6-958F-D36E34AE8E6D"
#endif
#ifndef MyAppDir
  #define MyAppDir "mm-FeedLab"
#endif
#ifndef MyAppUserModelID
  #define MyAppUserModelID "IZ0JNY.FeedLab-mm"
#endif
; icon file in {app} (PRO: feedlab_pro.ico, an own name so that Windows' icon cache does not keep the old one)
#ifndef MyAppIcon
  #define MyAppIcon "feedlab.ico"
#endif

[Setup]
AppId={{{#MyAppIdGuid}}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher=IZ0JNY
AppPublisherURL=https://github.com/IZ0JNY/FeedLab-mm
AppSupportURL=https://github.com/IZ0JNY/FeedLab-mm/issues
DefaultDirName={localappdata}\Programs\{#MyAppDir}
#ifdef MyOldAppName
; the same AppId as «mm-FeedLab PRO»: it replaces it in the installed programs, but in the new folder
UsePreviousAppDir=no
UsePreviousGroup=no
#endif
DefaultGroupName={#MyAppName}
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
OutputDir=..\dist
OutputBaseFilename={#MyAppDir}-Setup-{#MyAppVersion}
SetupIconFile={#MyAppIcon}
UninstallDisplayIcon={app}\{#MyAppIcon}
UninstallDisplayName={#MyAppName} {#MyAppVersion}
Compression=lzma2/ultra64
SolidCompression=yes
LZMAUseSeparateProcess=yes
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
WizardStyle=modern
CloseApplications=yes
; an existing mm-FeedLab folder is reported by the [Code] below (one message, with what is kept)
DirExistsWarning=no
VersionInfoVersion={#MyAppVersion}
VersionInfoCompany=IZ0JNY
VersionInfoDescription={#MyAppName} setup - microwave feed design
VersionInfoProductName={#MyAppName}
VersionInfoProductVersion={#MyAppVersion}
VersionInfoCopyright=(c) Ivan De Cesaris IZ0JNY - GPLv3
LicenseFile=..\LICENSE

ShowLanguageDialog=yes
UsePreviousLanguage=no

[Languages]
Name: "italian"; MessagesFile: "compiler:Languages\Italian.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[CustomMessages]
italian.AppComment=Progettazione di feed/illuminatori a microonde
english.AppComment=Microwave feed/illuminator design
italian.InBrowser=nel browser
english.InBrowser=in the browser
italian.AlreadyThere={#MyAppName} è già presente nella cartella:%n%n%1%n%nI file del programma verranno sovrascritti con questa versione ({#MyAppVersion}). La cartella output, i progetti, le simulazioni e le impostazioni non vengono toccati.%n%nContinuare?
english.AlreadyThere={#MyAppName} is already in the folder:%n%n%1%n%nThe program files will be overwritten with this version ({#MyAppVersion}). The output folder, projects, simulations and settings are not touched.%n%nContinue?

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Registry]
; language chosen in the installer = default language of the app (changeable in the app sidebar)
; (FeedLab PRO: its own key «Software\FeedLab PRO», the name of its folders, feedlab.DIRNAME)
Root: HKCU; Subkey: "Software\{#MyAppName}"; ValueType: string; ValueName: "Language"; ValueData: "{language}"; Flags: uninsdeletekey

[InstallDelete]
#ifdef MyOldAppName
; FeedLab PRO up to 0.7.5 was «mm-FeedLab PRO» in ...\Programs\mm-FeedLab-PRO: its shortcuts and its program files go
; (its «output» folder stays and is copied into the new one at the first start, feedlab.migrate_pro)
Type: files; Name: "{autoprograms}\{#MyOldAppName}.lnk"
Type: files; Name: "{autoprograms}\{#MyOldAppName} (nel browser).lnk"
Type: files; Name: "{autoprograms}\{#MyOldAppName} (in the browser).lnk"
Type: files; Name: "{autodesktop}\{#MyOldAppName}.lnk"
Type: filesandordirs; Name: "{localappdata}\Programs\{#MyOldAppDir}\python"
Type: filesandordirs; Name: "{localappdata}\Programs\{#MyOldAppDir}\app"
#endif
Type: filesandordirs; Name: "{app}\app"
; clean upgrade: no packages left over from the previous version
Type: filesandordirs; Name: "{app}\python"
; Start-menu entry "in the browser" of a previous install in the other language (recreated below)
Type: files; Name: "{autoprograms}\{#MyAppName} (nel browser).lnk"
Type: files; Name: "{autoprograms}\{#MyAppName} (in the browser).lnk"
; launcher of versions up to 0.4.10 (modified copy of pythonw.exe): no longer used
Type: files; Name: "{app}\python\FeedLab.exe"

[Files]
Source: "..\build\FeedLab-mm\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\python\pythonw.exe"; Parameters: "-m feedlab.desktop"; WorkingDir: "{app}\app"; IconFilename: "{app}\{#MyAppIcon}"; AppUserModelID: "{#MyAppUserModelID}"; Comment: "{cm:AppComment}"
Name: "{autoprograms}\{#MyAppName} ({cm:InBrowser})"; Filename: "{app}\python\pythonw.exe"; Parameters: "-m feedlab.desktop --browser"; WorkingDir: "{app}\app"; IconFilename: "{app}\{#MyAppIcon}"; AppUserModelID: "{#MyAppUserModelID}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\python\pythonw.exe"; Parameters: "-m feedlab.desktop"; WorkingDir: "{app}\app"; IconFilename: "{app}\{#MyAppIcon}"; AppUserModelID: "{#MyAppUserModelID}"; Tasks: desktopicon

[Run]
Filename: "{app}\python\pythonw.exe"; Parameters: "-m feedlab.desktop"; WorkingDir: "{app}\app"; Description: "{cm:LaunchProgram,{#MyAppName}}"; Flags: postinstall nowait skipifsilent

[UninstallDelete]
Type: filesandordirs; Name: "{app}\python"
Type: filesandordirs; Name: "{app}\app"

[Code]
// Existing mm-FeedLab folder: say so and ask before overwriting it (classic installer behaviour).
// Only the program files (python\, app\ and the files of the package) are replaced: output\ and everything
// else in the folder, Documents\mm-FeedLab and %APPDATA%\mm-FeedLab are not touched. Silent installs do not ask.
var
  Asked: Boolean;

function Confirm(const D: String): Boolean;
begin
  Result := True;
  if Asked or WizardSilent then
    exit;
  Result := MsgBox(FmtMessage(CustomMessage('AlreadyThere'), [D]), mbConfirmation, MB_YESNO) = IDYES;
  Asked := Result;
end;

function PrevDir(var D: String): Boolean;
var
  K: String;
begin
  K := 'Software\Microsoft\Windows\CurrentVersion\Uninstall\{{#MyAppIdGuid}}_is1';
  Result := RegQueryStringValue(HKCU, K, 'InstallLocation', D) or RegQueryStringValue(HKLM, K, 'InstallLocation', D);
  if Result then
  begin
    D := RemoveBackslash(D);
    Result := (D <> '') and DirExists(D);
  end;
end;

// mm-FeedLab already installed: ask right away, before the wizard
function InitializeSetup(): Boolean;
var
  D: String;
begin
  Result := True;
  if PrevDir(D) then
    Result := Confirm(D);
end;

// folder chosen by hand (or a portable copy) that already exists
function NextButtonClick(CurPageID: Integer): Boolean;
var
  D: String;
begin
  Result := True;
  if (CurPageID = wpSelectDir) or (CurPageID = wpReady) then
  begin
    D := RemoveBackslash(WizardDirValue);
    if DirExists(D) then
      Result := Confirm(D);
  end;
end;
