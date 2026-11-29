@echo off
title Jupyter - leave this window open
pushd "%~dp0"
echo Starting Jupyter Notebook in your browser...
echo Leave this window open while you work. Close it when you have finished.
echo.

where py >nul 2>&1
if not errorlevel 1 (
  py -3.13 -m notebook 2>nul
  if not errorlevel 1 goto done
  py -3 -m notebook
  if not errorlevel 1 goto done
)

where python >nul 2>&1
if not errorlevel 1 (
  python -m notebook
  if not errorlevel 1 goto done
)

where jupyter >nul 2>&1
if not errorlevel 1 (
  jupyter notebook
  if not errorlevel 1 goto done
)

echo.
echo Could not start Jupyter Notebook.
echo Check that Python 3 and the "notebook" package are installed, or ask your teacher for help.
pause

:done
popd
