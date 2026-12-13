.MODEL SMALL
.STACK 100H

.DATA
    NUM1 DB 25H         ; First 8-bit number
    NUM2 DB 14H         ; Second 8-bit number
    RES  DW ?           ; 16-bit storage to hold sum + carry

.CODE
MAIN PROC
    MOV AX, @DATA       ; Initialize Data Segment
    MOV DS, AX

    MOV AL, NUM1        ; Load first number into AL
    MOV BL, NUM2        ; Load second number into BL
    MOV AH, 00H         ; Clear AH to store carry if any

    ADD AL, BL          ; AL = AL + BL
    JNC NO_CARRY        ; Jump if Carry Flag (CF) = 0
    INC AH              ; If carry generated, increment AH

NO_CARRY:
    MOV RES, AX         ; Store full result in memory

    MOV AH, 4CH         ; Terminate program cleanly
    INT 21H
MAIN ENDP
END MAIN