.MODEL SMALL
.STACK 100H

.DATA
    NUM1 DB 12H         ; Multiplicand (8-bit)
    NUM2 DB 04H         ; Multiplier (8-bit)
    PROD DW ?           ; Product (16-bit)

.CODE
MAIN PROC
    MOV AX, @DATA
    MOV DS, AX

    MOV AL, NUM1        ; Load multiplicand into AL
    MOV BL, NUM2        ; Load multiplier into BL

    MUL BL              ; Unsigned multiply: AX = AL * BL
    MOV PROD, AX        ; Store 16-bit product

    MOV AH, 4CH
    INT 21H
MAIN ENDP
END MAIN