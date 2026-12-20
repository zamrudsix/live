; Inno Setup script - LiveStreamer
; MyAppVersion dikirim dari workflow: ISCC /DMyAppVersion=1.0.4 installer.iss
#ifndef MyAppVersion
  #define MyAppVersion "0.0.0"
#endif

[Setup]
AppId={{6F1B7C52-3A4E-4D8B-9C21-5E7A0B93D4F8}
AppName=LiveStreamer
AppVersion={#MyAppVersion}
AppPublisher=Plive
; Folder user: aplikasi menulis sessions.json, tokens, cache di samping exe
DefaultDirName={localappdata}\LiveStreamer
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
OutputDir=installer_out
OutputBaseFilename=LiveStreamer-Setup-{#MyAppVersion}
SetupIconFile=plive.ico
UninstallDisplayIcon={app}\LiveStreamer.exe
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
CloseApplications=yes
RestartApplications=no
ArchitecturesInstallIn64BitMode=x64compatible

[Tasks]
Name: "desktopicon"; Description: "Buat shortcut di Desktop"; Flags: checkedonce
Name: "startup"; Description: "Jalankan otomatis saat login Windows"; Flags: unchecked

[Files]
Source: "dist\LiveStreamer\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs ignoreversion
Source: "install-ffmpeg.ps1"; Flags: dontcopy

[Icons]
Name: "{autoprograms}\LiveStreamer"; Filename: "{app}\LiveStreamer.exe"
Name: "{autodesktop}\LiveStreamer"; Filename: "{app}\LiveStreamer.exe"; Tasks: desktopicon
Name: "{userstartup}\LiveStreamer"; Filename: "{app}\LiveStreamer.exe"; Tasks: startup

[UninstallRun]
; tutup aplikasi (+ ffmpeg anak-prosesnya) supaya foldernya bisa terhapus semua
Filename: "{sys}\taskkill.exe"; Parameters: "/F /T /IM LiveStreamer.exe"; Flags: runhidden; RunOnceId: "KillApp"

[UninstallDelete]
; hapus SELURUH folder aplikasi, termasuk file yang dibuat aplikasi sendiri
; (sessions.json, config.json, tokens, secrets, backup, cache, ffmpeg.exe, ffprobe.exe, dst.)
Type: filesandordirs; Name: "{app}"

[Run]
Filename: "{app}\LiveStreamer.exe"; Description: "Jalankan LiveStreamer"; Flags: nowait postinstall skipifsilent

[Code]
procedure CurStepChanged(CurStep: TSetupStep);
var
  ResultCode: Integer;
begin
  if CurStep = ssPostInstall then
  begin
    if not (FileExists(ExpandConstant('{app}\ffmpeg.exe')) and
            FileExists(ExpandConstant('{app}\ffprobe.exe'))) then
    begin
      WizardForm.StatusLabel.Caption := 'Mengunduh ffmpeg (sekitar 80 MB), mohon tunggu...';
      ExtractTemporaryFile('install-ffmpeg.ps1');
      if (not Exec('powershell.exe',
            ExpandConstant('-NoProfile -ExecutionPolicy Bypass -File "{tmp}\install-ffmpeg.ps1" -Dest "{app}"'),
            '', SW_HIDE, ewWaitUntilTerminated, ResultCode)) or (ResultCode <> 0) then
      begin
        MsgBox('ffmpeg gagal diunduh (cek koneksi internet). ' + #13#10 +
               'Download manual ffmpeg.exe dan ffprobe.exe, lalu taruh di:' + #13#10 +
               ExpandConstant('{app}'), mbInformation, MB_OK);
      end;
    end;
  end;
end;
