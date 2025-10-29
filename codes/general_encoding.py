from codes.connection import con
from codes.connection_add import add
from codes.connection_fanout import fanout
from codes.removal import rem
from codes.removal_add import remadd
from qiskit import QuantumCircuit, QuantumRegister
from codes.helper import list_qubit_registers, calc_all_qubit_num, find_letter

def step_init(all_qubit_num: int) -> QuantumCircuit:
    qc = QuantumCircuit(all_qubit_num)
    return qc

def step_input(qc: QuantumCircuit, all_qubit_num: int) -> QuantumCircuit:
    qcc = qc.copy()
    for i in range(0, all_qubit_num - 1, 2):
        qcc.h(i)
    for i in range(0, all_qubit_num - 1, 2):
        qcc.cx(i, i + 1)
    qcc.barrier(label="input")
    return qcc

def step_1(qc: QuantumCircuit, N: int, M: int) -> QuantumCircuit:
    qcc = qc.copy()
    #a = 0 # letter variable means the first occurence of that letter
    #shift_ac = 2 * (M / 2) # a, b (c is odd)
    #c = a + shift_ac
    #shift_ad = (2 * (M / 2)) + 1 # a, b, c1 (d is even)
    #d = a + shift_ad
    a = find_letter('A', N, M)
    c = find_letter('C', N, M)
    d = find_letter('D', N, M)
    for x in range((int)(M / 2)):
        qcc.append(con(), [a, c, d])
        a += 2
        c += 2
        d += 2
    #a = 0
    #shift_ae = 4 * (M / 2) # a, b, c, d (e is odd)
    #e = a + shift_ae
    #shift_ag = 6 * (M / 2) # a, b, c, d, e, f (g is odd)
    #g = a + shift_ag
    #shift_ah = 6 * (M / 2) + 1 # a, b, c, d, e, f, g1 (h is even)
    #h = a + shift_ah
    e = find_letter('E', N, M)
    g = find_letter('G', N, M)
    h = find_letter('H', N, M)
    for x in range((int)(M / 2)):
        qcc.append(con(), [e, g, h])
        e += 2
        g += 2
        h += 2
    qcc.barrier(label="step_1")
    return qcc

def step_2(qc: QuantumCircuit, N: int, M: int) -> QuantumCircuit:
    qcc = qc.copy()
    if N < 2:
        return qcc
    #a = 0 # letter variable means the first occurence of that letter
    #shift_ai = 8 * (M / 2) # a, b, c, d, e, f, g, h (i is odd)
    #i = a + shift_ai
    #shift_aj = (8 * (M / 2)) + 1 # a, b, c, d, e, f, g, h, i1 (j is even)
    #j = a + shift_aj
    i = find_letter('I', N, M)
    j = find_letter('J', N, M)
    for x in range((int)((M / 2) * (N - 1))):
        qcc.append(con(), [j, i + 2, j + 2])
        qcc.append(rem(), [j, i])
        i += (2 * N)
        j += (2 * N) # going through the i-j pairs rowwise i.e.: i_11 ... i_1m, i_21 ... i_2m  .....
    qcc.barrier(label="step_2")
    return qcc

def step_3(qc: QuantumCircuit, N: int, M: int) -> QuantumCircuit:
    qcc = qc.copy()
    #a = 0 # letter variable means the first occurence of that letter
    #shift_ad = (2 * (M / 2)) + 1 # a, b, c1 (d is even)
    #d = a + shift_ad
    #shift_ah = (6 * (M / 2)) + 1 # a, b, c, d, e, f, g1 (h is even)
    #h = a + shift_ah
    #shift_ai = 8 * (M / 2) # a, b, c, d, e, f, g, h (i is odd)
    #i = a + shift_ai
    #shift_aj = (8 * (M / 2)) + 1 # a, b, c, d, e, f, g, h, i1 (j is even)
    #j = a + shift_aj + N
    d = find_letter('D', N, M)
    h = find_letter('H', N, M)
    i = find_letter('I', N, M)
    j = find_letter('J', N, M) + N
    if N < 2:
        j -= N
    #print(f"D={d}, H={h}, I={i}, J={j}")
    for x in range((int)(M / 2)):
        #print(f"loop {x}: d={d}, h={h}, i={i}, j={j}")
        qcc.append(add(), [(int)(d), (int)(h), (int)(i), (int)(j)])
        d += 2
        h += 2
        i += (2 * N)
        j += (2 * N)
    qcc.barrier(label="step_3")
    return qcc

def step_4(qc: QuantumCircuit, N: int, M: int) -> QuantumCircuit:
    qcc = qc.copy()
    #a = 0
    #shift_aj = (8 * (M / 2)) + 1 # a, b, c, d, e, f, g, h, i1 (j is even)
    #j = a + shift_aj + N
    #skip_ij = N * M
    #shift_ak = (8 * (M / 2)) + skip_ij # a, b, c, d, e, f, g, h, i, j (k is odd)
    #k = a + shift_ak
    #shift_al = (8 * (M / 2)) + skip_ij + 1 # a, b, c, d, e, f, g, h, i, j k1 (l is even)
    #l = a + shift_al
    #shift_am = (8 * (M / 2)) + skip_ij + (2 * (M / 2)) # a, b, c, d, e, f, g, h, i, j, k, l (m is odd)
    #m = a + shift_am
    #shift_an = ((8 * (M / 2)) + skip_ij + (2 * (M / 2))) + 1 # a, b, c, d, e, f, g, h, i, j, k, l, m1 (n is even)
    #n = a + shift_an
    j = find_letter('J', N, M) + N
    k = find_letter('K', N, M)
    l = find_letter('L', N, M)
    m = find_letter('M', N, M)
    n = find_letter('N', N, M)
    if N < 2:
        j -= N
    print(f"J={j}, K={k}, L={l}, M={m}, N={n}")
    for x in range((int)(M / 2)):
        print(f"loop {x}: j={j}, k={k}, l={l}, m={m}, n={n}")
        qcc.append(fanout(), [(int)(j), (int)(k), (int)(l), (int)(m), (int)(n)])
        j += (2 * N)
        k += 2
        l += 2
        m += 2
        n += 2
    qcc.barrier(label="step 4")
    return qcc

def step_5(qc: QuantumCircuit, N: int, M: int) -> QuantumCircuit:
    qcc = qc.copy()
    #a = 0
    #skip_ij = N * M
    #shift_an = ((8 * (M / 2)) + skip_ij + (2 * (M / 2))) + 1 # a, b, c, d, e, f, g, h, i, j, k, l, m1 (n is even)
    #n = a + shift_an
    #shift_af = (4 * (M / 2)) + 1 # a, b, c, d, e1 (f is even)
    #f = a + shift_af
    #shift_al = (8 * (M / 2)) + skip_ij + 1 # a, b, c, d, e, f, g, h, i, j k1 (l is even)
    #l = a + shift_al
    #shift_ab = 1 # a1 (b is even)
    #b = a + shift_ab
    n = find_letter('N', N, M)
    f = find_letter('F', N, M)
    l = find_letter('L', N, M)
    b = find_letter('B', N, M)
    for x in range((int)(M / 2)):
        qcc.cx((int)(n), (int)(f))
        qcc.cx((int)(l), (int)(b))
        n += 2
        f += 2
        l += 2
        b += 2
    qcc.barrier(label="step 5")
    return qcc

def step_6(qc: QuantumCircuit, N: int, M: int) -> QuantumCircuit:
    qcc = qc.copy()
    #a = 0
    #skip_ij = N * M
    #shift_aj = (8 * (M / 2)) + 1 # a, b, c, d, e, f, g, h, i1 (j is even)
    #j = a + shift_aj + N
    #shift_an = ((8 * (M / 2)) + skip_ij + (2 * (M / 2))) + 1 # a, b, c, d, e, f, g, h, i, j, k, l, m1 (n is even)
    #n = a + shift_an
    #shift_al = (8 * (M / 2)) + skip_ij + 1 # a, b, c, d, e, f, g, h, i, j k1 (l is even)
    #l = a + shift_al
    j = find_letter('J', N, M) + N
    n = find_letter('N', N, M)
    l = find_letter('L', N, M)
    if N < 2:
        j -= N
    for x in range((int)(M / 2)):
        qcc.append(rem(), [(int)(n), (int)(j)])
        qcc.append(rem(), [(int)(l), (int)(j)])
        j += (2 * N)
        n += 2
        l += 2
    qcc.barrier(label="step 6")
    return qcc

def step_7(qc: QuantumCircuit, N: int, M: int) -> QuantumCircuit:
    qcc = qc.copy()
    #a = 0
    #skip_ij = N * M
    #shift_aj = (8 * (M / 2)) + 1 # a, b, c, d, e, f, g, h, i1 (j is even)
    #j = a + shift_aj + N
    #shift_ad = (2 * (M / 2)) + 1 # a, b, c1 (d is even)
    #d = a + shift_ad
    #shift_ah = (6 * (M / 2)) + 1 # a, b, c, d, e, f, g1 (h is even)
    #h = a + shift_ah
    j = find_letter('J', N, M) + N
    d = find_letter('D', N, M)
    h = find_letter('H', N, M)
    if N < 2:
        j -= N
    for x in range((int)(M / 2)):
        qcc.append(remadd(), [(int)(d), (int)(h), (int)(j)])
        j += (2 * N)
        d += 2
        h += 2
    qcc.barrier(label="step 7")
    return qcc

def step_8(qc: QuantumCircuit, N: int, M: int) -> QuantumCircuit:
    qcc = qc.copy()
    #a = 0
    #shift_ad = (2 * (M / 2)) + 1 # a, b, c1 (d is even)
    #d = a + shift_ad
    #shift_ah = (6 * (M / 2)) + 1 # a, b, c, d, e, f, g1 (h is even)
    #h = a + shift_ah
    #shift_ae = 4 * (M / 2) # a, b, c, d (e is odd)
    #e = a + shift_ae
    a = find_letter('A', N, M)
    d = find_letter('D', N, M)
    h = find_letter('H', N, M)
    e = find_letter('E', N, M)
    for x in range((int)(M / 2)):
        qcc.append(rem(), [(int)(d), (int)(a)])
        qcc.append(rem(), [(int)(h), (int)(e)])
        d += 2
        h += 2
        a += 2
        e += 2
    qcc.save_stabilizer("step 8")
    return qcc

# Encoding circuit function
def general_encoding(N: int, M: int) -> QuantumCircuit:

    #N = 2
    #M = 4
    all_qubit_num = calc_all_qubit_num(N, M)

    qc_init = step_init(all_qubit_num)
    #list_qubit_registers(qc_init)
    qc_input = step_input(qc_init, all_qubit_num)
    qc_1 = step_1(qc_input, N, M)
    qc_2 = step_2(qc_1, N ,M)
    qc_3 = step_3(qc_2, N, M)
    qc_4 = step_4(qc_3, N, M)
    qc_5 = step_5(qc_4, N, M)
    qc_6 = step_6(qc_5, N, M)
    qc_7 = step_7(qc_6, N, M)
    qc = step_8(qc_7, N, M)
    #qc.save_stabilizer("step 8")
    
    # Initialize quantum circuit
    '''qc = QuantumCircuit(QuantumRegister(1, name='A1'), #0
                        QuantumRegister(1, name='B1'), #1
                        QuantumRegister(1, name='A2'), #2
                        QuantumRegister(1, name='B2'), #3
                        QuantumRegister(1, name='C1'), #4
                        QuantumRegister(1, name='D1'), #5
                        QuantumRegister(1, name='C2'), #6
                        QuantumRegister(1, name='D2'), #7
                        QuantumRegister(1, name='E1'), #8
                        QuantumRegister(1, name='F1'), #9
                        QuantumRegister(1, name='E2'), #10
                        QuantumRegister(1, name='F2'), #11
                        QuantumRegister(1, name='G1'), #12
                        QuantumRegister(1, name='H1'), #13
                        QuantumRegister(1, name='G2'), #14
                        QuantumRegister(1, name='H2'), #15
                        QuantumRegister(1, name='I11'), #16
                        QuantumRegister(1, name='J11'), #17
                        QuantumRegister(1, name='I12'), #18
                        QuantumRegister(1, name='J12'), #19
                        QuantumRegister(1, name='I21'), #20
                        QuantumRegister(1, name='J21'), #21
                        QuantumRegister(1, name='I22'), #22
                        QuantumRegister(1, name='J22'), #23
                        QuantumRegister(1, name='K1'), #24
                        QuantumRegister(1, name='L1'), #25
                        QuantumRegister(1, name='K2'), #26
                        QuantumRegister(1, name='L2'), #27
                        QuantumRegister(1, name='M1'), #28
                        QuantumRegister(1, name='N1'), #29
                        QuantumRegister(1, name='M2'), #30
                        QuantumRegister(1, name='N2')) #31'''
    
    # Adding gates to the circuit

    # Input
    '''for i in range(0,31,2):
        qc.h(i)
    
    for i in range(0,31,2):
        qc.cx(i, i+1)'''

    #qc.h(0)
    #qc.h(2)
    #qc.h(4)
    #qc.h(6)
    #qc.h(8)
    #qc.h(10)
    #qc.h(12)
    #qc.h(14)
    #qc.h(16)
    #qc.h(18)
    #qc.h(20)
    #qc.h(22)
    #qc.h(24)
    #qc.h(26)
    #qc.h(28)
    #qc.h(30)
    #qc.cx(0,1)
    #qc.cx(2,3)
    #qc.cx(4,5)
    #qc.cx(6,7)
    #qc.cx(8,9)
    #qc.cx(10,11)
    #qc.cx(12,13)
    #qc.cx(14,15)
    #qc.cx(16,17)
    #qc.cx(18,19)
    #qc.cx(20,21)
    #qc.cx(22,23)
    #qc.cx(24,25)
    #qc.cx(26,27)
    #qc.cx(28,29)
    #qc.cx(30,31)
    #qc.barrier(label="input")

    # Step 1
    #qc.append(con(), [0,4,5])
    #qc.append(con(), [2,6,7])
    #qc.append(con(), [8,12,13])
    #qc.append(con(), [10,14,15])
    #qc.barrier(label="step 1")

    # Step 2
    #qc.append(con(), [17,18,19])
    #qc.append(rem(), [17,16])
    #qc.append(con(), [21,22,23])
    #qc.append(rem(), [21,20])
    #qc.barrier(label="step 2")

    # Step 3
    #qc.append(add(), [5,13,16,19])
    #qc.append(add(), [7,15,20,23])
    #qc.barrier(label="step 3")

    # Step 4
    #qc.append(fanout(), [19,24,25,28,29])
    #qc.append(fanout(), [23,26,27,30,31])
    #qc.barrier(label="step 4")

    # Step 5
    #qc.cx(29,9)
    #qc.cx(31,11)
    #qc.cx(25,1)
    #qc.cx(27,3)
    #qc.barrier(label="step 5")

    # Step 6
    #qc.append(rem(), [29,19])
    #qc.append(rem(), [31,23])
    #qc.append(rem(), [25,19])
    #qc.append(rem(), [27,23])
    #qc.barrier(label="step 6")

    # Step 7
    #qc.append(remadd(), [5,13,19])
    #qc.append(remadd(), [7,15,23])
    #qc.barrier(label="step 7")

    # Step 8
    #qc.append(rem(), [5,0])
    #qc.append(rem(), [7,2])
    #qc.append(rem(), [13,8])
    #qc.append(rem(), [15,10])
    #qc.save_stabilizer("step 8")

    return qc