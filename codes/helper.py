from qiskit import QuantumCircuit, ClassicalRegister, transpile
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector, DensityMatrix, partial_trace
from typing import Tuple, List, Dict
import numpy as np

# Trace out some qubits from a statevector while keeping others
def trace_out(total_qubits: int, sv: Statevector, keep_qubit_list: List[int]) -> DensityMatrix:
    
    all_qubits = list(range(total_qubits))
    trace_out = [q for q in all_qubits if q not in keep_qubit_list]
    dm = partial_trace(sv, trace_out)
    
    return dm

# Creating Quantum circuit for 2 qubit EPR pair Bell measurement (measurement done on density matrix)
def bell_measurement_dm(dm: DensityMatrix) -> Tuple[Dict, str, str]:
    
    qc_bell = QuantumCircuit(2)
    qc_bell.cx(0,1)
    qc_bell.h(0)
    
    dm_bell = dm.evolve(qc_bell)
    probabilities = dm_bell.probabilities_dict()
    likely_result = max(probabilities, key=probabilities.get)
    bell_map = {
        '00': r'|Φ⁺⟩ = (|00⟩ + |11⟩) / √2',
        '01': r'|Ψ⁺⟩ = (|01⟩ + |10⟩) / √2',
        '10': r'|Φ⁻⟩ = (|00⟩ - |11⟩) / √2',
        '11': r'|Ψ⁻⟩ = (|01⟩ - |10⟩) / √2',
    }
    bell_state = bell_map.get(likely_result, 'Unknown')
    
    purity = np.real(np.trace(dm.data @ dm.data))
    
    return probabilities, bell_state, purity

# Doing Bell measurement (measurement done on stabilizer)
def bell_measurement_stab(qc: QuantumCircuit, qr1: int, qr2: int) -> Tuple[Dict, str, str]:
    qc2 = qc.copy()
    cr = ClassicalRegister(2, "c")
    qc2.add_register(cr)

    qc2.cx(qr1, qr2)
    qc2.h(qr1)
    qc2.measure([qr1, qr2], cr)

    tqc2 = transpile(qc2, AerSimulator(method='stabilizer'))
    result = AerSimulator(method='stabilizer').run(tqc2, shots=1000).result()
    counts = result.get_counts()
    
    states = ['00', '01', '10', '11']
    probs = {i: counts.get(i, 0) / 1000 for i in states}
    bell_map = {
        '00': r'|Φ⁺⟩ = (|00⟩ + |11⟩) / √2',
        '01': r'|Ψ⁺⟩ = (|01⟩ + |10⟩) / √2',
        '10': r'|Φ⁻⟩ = (|00⟩ - |11⟩) / √2',
        '11': r'|Ψ⁻⟩ = (|01⟩ - |10⟩) / √2',
    }
    likely_state = max(probs, key=probs.get)
    bell_state = bell_map[likely_state]
    
    purity = sum(p * p for p in probs.values())
    
    return probs, bell_state, purity

# Helper function to debug entanglement on a whole circuit
def trace_debugger(global_state: Statevector | DensityMatrix, target_qubits: List[int], total_qubits: int) -> None:
    
    if isinstance(global_state, Statevector):
        global_state = DensityMatrix(global_state)

    all_indices = list(range(total_qubits))
    rest_indices = [i for i in all_indices if i not in target_qubits]
    
    reduced_state = partial_trace(global_state, rest_indices)
    rho_squared = reduced_state.data @ reduced_state.data
    full_purity = np.trace(rho_squared.data).real

    print(f"\nPurity of target qubits {target_qubits}: {full_purity:.4f}")
    if np.isclose(full_purity, 1.0):
        print("Target pair is NOT entangled with the rest.")
    else:
        print("Target pair IS entangled with the rest of the system.")

    entangled_with = []
    for i in rest_indices:
        subset = partial_trace(global_state, [j for j in all_indices if j not in target_qubits + [i]])
        purity = np.trace(subset.data @ subset.data).real
        if not np.isclose(purity, 1.0):
            entangled_with.append(i)
            print(f"\tEntangled with qubit {i} (purity: {purity:.4f})")

    if not entangled_with:
        print("No individual qubit is entangled with the pair.")

# List all of the quantum registers of a circuit
def list_qubit_registers(qc: QuantumCircuit) -> None:
    
    for i, q in enumerate(qc.qubits):
        print(f"{i}: {q}")
    
    print("\n")

# Calulating necessary qubit number for the circuit
def calc_all_qubit_num(N: int, M: int) -> int:
    
    # M is the pair of source-target nodes i.e.: M = 4 means 4 source and 4 target
    # Because they are pairs we need to double the M
    # Need to double that again because 1 link from source to its target and 1 link from source to its edge relay node
    source_target_node_pairs = M * 2 * 2
    
    # There are alaways 2 edge relay nodes
    # Both of them need exactly M piece of qubits so need to multiply those 2 with M
    edge_relay_node_pairs = 2 * M
    
    # N is the hop number so there are alaways N+1 pieces of relay nodes
    # Each hop need 2 qubits to form an link and every pair only needs one line so M must be divided by 2
    # All in all it's N * 2 * (M / 2), and the double and half operation cancels each other
    hop_inbetween_node_pairs = N * M
    
    return source_target_node_pairs + edge_relay_node_pairs + hop_inbetween_node_pairs

# Finding the first occurrence of a letter (quantum register)
# Afer finding it I can exploit the properties of the circuit (namely that the letters are alawys in pairs i.e.: A-B, C-D, E-F ...) 
def find_letter(letter: str, N: int, M: int) -> int:
    
    # First letter (quantum register) is alawys A1 (0th index)
    a = 0
    
    # Need to differentiate the I-J pair for post J letter pinpointing
    skip_ij = N * M

    # Number of operations
    OP_NUM = (int)(M // 2)
    
    # Searching for the index of the first occurrence of the specific letter (quantum register)
    match letter:
        
        case 'A':
            a = 0
            return (int)(a)
        
        case 'B':
            shift_ab = 1 # a1 (b is even)
            b = a + shift_ab
            return (int)(b)
        
        case 'C':
            shift_ac = 2 * OP_NUM # a, b (c is odd)
            c = a + shift_ac
            return (int)(c)
        
        case 'D':
            shift_ad = (2 * OP_NUM) + 1 # a, b, c1 (d is even)
            d = a + shift_ad
            return (int)(d)
        
        case 'E':
            shift_ae = 4 * OP_NUM # a, b, c, d (e is odd)
            e = a + shift_ae
            return (int)(e)
        
        case 'F':
            shift_af = (4 * OP_NUM) + 1 # a, b, c, d, e1 (f is even)
            f = a + shift_af
            return (int)(f)
        
        case 'G':
            shift_ag = 6 * OP_NUM # a, b, c, d, e, f (g is odd)
            g = a + shift_ag
            return (int)(g)
        
        case 'H':
            shift_ah = 6 * OP_NUM + 1 # a, b, c, d, e, f, g1 (h is even)
            h = a + shift_ah
            return (int)(h)
        
        case 'I':
            shift_ai = 8 * OP_NUM # a, b, c, d, e, f, g, h (i is odd)
            i = a + shift_ai
            return (int)(i)
        
        case 'J':
            shift_aj = (8 * OP_NUM) + 1 # a, b, c, d, e, f, g, h, i1 (j is even)
            j = a + shift_aj
            return (int)(j)
        
        case 'K':
            shift_ak = (8 * OP_NUM) + skip_ij # a, b, c, d, e, f, g, h, i, j (k is odd)
            k = a + shift_ak
            return (int)(k)
        
        case 'L':
            shift_al = (8 * OP_NUM) + skip_ij + 1 # a, b, c, d, e, f, g, h, i, j k1 (l is even)
            l = a + shift_al
            return (int)(l)
        
        case 'M':
            shift_am = (8 * OP_NUM) + skip_ij + (2 * OP_NUM) # a, b, c, d, e, f, g, h, i, j, k, l (m is odd)
            m = a + shift_am
            return (int)(m)
        
        case 'N':
            shift_an = ((8 * OP_NUM) + skip_ij + (2 * OP_NUM)) + 1 # a, b, c, d, e, f, g, h, i, j, k, l, m1 (n is even)
            n = a + shift_an
            return (int)(n)
        
        case _:
            return -1
    
    return -2