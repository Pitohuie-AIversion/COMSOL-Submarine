@echo off
echo ===========================================
echo COMSOL Java API Compilation ^& Execution Script
echo ===========================================

:: 1. Define the COMSOL Java Library Path (Plugins)
set COMSOL_PLUGINS=F:\Program Files\COMSOL\COMSOL63\Multiphysics\plugins

:: 2. Define the COMSOL Native C++ Solvers Path (lib\win64)
set COMSOL_BIN=F:\Program Files\COMSOL\COMSOL63\Multiphysics\lib\win64

:: 3. Set Environment Variables
set PATH=%COMSOL_BIN%;%PATH%
set CLASSPATH=%COMSOL_PLUGINS%\*;.

:: Navigate to the directory containing the java file
cd e:\zhaoyang\2026submerge\experiments\exp1_auto

echo [1/2] Compiling ahmed_bodyzh_CN.java ...
javac -cp "%CLASSPATH%" ahmed_bodyzh_CN.java
if %errorlevel% neq 0 (
    echo Compilation Failed!
    pause
    exit /b %errorlevel%
)
echo Compilation Successful.

:: echo [2/2] Running COMSOL Native Java Application ...
:: java -cp "%CLASSPATH%" ahmed_bodyzh_CN
:: pause
