.MODEL SMALL
.STACK 100H

.DATA
    DIVIDEND DB 25H     ; 8-bit dividend
    DIVISOR  DB 04H     ; 8-bit divisor
    QUOT     DB ?       ; Store quotient
    REM      DB ?       ; Store remainder

.CODE
MAIN PROC
    MOV AX, @DATA
    MOV DS, AX

    MOV AL, DIVIDEND    ; Load dividend into AL
    MOV AH, 00H         ; Clear AH (8-bit DIV divides 16-bit AX by 8-bit reg)
    MOV BL, DIVISOR     ; Load divisor into BL

    DIV BL              ; AL = Quotient, AH = Remainder
    MOV QUOT, AL        ; Save quotient
    MOV REM, AH         ; Save remainder

    MOV AH, 4CH
    INT 21H
MAIN ENDP
END MAIN