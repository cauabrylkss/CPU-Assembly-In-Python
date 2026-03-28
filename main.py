import sys
from MemoriaCache import MemoriaCache

CPU_DEBUG = True

registrador_cp = 0x00
registrador_ax = 0x00
registrador_bx = 0x00
registrador_cx = 0x00
registrador_dx = 0x00

flag_zero = False

#memoria = MemoriaCache('arquivos_memoria/mov_mov_add.bin')
#memoria = MemoriaCache('arquivos_memoria/inc_dec.bin')
memoria = MemoriaCache('arquivos_memoria/todas_instrucoes.bin')
#memoria = MemoriaCache('arquivos_memoria/programa_simples.bin')
#memoria = MemoriaCache('arquivos_memoria/fibonacci_10.bin')

def buscarEDecodificarInstrucao():
    global registrador_ax
    global registrador_bx
    global registrador_cp
    global registrador_cx
    global registrador_dx
    global flag_zero

    instrucao = memoria.getValorMemoria(registrador_cp)

    print(instrucao)

    if instrucao == 0x00:
        print("add Reg, Byte")
        return instrucao
    elif instrucao == 0x01:
        print('ADD IDReg1, IDReg2')
        return instrucao
    elif instrucao == 0x10:
        print('INC IDReg1')
        return instrucao
    elif instrucao == 0x20:
        print('DEC IDReg1')
        return instrucao
    elif instrucao == 0x30:
        print("SUB REG, byte")
        return instrucao
    elif instrucao == 0x31:
        print("SUB IDReg1, IDReg2")
        return instrucao
    elif instrucao == 0x40:
        print('MOV Reg, Byte')
        return instrucao
    elif instrucao == 0x41:
        print("MOV IDReg1, IDReg2")
        return instrucao
    elif instrucao == 0x50:
        print("JMP byte")
        return instrucao
    elif instrucao == 0x60:
        print("CMP IDReg1, Byte")
        return instrucao
    elif instrucao == 0x61:
        print("CMP IDReg1, IDReg2")
        return instrucao
    elif instrucao == 0x79:
        print("JZ Byte")
        return instrucao

    return -1

def lerOperadoresExecutarInstrucao(idInstrucao):
    global registrador_ax
    global registrador_bx
    global registrador_cp
    global registrador_cx
    global registrador_dx
    global flag_zero

    print ('Implementar a lerOperadoresExecutarInstrucao')

    if idInstrucao == 0x00:
        operador1 = memoria.getValorMemoria(registrador_cp + 1)
        operador2 = memoria.getValorMemoria(registrador_cp + 2)

        if operador1 == 0x02:
            registrador_ax = registrador_ax + operador2
        elif operador1 == 0x03:
            registrador_bx = registrador_bx + operador2
        elif operador1 == 0x04:
            registrador_cx = registrador_cx + operador2
        elif operador1 == 0x05:
            registrador_dx = registrador_dx + operador2

    elif idInstrucao == 0x01:
        operador1 = memoria.getValorMemoria(registrador_cp + 1)
        operador2 = memoria.getValorMemoria(registrador_cp + 2)
        if operador1 == 0x02 and operador2 == 0x02:
            registrador_ax = registrador_ax + registrador_ax
        elif operador1 == 0x02 and operador2 == 0x03:
            registrador_ax = registrador_ax + registrador_bx
        elif operador1 == 0x02 and operador2 == 0x04:
            registrador_ax = registrador_ax + registrador_cx
        elif operador1 == 0x02 and operador2 == 0x05:
            registrador_ax = registrador_ax + registrador_dx
        elif operador1 == 0x03 and operador2 == 0x02:
            registrador_bx = registrador_bx + registrador_ax
        elif operador1 == 0x03 and operador2 == 0x03:
            registrador_bx = registrador_bx + registrador_bx
        elif operador1 == 0x03 and operador2 == 0x04:
            registrador_bx = registrador_bx + registrador_cx
        elif operador1 == 0x03 and operador2 == 0x05:
            registrador_bx = registrador_bx + registrador_dx
        elif operador1 == 0x04 and operador2 == 0x02:
            registrador_cx = registrador_cx + registrador_ax
        elif operador1 == 0x04 and operador2 == 0x03:
            registrador_cx = registrador_cx + registrador_bx
        elif operador1 == 0x04 and operador2 == 0x04:
            registrador_cx = registrador_cx + registrador_cx
        elif operador1 == 0x04 and operador2 == 0x05:
            registrador_cx = registrador_cx + registrador_dx
        elif operador1 == 0x05 and operador2 == 0x02:
            registrador_dx = registrador_dx + registrador_ax
        elif operador1 == 0x05 and operador2 == 0x03:
            registrador_dx = registrador_dx + registrador_bx
        elif operador1 == 0x05 and operador2 == 0x04:
            registrador_dx = registrador_dx + registrador_cx
        elif operador1 == 0x05 and operador2 == 0x05:
            registrador_dx = registrador_dx + registrador_dx

    elif idInstrucao == 0x10:
        operador1 = memoria.getValorMemoria(registrador_cp + 1)
        if operador1 == 0x02:
            registrador_ax = registrador_ax + 1
        elif operador1 == 0x03:
            registrador_bx = registrador_bx + 1
        elif operador1 == 0x04:
            registrador_cx = registrador_cx + 1
        elif operador1 == 0x05:
            registrador_dx = registrador_dx + 1

    elif idInstrucao == 0x20:
        operador1 = memoria.getValorMemoria(registrador_cp + 1)
        if operador1 == 0x02:
            registrador_ax = registrador_ax - 1
        elif operador1 == 0x03:
            registrador_bx = registrador_bx - 1
        elif operador1 == 0x04:
            registrador_cx = registrador_cx - 1
        elif operador1 == 0x05:
            registrador_dx = registrador_dx - 1

    elif idInstrucao == 0x30:
        operador1 = memoria.getValorMemoria(registrador_cp + 1)
        operador2 = memoria.getValorMemoria(registrador_cp + 2)

        if operador1 == 0x02:
            registrador_ax = registrador_ax - operador2
        elif operador1 == 0x03:
            registrador_bx = registrador_bx - operador2
        elif operador1 == 0x04:
            registrador_cx = registrador_cx - operador2
        elif operador1 == 0x05:
            registrador_dx = registrador_dx - operador2

    elif idInstrucao == 0x31:
        operador1 = memoria.getValorMemoria(registrador_cp + 1)
        operador2 = memoria.getValorMemoria(registrador_cp + 2)
        if operador1 == 0x02 and operador2 == 0x02:
            registrador_ax = registrador_ax - registrador_ax
        elif operador1 == 0x02 and operador2 == 0x03:
            registrador_ax = registrador_ax - registrador_bx
        elif operador1 == 0x02 and operador2 == 0x04:
            registrador_ax = registrador_ax - registrador_cx
        elif operador1 == 0x02 and operador2 == 0x05:
            registrador_ax = registrador_ax - registrador_dx
        elif operador1 == 0x03 and operador2 == 0x02:
            registrador_bx = registrador_bx - registrador_ax
        elif operador1 == 0x03 and operador2 == 0x03:
            registrador_bx = registrador_bx - registrador_bx
        elif operador1 == 0x03 and operador2 == 0x04:
            registrador_bx = registrador_bx - registrador_cx
        elif operador1 == 0x03 and operador2 == 0x05:
            registrador_bx = registrador_bx - registrador_dx
        elif operador1 == 0x04 and operador2 == 0x02:
            registrador_cx = registrador_cx - registrador_ax
        elif operador1 == 0x04 and operador2 == 0x03:
            registrador_cx = registrador_cx - registrador_bx
        elif operador1 == 0x04 and operador2 == 0x04:
            registrador_cx = registrador_cx - registrador_cx
        elif operador1 == 0x04 and operador2 == 0x05:
            registrador_cx = registrador_cx - registrador_dx
        elif operador1 == 0x05 and operador2 == 0x02:
            registrador_dx = registrador_dx - registrador_ax
        elif operador1 == 0x05 and operador2 == 0x03:
            registrador_dx = registrador_dx - registrador_bx
        elif operador1 == 0x05 and operador2 == 0x04:
            registrador_dx = registrador_dx - registrador_cx
        elif operador1 == 0x05 and operador2 == 0x05:
            registrador_dx = registrador_dx - registrador_dx

    elif idInstrucao == 0x40:
        operador1 = memoria.getValorMemoria(registrador_cp + 1)
        operador2 = memoria.getValorMemoria(registrador_cp + 2)

        if operador1 == 0x02:
            registrador_ax = operador2
        elif operador1 == 0x03:
            registrador_bx = operador2
        elif operador1 == 0x04:
            registrador_cx = operador2
        elif operador1 == 0x05:
            registrador_dx = operador2

    elif idInstrucao == 0x41:
        operador1 = memoria.getValorMemoria(registrador_cp + 1)
        operador2 = memoria.getValorMemoria(registrador_cp + 2)

        if operador1 == 0x02 and operador2 == 0x02:
            registrador_ax = registrador_ax
        elif operador1 == 0x02 and operador2 == 0x03:
            registrador_ax = registrador_bx
        elif operador1 == 0x02 and operador2 == 0x04:
            registrador_ax = registrador_cx
        elif operador1 == 0x02 and operador2 == 0x05:
            registrador_ax = registrador_dx
        elif operador1 == 0x03 and operador2 == 0x02:
            registrador_bx = registrador_ax
        elif operador1 == 0x03 and operador2 == 0x03:
            registrador_bx = registrador_bx
        elif operador1 == 0x03 and operador2 == 0x04:
            registrador_bx = registrador_cx
        elif operador1 == 0x03 and operador2 == 0x05:
            registrador_bx = registrador_dx
        elif operador1 == 0x04 and operador2 == 0x02:
            registrador_cx = registrador_ax
        elif operador1 == 0x04 and operador2 == 0x03:
            registrador_cx = registrador_bx
        elif operador1 == 0x04 and operador2 == 0x04:
            registrador_cx = registrador_cx
        elif operador1 == 0x04 and operador2 == 0x05:
            registrador_cx = registrador_dx
        elif operador1 == 0x05 and operador2 == 0x02:
            registrador_dx = registrador_ax
        elif operador1 == 0x05 and operador2 == 0x03:
            registrador_dx = registrador_bx
        elif operador1 == 0x05 and operador2 == 0x04:
            registrador_dx = registrador_cx
        elif operador1 == 0x05 and operador2 == 0x05:
            registrador_dx = registrador_dx

    elif idInstrucao == 0x50:
        operador1 = memoria.getValorMemoria(registrador_cp + 1)

        registrador_cp = operador1

    elif idInstrucao == 0x60:
        operador1 = memoria.getValorMemoria(registrador_cp + 1)
        operador2 = memoria.getValorMemoria(registrador_cp + 2)

        if operador1 == operador2:
            flag_zero = 1
        else: flag_zero = 0

    elif idInstrucao == 0x61:
        operador1 = memoria.getValorMemoria(registrador_cp + 1)
        operador2 = memoria.getValorMemoria(registrador_cp + 2)

        if operador1 == 0x02 and operador2 == 0x02:
            if registrador_ax == registrador_ax:
                flag_zero = 1
            else:
                flag_zero = 0
        elif operador1 == 0x02 and operador2 == 0x03:
            if registrador_ax == registrador_bx:
                flag_zero = 1
            else:
                flag_zero = 0
        elif operador1 == 0x02 and operador2 == 0x04:
            if registrador_ax == registrador_cx:
                flag_zero = 1
            else:
                flag_zero = 0
        elif operador1 == 0x02 and operador2 == 0x05:
            if registrador_ax == registrador_dx:
                flag_zero = 1
            else:
                flag_zero = 0
        elif operador1 == 0x03 and operador2 == 0x02:
            if registrador_bx == registrador_ax:
                flag_zero = 1
            else:
                flag_zero = 0
        elif operador1 == 0x03 and operador2 == 0x03:
            if registrador_bx == registrador_bx:
                flag_zero = 1
            else:
                flag_zero = 0
        elif operador1 == 0x03 and operador2 == 0x04:
            if registrador_bx == registrador_cx:
                flag_zero = 1
            else:
                flag_zero = 0
        elif operador1 == 0x03 and operador2 == 0x05:
            if registrador_bx == registrador_dx:
                flag_zero = 1
            else:
                flag_zero = 0
        elif operador1 == 0x04 and operador2 == 0x02:
            if registrador_cx == registrador_ax:
                flag_zero = 1
            else:
                flag_zero = 0
        elif operador1 == 0x04 and operador2 == 0x03:
            if registrador_cx == registrador_bx:
                flag_zero = 1
            else:
                flag_zero = 0
        elif operador1 == 0x04 and operador2 == 0x04:
            if registrador_cx == registrador_cx:
                flag_zero = 1
            else:
                flag_zero = 0
        elif operador1 == 0x04 and operador2 == 0x05:
            if registrador_cx == registrador_dx:
                flag_zero = 1
            else:
                flag_zero = 0
        elif operador1 == 0x05 and operador2 == 0x02:
            if registrador_dx == registrador_ax:
                flag_zero = 1
            else:
                flag_zero = 0
        elif operador1 == 0x05 and operador2 == 0x03:
            if registrador_dx == registrador_bx:
                flag_zero = 1
            else:
                flag_zero = 0
        elif operador1 == 0x05 and operador2 == 0x04:
            if registrador_dx == registrador_cx:
                flag_zero = 1
            else:
                flag_zero = 0
        elif operador1 == 0x05 and operador2 == 0x05:
            if registrador_dx == registrador_dx:
                flag_zero = 1
            else:
                flag_zero = 0

    elif idInstrucao == 0x79:
        if flag_zero == 1:
            operador1 = memoria.getValorMemoria(registrador_cp + 1)
            registrador_cp = operador1




def calcularProximaInstrucao(idInstrucao):
    global registrador_ax
    global registrador_bx
    global registrador_cp
    global registrador_cx
    global registrador_dx
    global flag_zero

    print ('Implementar a calcularProximaInstrucao')

    if idInstrucao == 0x00:
        registrador_cp = registrador_cp + 3
    elif idInstrucao == 0x01:
        registrador_cp = registrador_cp + 3
    elif idInstrucao == 0x10:
        registrador_cp = registrador_cp + 2
    elif idInstrucao == 0x20:
        registrador_cp = registrador_cp + 2
    elif idInstrucao == 0x30:
        registrador_cp = registrador_cp + 3
    elif idInstrucao == 0x31:
        registrador_cp = registrador_cp + 3
    elif idInstrucao == 0x40:
        registrador_cp = registrador_cp + 3
    elif idInstrucao == 0x41:
        registrador_cp = registrador_cp + 3
    elif idInstrucao == 0x50:
        registrador_cp = registrador_cp + 2
    elif idInstrucao == 0x60:
        registrador_cp = registrador_cp + 3
    elif idInstrucao == 0x61:
        registrador_cp = registrador_cp + 3
    elif idInstrucao == 0x79:
        registrador_cp = registrador_cp + 2



def dumpRegistradores():
    if CPU_DEBUG:
        print(f'CP[{registrador_cp:02X}] \
            AX[{registrador_ax:02X}]  \
            BX[{registrador_bx:02X}]  \
            CX[{registrador_cx:02X}]  \
            DX[{registrador_dx:02X}]  \
            ZF[{flag_zero}] ')

if __name__ == '__main__':
    while (True):
        #Unidade de Controle
        idInstrucao = buscarEDecodificarInstrucao()

        #ULA
        lerOperadoresExecutarInstrucao(idInstrucao)  

        dumpRegistradores() 

        #Unidade de Controle
        calcularProximaInstrucao(idInstrucao)

        #apenas para nao ficar em loop voce pode comentar a linha abaixo =)
        sys.stdin.read(1)
    
