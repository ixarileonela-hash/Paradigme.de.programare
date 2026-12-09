Attribute VB_Name = "AnalizaFunctie"
Option Explicit

' Sarcina 4 - Tabelarea si analiza functiei f(x) = x^2 - 4x + 3 pe [a, b] cu pasul h.
' Parametrii: B1 = a, B2 = b, B3 = h.
' Tabel: coloana D (x), coloana E (f(x), formula Excel).
' Sumar: B5:B9 (formule declarative Excel).

Sub AnalizaFunctie()
    Dim ws As Worksheet
    Dim a As Double, b As Double, h As Double
    Dim n As Long, k As Long, ultimulRand As Long, r As Long

    Set ws = ActiveSheet

    ' --- citirea si validarea parametrilor ---
    If IsEmpty(ws.Range("B1").Value) Or IsEmpty(ws.Range("B2").Value) Or IsEmpty(ws.Range("B3").Value) Then
        MsgBox "Completati a, b si h in celulele B1, B2, B3.", vbExclamation
        Exit Sub
    End If
    If Not (IsNumeric(ws.Range("B1").Value) And IsNumeric(ws.Range("B2").Value) And IsNumeric(ws.Range("B3").Value)) Then
        MsgBox "Valorile din B1, B2, B3 trebuie sa fie numere.", vbExclamation
        Exit Sub
    End If

    a = ws.Range("B1").Value
    b = ws.Range("B2").Value
    h = ws.Range("B3").Value

    If a >= b Or h <= 0 Then
        MsgBox "Trebuie ca a < b si h > 0.", vbExclamation
        Exit Sub
    End If

    ' --- etichete ---
    ws.Range("A1").Value = "a"
    ws.Range("A2").Value = "b"
    ws.Range("A3").Value = "h"
    ws.Range("A5").Value = "Minim f(x)"
    ws.Range("A6").Value = "Maxim f(x)"
    ws.Range("A7").Value = "Media f(x)"
    ws.Range("A8").Value = "Nr. valori > 0"
    ws.Range("A9").Value = "Nr. radacini (f=0)"

    ' --- curatarea tabelului vechi ---
    ws.Range("D:E").Clear
    ws.Range("D1").Value = "x"
    ws.Range("E1").Value = "f(x)"
    ws.Range("D1:E1").Font.Bold = True

    ' --- generarea tabelului: x_k = a + k*h, x_k <= b ---
    n = Int((b - a) / h + 0.000000001)
    For k = 0 To n
        r = k + 2
        ws.Cells(r, 4).Value = a + k * h
        ws.Cells(r, 5).Formula = "=D" & r & "^2 - 4*D" & r & " + 3"
    Next k
    ultimulRand = n + 2

    ' --- sumar: formule declarative Excel ---
    ws.Range("B5").Formula = "=MIN(E2:E" & ultimulRand & ")"
    ws.Range("B6").Formula = "=MAX(E2:E" & ultimulRand & ")"
    ws.Range("B7").Formula = "=AVERAGE(E2:E" & ultimulRand & ")"
    ws.Range("B8").Formula = "=COUNTIF(E2:E" & ultimulRand & ", "">0"")"
    ws.Range("B9").Formula = "=COUNTIF(E2:E" & ultimulRand & ", 0)"

    ' --- evidentierea radacinilor (f(x) = 0) cu verde deschis ---
    For r = 2 To ultimulRand
        If ws.Cells(r, 5).Value = 0 Then
            ws.Range(ws.Cells(r, 4), ws.Cells(r, 5)).Interior.Color = RGB(198, 239, 206)
        End If
    Next r

    ws.Columns("A:E").AutoFit
End Sub