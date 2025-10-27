from codes.connection import con
from codes.connection_add import add
from codes.connection_fanout import fanout
from codes.removal import rem
from codes.removal_add import remadd
from qiskit import QuantumCircuit, QuantumRegister

def calc_all_qubit_num(n: int, m: int) -> int:
    
    # M is pair i.e.: M=3 means 3 pairs so 3*2=6
    # There are source and target as well so need to double the M
    # Need to double that again because 1 link to source and its target and 1 link to source and its edge relay
    source_target_node_pairs = m * 2 * 2
    
    # There are alaways 2 edge relay nodes
    # Both of them need exactly M piece of qubits so need to multiply thoose 2 with M
    edge_relay_node_pairs = 2 * m
    
    # N is the hop number so there are alaways N+1 pieces of relay nodes
    # Each hop need 2 qubits to form an link and every pair only needs one line so M must be divided by 2
    # All in all N*2*(M/2), and the double and half operation cancels eachother
    hop_inbetween_node_pairs = n * m
    
    return source_target_node_pairs + edge_relay_node_pairs + hop_inbetween_node_pairs

def step_init(all_qubit_num: int) -> QuantumCircuit:
    qc = QuantumCircuit(all_qubit_num)
    return qc

def step_input(qc: QuantumCircuit, all_qubit_num: int) -> QuantumCircuit:
    qcc = qc.copy()
    for i in range(0, all_qubit_num - 1, 2):
        qcc.h(i)
    for i in range(0, all_qubit_num - 1, 2):
        qcc.cx(i, i + 1)
    return qcc

def step_1(qc: QuantumCircuit, all_qubit_num: int, M: int) -> QuantumCircuit:
    qcc = qc.copy()
    resource = 2 * (M / 2) # there are 2 letters (a, b) before c
    target = resource + 1
    shift_ae = 4 * (M / 2) # there are 4 letters (a, b, c, d) before e
    for a in range(0, M / 2, M / 2):
        qcc.append(con(), [a, a + resource, a + target])
    for e in range(0 + shift_ae, M / 2, 2):
        qcc.append(con(), [e, e + resource, e + target])
    return qcc

def step_2(qc: QuantumCircuit, all_qubit_num: int, N: int) -> QuantumCircuit:
    qcc = qc.copy()
    qcc.append(con(), [17,18,19])
    qcc.append(rem(), [17,16])
    return qcc

def step_3(qc: QuantumCircuit, all_qubit_num: int) -> QuantumCircuit:
    qcc = qc.copy()
    return qcc

def step_4(qc: QuantumCircuit, all_qubit_num: int) -> QuantumCircuit:
    qcc = qc.copy()
    return qcc

def step_5(qc: QuantumCircuit, all_qubit_num: int) -> QuantumCircuit:
    qcc = qc.copy()
    return qcc

def step_6(qc: QuantumCircuit, all_qubit_num: int) -> QuantumCircuit:
    qcc = qc.copy()
    return qcc

def step_7(qc: QuantumCircuit, all_qubit_num: int) -> QuantumCircuit:
    qcc = qc.copy()
    return qcc

def step_8(qc: QuantumCircuit, all_qubit_num: int) -> QuantumCircuit:
    qcc = qc.copy()
    return qcc

# Encoding circuit function
def general_encoding() -> QuantumCircuit:

    N = 2
    M = 4
    all_qubit_num = calc_all_qubit_num(N, M)

    qc = QuantumCircuit(all_qubit_num)
    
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
    for i in range(0,31,2):
        qc.h(i)
    
    for i in range(0,31,2):
        qc.cx(i, i+1)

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
    qc.barrier(label="input")

    # Step 1
    qc.append(con(), [0,4,5])
    qc.append(con(), [2,6,7])
    qc.append(con(), [8,12,13])
    qc.append(con(), [10,14,15])
    qc.barrier(label="step 1")

    # Step 2
    qc.append(con(), [17,18,19])
    qc.append(rem(), [17,16])
    qc.append(con(), [21,22,23])
    qc.append(rem(), [21,20])
    qc.barrier(label="step 2")

    # Step 3
    qc.append(add(), [5,13,16,19])
    qc.append(add(), [7,15,20,23])
    qc.barrier(label="step 3")

    # Step 4
    qc.append(fanout(), [19,24,25,28,29])
    qc.append(fanout(), [23,26,27,30,31])
    qc.barrier(label="step 4")

    # Step 5
    qc.cx(29,9)
    qc.cx(31,11)
    qc.cx(25,1)
    qc.cx(27,3)
    qc.barrier(label="step 5")

    # Step 6
    qc.append(rem(), [29,19])
    qc.append(rem(), [31,23])
    qc.append(rem(), [25,19])
    qc.append(rem(), [27,23])
    qc.barrier(label="step 6")

    # Step 7
    qc.append(remadd(), [5,13,19])
    qc.append(remadd(), [7,15,23])
    qc.barrier(label="step 7")

    # Step 8
    qc.append(rem(), [5,0])
    qc.append(rem(), [7,2])
    qc.append(rem(), [13,8])
    qc.append(rem(), [15,10])
    qc.save_stabilizer("step 8")

    return qc