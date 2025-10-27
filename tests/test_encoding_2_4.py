from codes.encoding_2_4 import encoding_2_4
from codes.helper import trace_out, trace_debugger, list_qubit_registers, bell_measurement_stab
from matplotlib import pyplot as plt
from qiskit import transpile
from qiskit_aer import AerSimulator, StatevectorSimulator
from qiskit.visualization import plot_histogram
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler
from qiskit_ibm_runtime.fake_provider import FakeManilaV2
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager

def test_encoding_2_4() -> None:
    
    # Encoding circuit
    qc = encoding_2_4()
    #list_qubit_registers(qc)

    # Plotting circuit
    qc.draw("mpl", initial_state=True, fold=-1)
    plt.title("Encoding (N=2, M=4) circuit without additional registers", fontsize=16)
    plt.show()

    probabilities_a1f1, state_a1f1, purity_a1f1 = bell_measurement_stab(qc, 0, 9)
    
    probabilities_a2f2, state_a2f2, purity_a2f2 = bell_measurement_stab(qc, 2, 11)
    
    probabilities_b1e1, state_b1e1, purity_b1e1 = bell_measurement_stab(qc, 1, 8)
    
    probabilities_b2e2, state_b2e2, purity_b2e2 = bell_measurement_stab(qc, 3, 10)
    
    plot_histogram(probabilities_a1f1)
    plt.title("After applying the Encoding circuit this happens to A1 and F1 qubits (proof by doing Bell measurement)", fontsize=16)
    plt.show()
    print(f"Most likely Bell state for entangled A1, F1 qubits: {state_a1f1}\n")
    print(f"Purity of the Bell state of entangled A1, F1 qubits: {purity_a1f1:.4f}\n")
    
    plot_histogram(probabilities_a2f2)
    plt.title("After applying the Encoding circuit this happens to A2 and F2 qubits (proof by doing Bell measurement)", fontsize=16)
    plt.show()
    print(f"Most likely Bell state for entangled A2, F2 qubits: {state_a2f2}\n")
    print(f"Purity of the Bell state of entangled A2, F2 qubits: {purity_a2f2:.4f}\n")

    plot_histogram(probabilities_b1e1)
    plt.title("After applying the Encoding circuit this happens to B1 and E1 qubits (proof by doing Bell measurement)", fontsize=16)
    plt.show()
    print(f"Most likely Bell state for entangled B1, E1 qubits: {state_b1e1}\n")
    print(f"Purity of the Bell state of entangled B1, E1 qubits: {purity_b1e1:.4f}\n")
    
    plot_histogram(probabilities_b2e2)
    plt.title("After applying the Encoding circuit this happens to B2 and E2 qubits (proof by doing Bell measurement)", fontsize=16)
    plt.show()
    print(f"Most likely Bell state for entangled B2, E2 qubits: {state_b2e2}\n")
    print(f"Purity of the Bell state of entangled B2, E2 qubits: {purity_b2e2:.4f}\n")


    # Building circuit for 2 qubit EPR pair Bell measurement (checking A, F qubits)
    #probabilities_af, state_af, purity_af = bell_measurement(dm_fin_af)

    # Plotting final result to A and F qubits (using Bell measurement)
    #plot_histogram(probabilities_af)
    #plt.title("After applying the Encoding circuit this happens to A and F qubits (proof by doing Bell measurement)", fontsize=16)
    #plt.show()
    #print(f"Most likely Bell state for entangled A, F qubits: {state_af}\n")
    #print(f"Purity of the Bell state of entangled A, F qubits: {purity_af:.4f}\n")

    # Building circuit for 2 qubit EPR pair Bell measurement (checking B, E qubits)
    #probabilities_be, state_be, purity_be = bell_measurement(dm_fin_be)

    # Plotting final result to B and E qubits (using Bell measurement)
    #plot_histogram(probabilities_be)
    #plt.title("After applying the Encoding circuit this happens to B and E qubits (proof by doing Bell measurement)", fontsize=16)
    #plt.show()
    #print(f"Most likely Bell state for entangled B, E qubits: {state_be}\n")
    #print(f"Purity of the Bell state of entangled B, E qubits: {purity_be:.4f}\n")
    
    # Debugging entanglement on the whole circuit
    #trace_debugger(sv_8, [0,5], 16)
    #trace_debugger(sv_8, [1,4], 16)