.MODEL SMALL
.STACK 100H

.DATA
    NUM1 DB 45H         ; First 8-bit number
    NUM2 DB 23H         ; Second 8-bit number
    RES  DW ?           ; Store difference and borrow status

.CODE
MAIN PROC
    MOV AX, @DATA
    MOV DS, AX

    MOV AL, NUM1        ; Load minuend into AL
    MOV BL, NUM2        ; Load subtrahend into BL
    MOV AH, 00H         ; Clear AH for borrow flag

    SUB AL, BL          ; AL = AL - BL
    JNC NO_BORROW       ; Jump if Carry/Borrow Flag (CF) = 0
    INC AH              ; Set AH = 1 if borrow occurred

NO_BORROW:
    MOV RES, AX         ; Store result

    MOV AH, 4CH
    INT 21H
MAIN ENDP
END MAIN