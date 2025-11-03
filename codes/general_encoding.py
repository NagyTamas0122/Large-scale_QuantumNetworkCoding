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
    
    OP_NUM = (int)(M // 2) # Number of operations
    
    a = find_letter('A', N, M)
    c = find_letter('C', N, M)
    d = find_letter('D', N, M)
    
    for x in range(OP_NUM):
        qcc.append(con(), [a, c, d])
        a += 2
        c += 2
        d += 2
    
    e = find_letter('E', N, M)
    g = find_letter('G', N, M)
    h = find_letter('H', N, M)
    
    for x in range(OP_NUM):
        qcc.append(con(), [e, g, h])
        e += 2
        g += 2
        h += 2
    
    qcc.barrier(label="step_1")
    
    return qcc

def step_2(qc: QuantumCircuit, N: int, M: int) -> QuantumCircuit:
    qcc = qc.copy()
    
    # If N = 1 then one line consist of only 1-1 I-J so no need for step 2
    if N < 2:
        return qcc
    
    OP_NUM = (int)(M // 2) # Number of operations (How many "lines")
    OP_NUM_LINE = (int)(N - 1) # How many con-rem in 1 "line"
    i = find_letter('I', N, M)
    i_line = find_letter('I', N, M)
    j = find_letter('J', N, M)
    j_line = find_letter('J', N, M)

    # Going through the I-J pairs columnwise i.e.: I_11 ... I_1m, I_21 ... I_2m  .....
    for x in range(OP_NUM):
        for y in range(OP_NUM_LINE):
            qcc.append(con(), [j, i + 2, j + 2])
            qcc.append(rem(), [j, i_line])
            i += 2
            j += 2
        i_line += (2 * N)
        i = i_line
        j_line += (2 * N)
        j = j_line
    
    qcc.barrier(label="step_2")
    
    return qcc

def step_3(qc: QuantumCircuit, N: int, M: int) -> QuantumCircuit:
    qcc = qc.copy()
    
    OP_NUM = (int)(M // 2) # Number of operations
    d = find_letter('D', N, M)
    h = find_letter('H', N, M)
    i = find_letter('I', N, M)
    j = find_letter('J', N, M) + 2 * (N - 1) # Last J in first "line"
    
    # If N = 1 then the first occurrence of j is the last as well
    if N < 2:
        j -= 2 * (N - 1)
    
    for x in range(OP_NUM):
        qcc.append(add(), [d, h, i, j])
        d += 2
        h += 2
        i += (2 * N)
        j += (2 * N)
    
    qcc.barrier(label="step_3")
    
    return qcc

def step_4(qc: QuantumCircuit, N: int, M: int) -> QuantumCircuit:
    qcc = qc.copy()
    
    OP_NUM = (int)(M // 2) # Number of operations
    j = find_letter('J', N, M) + 2 * (N - 1) # Last J in first "line"
    k = find_letter('K', N, M)
    l = find_letter('L', N, M)
    m = find_letter('M', N, M)
    n = find_letter('N', N, M)
    
    # If N = 1 then the first occurrence of j is the last as well
    if N < 2:
        j -= 2 * (N - 1)
    
    for x in range(OP_NUM):
        qcc.append(fanout(), [j, k, l, m, n])
        j += (2 * N)
        k += 2
        l += 2
        m += 2
        n += 2
    
    qcc.barrier(label="step 4")
    
    return qcc

def step_5(qc: QuantumCircuit, N: int, M: int) -> QuantumCircuit:
    qcc = qc.copy()
    
    OP_NUM = (int)(M // 2) # Number of operations
    n = find_letter('N', N, M)
    f = find_letter('F', N, M)
    l = find_letter('L', N, M)
    b = find_letter('B', N, M)
    
    for x in range(OP_NUM):
        qcc.cx(n, f)
        qcc.cx(l, b)
        n += 2
        f += 2
        l += 2
        b += 2
    
    qcc.barrier(label="step 5")
    
    return qcc

def step_6(qc: QuantumCircuit, N: int, M: int) -> QuantumCircuit:
    qcc = qc.copy()
    
    OP_NUM = (int)(M // 2) # Number of operations
    j = find_letter('J', N, M) + 2 * (N - 1) # Last J in first "line"
    n = find_letter('N', N, M)
    l = find_letter('L', N, M)
    
    # If N = 1 then the first occurrence of j is the last as well
    if N < 2:
        j -= 2 * (N - 1)
    
    for x in range(OP_NUM):
        qcc.append(rem(), [n, j])
        qcc.append(rem(), [l, j])
        j += (2 * N)
        n += 2
        l += 2
    
    qcc.barrier(label="step 6")
    
    return qcc

def step_7(qc: QuantumCircuit, N: int, M: int) -> QuantumCircuit:
    qcc = qc.copy()
    
    OP_NUM = (int)(M // 2) # Number of operations
    j = find_letter('J', N, M) + 2 * (N - 1) # Last J in first "line"
    d = find_letter('D', N, M)
    h = find_letter('H', N, M)
    
    # If N = 1 then the first occurrence of j is the last as well
    if N < 2:
        j -= 2 * (N - 1)
    
    for x in range(OP_NUM):
        qcc.append(remadd(), [d, h, j])
        j += (2 * N)
        d += 2
        h += 2
    
    qcc.barrier(label="step 7")
    
    return qcc

def step_8(qc: QuantumCircuit, N: int, M: int) -> QuantumCircuit:
    qcc = qc.copy()
    
    OP_NUM = (int)(M // 2) # Number of operations
    a = find_letter('A', N, M)
    d = find_letter('D', N, M)
    h = find_letter('H', N, M)
    e = find_letter('E', N, M)
    
    for x in range(OP_NUM):
        qcc.append(rem(), [d, a])
        qcc.append(rem(), [h, e])
        d += 2
        h += 2
        a += 2
        e += 2
    
    qcc.save_stabilizer("step 8")
    
    return qcc

# General encoding circuit function
def general_encoding(N: int, M: int) -> QuantumCircuit:

    # Checking for invalid N value
    assert N >= 1 and isinstance(N, int), "N must be at least 1 and must be positive integer!"

    # Checking for invalid M value
    assert M >= 2 and M % 2 == 0 and isinstance(M, int), "M must be at least 2 and must be positive even integer!"
    
    # Calculating the necessary number of qubits to create the circuit
    all_qubit_num = calc_all_qubit_num(N, M)

    # Initialize quantum circuit
    qc_init = step_init(all_qubit_num)
    
    # Input
    qc_input = step_input(qc_init, all_qubit_num)
    
    # Step 1
    qc_1 = step_1(qc_input, N, M)
    
    # Step 2
    qc_2 = step_2(qc_1, N ,M)
    
    # Step 3
    qc_3 = step_3(qc_2, N, M)
    
    # Step 4
    qc_4 = step_4(qc_3, N, M)
    
    # Step 5
    qc_5 = step_5(qc_4, N, M)
    
    # Step 6
    qc_6 = step_6(qc_5, N, M)
    
    # Step 7
    qc_7 = step_7(qc_6, N, M)
    
    # Step 8
    qc = step_8(qc_7, N, M)

    return qc