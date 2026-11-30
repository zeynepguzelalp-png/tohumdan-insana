@echo off
rem Bu dosya sayfayi bilgisayarinizda kucuk bir yerel adresten acar.
rem Boylece ders YouTube uzerinden sayfanin icinde oynar. Pencereyi kapatinca durur.
cd /d "%~dp0"
set PY=
where python >nul 2>nul && set PY=python
if not defined PY where py >nul 2>nul && set PY=py
if not defined PY if exist "%USERPROFILE%\anaconda3\python.exe" set PY="%USERPROFILE%\anaconda3\python.exe"
if not defined PY (
  echo Python bulunamadi.
  pause
  exit /b
)
%PY% sunucu.py index.html
