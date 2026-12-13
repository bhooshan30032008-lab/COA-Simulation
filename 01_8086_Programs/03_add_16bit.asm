.MODEL SMALL
.STACK 100H

.DATA
    NUM1  DW 1234H      ; First 16-bit number
    NUM2  DW 4321H      ; Second 16-bit number
    SUM   DW ?          ; Store 16-bit sum
    CARRY DW 0000H      ; Store carry bit

.CODE
MAIN PROC
    MOV AX, @DATA
    MOV DS, AX

    MOV AX, NUM1        ; Load first 16-bit number into AX
    MOV BX, NUM2        ; Load second 16-bit number into BX
    MOV CX, 0000H       ; Clear CX for carry

    ADD AX, BX          ; AX = AX + BX
    JNC SAVE_RES        ; Jump if no carry
    INC CX              ; Set CX = 1 if carry generated

SAVE_RES:
    MOV SUM, AX         ; Store 16-bit sum
    MOV CARRY, CX       ; Store carry

    MOV AH, 4CH
    INT 21H
MAIN ENDP
END MAIN