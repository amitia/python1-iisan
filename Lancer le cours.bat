@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul && (py serveur.py & goto :fin)
where python >nul 2>nul && (python serveur.py & goto :fin)
echo Python 3 n'est pas installe sur cet ordinateur.
echo Installez-le depuis https://www.python.org/downloads/ puis relancez ce fichier.
:fin
pause
