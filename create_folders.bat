@echo off
REM ============================================================
REM  Folder Template Creator (Windows)
REM  Double-click to run, or: create_folders.bat
REM  Templates: project, manuscript, thesis, fieldtrip
REM ============================================================
setlocal enabledelayedexpansion

echo Folder Template Creator
echo ------------------------
echo   1. project
echo   2. manuscript
echo   3. thesis
echo   4. fieldtrip
echo.
set /p choice="Choose template (1-4): "
set /p name="Project/folder name: "

if "%name%"=="" (
    echo No name given. Aborting.
    pause
    exit /b
)

if exist "%name%" (
    echo "%name%" already exists. Aborting so nothing gets overwritten.
    pause
    exit /b
)

if "%choice%"=="1" goto project
if "%choice%"=="2" goto manuscript
if "%choice%"=="3" goto thesis
if "%choice%"=="4" goto fieldtrip
echo Invalid choice.
pause
exit /b

:project
mkdir "%name%\data\raw"
mkdir "%name%\data\processed"
mkdir "%name%\scripts"
mkdir "%name%\figures"
mkdir "%name%\output"
mkdir "%name%\docs"
goto done

:manuscript
mkdir "%name%\manuscript\drafts"
mkdir "%name%\manuscript\final"
mkdir "%name%\figures"
mkdir "%name%\tables"
mkdir "%name%\references"
mkdir "%name%\supplementary"
mkdir "%name%\submission\cover_letter"
mkdir "%name%\submission\responses"
goto done

:thesis
mkdir "%name%\frontmatter"
mkdir "%name%\chapters"
mkdir "%name%\figures"
mkdir "%name%\tables"
mkdir "%name%\data"
mkdir "%name%\references"
mkdir "%name%\appendices"
mkdir "%name%\drafts"
goto done

:fieldtrip
mkdir "%name%\field_data\gps"
mkdir "%name%\field_data\samples"
mkdir "%name%\field_data\measurements"
mkdir "%name%\photos"
mkdir "%name%\notes"
mkdir "%name%\maps"
mkdir "%name%\logistics"
mkdir "%name%\reports"
goto done

:done
echo # %name% > "%name%\README.md"
echo Created folder structure in "%name%".
pause
endlocal
