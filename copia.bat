@echo off
REM Questo file batch copia una cartella in un'altra posizione

REM Specifica la cartella di origine e di destinazione
set ORIGINE=C:\percorso\alla\cartella\origine
set DESTINAZIONE=C:\copie

REM Copia la cartella con tutte le sue sottocartelle e i file
xcopy "%ORIGINE%" "%DESTINAZIONE%" /E /H /C /I

REM Mostra un messaggio di completamento
echo La copia della cartella è stata completata.
pause
