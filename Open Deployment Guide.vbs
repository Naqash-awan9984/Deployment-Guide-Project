Option Explicit

Dim shell, fso, scriptDir, appPath, cmd
Set shell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")

scriptDir = fso.GetParentFolderName(WScript.ScriptFullName)
Dim pythonExe
pythonExe = scriptDir & "\.venv\Scripts\python.exe"
Dim runScript
runScript = scriptDir & "\run_deployment_guide.bat"

If Not fso.FileExists(pythonExe) Then
    MsgBox "Python virtual environment not found at:" & vbCrLf & pythonExe & vbCrLf & _
           "Run setup_windows.bat first.", vbCritical, "Deployment Guide"
    WScript.Quit 1
End If

If Not fso.FileExists(runScript) Then
    MsgBox "Run script not found:" & vbCrLf & runScript, vbCritical, "Deployment Guide"
    WScript.Quit 1
End If

' Launch hidden so no command prompt is shown.
cmd = "cmd /c " & Chr(34) & runScript & Chr(34)

shell.Run cmd, 0, False

' Open the app in default browser after trigger.
WScript.Sleep 1500
shell.Run "http://localhost:8501", 1, False
