from codes.encoding_2_4 import encoding_2_4
from codes.helper import trace_out, bell_measurement, trace_debugger, list_qubit_registers, bell_measurement_2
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