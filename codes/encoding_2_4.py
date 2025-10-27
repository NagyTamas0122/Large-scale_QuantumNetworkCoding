from codes.connection import con
from codes.connection_add import add
from codes.connection_fanout import fanout
from codes.removal import rem
from codes.removal_add import remadd
from qiskit import QuantumCircuit, QuantumRegister

# Encoding circuit function
def encoding_2_4() -> QuantumCircuit:

    # Initialize quantum circuit
    qc = QuantumCircuit(QuantumRegister(1, name='A1'), #0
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
                        QuantumRegister(1, name='N2')) #31
    
    # Adding gates to the circuit

    # Input
    qc.h(0)
    qc.h(2)
    qc.h(4)
    qc.h(6)
    qc.h(8)
    qc.h(10)
    qc.h(12)
    qc.h(14)
    qc.h(16)
    qc.h(18)
    qc.h(20)
    qc.h(22)
    qc.h(24)
    qc.h(26)
    qc.h(28)
    qc.h(30)
    qc.cx(0,1)
    qc.cx(2,3)
    qc.cx(4,5)
    qc.cx(6,7)
    qc.cx(8,9)
    qc.cx(10,11)
    qc.cx(12,13)
    qc.cx(14,15)
    qc.cx(16,17)
    qc.cx(18,19)
    qc.cx(20,21)
    qc.cx(22,23)
    qc.cx(24,25)
    qc.cx(26,27)
    qc.cx(28,29)
    qc.cx(30,31)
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