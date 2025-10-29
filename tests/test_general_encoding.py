from codes.general_encoding import general_encoding
from codes.helper import list_qubit_registers, bell_measurement_stab, find_letter
from matplotlib import pyplot as plt
from qiskit.visualization import plot_histogram

def test_general_encoding(N: int, M: int) -> None:
    
    # Encoding circuit
    qc = general_encoding(N, M)
    #list_qubit_registers(qc)

    # Plotting circuit
    qc.draw("mpl", initial_state=True, fold=-1)
    plt.title(f"Encoding (N={N}, M={M}) circuit without additional registers", fontsize=16)
    plt.show()

    a = find_letter('A', N, M)
    f = find_letter('F', N, M)
    b = find_letter('B', N, M)
    e = find_letter('E', N, M)
    idx = 1
    for x in range((int)(M / 2)):
        probabilities_af, state_af, purity_af = bell_measurement_stab(qc, a, f)
        plot_histogram(probabilities_af)
        plt.title(f"After applying the Encoding circuit this happens to A{idx} and F{idx} qubits (proof by doing Bell measurement)", fontsize=16)
        plt.show()
        print(f"Most likely Bell state for entangled A{idx}, F{idx} qubits: {state_af}\n")
        print(f"Purity of the Bell state of entangled A{idx}, F{idx} qubits: {purity_af:.4f}\n")
        idx += 1
    idx = 1
    for x in range((int)(M / 2)):
        probabilities_be, state_be, purity_be = bell_measurement_stab(qc, b, e)
        plot_histogram(probabilities_be)
        plt.title(f"After applying the Encoding circuit this happens to B{idx} and E{idx} qubits (proof by doing Bell measurement)", fontsize=16)
        plt.show()
        print(f"Most likely Bell state for entangled B{idx}, E{idx} qubits: {state_be}\n")
        print(f"Purity of the Bell state of entangled B{idx}, E{idx} qubits: {purity_be:.4f}\n")
        idx += 1
    
    
    # Running the encoding (N=2, M=4) circuit and doing Bell measurement (checking A1 and F1 qubits)
    #probabilities_a1f1, state_a1f1, purity_a1f1 = bell_measurement_stab(qc, 0, 9)
    
    # Running the encoding (N=2, M=4) circuit and doing Bell measurement (checking A2 and F2 qubits)
    #probabilities_a2f2, state_a2f2, purity_a2f2 = bell_measurement_stab(qc, 2, 11)
    
    # Running the encoding (N=2, M=4) circuit and doing Bell measurement (checking B1 and E1 qubits)
    #probabilities_b1e1, state_b1e1, purity_b1e1 = bell_measurement_stab(qc, 1, 8)
    
    # Running the encoding (N=2, M=4) circuit and doing Bell measurement (checking B2 and E2 qubits)
    #probabilities_b2e2, state_b2e2, purity_b2e2 = bell_measurement_stab(qc, 3, 10)
    
    # Plotting and calulating final result to A1 and F1 qubits (using Bell measurement)
    #plot_histogram(probabilities_a1f1)
    #plt.title("After applying the Encoding circuit this happens to A1 and F1 qubits (proof by doing Bell measurement)", fontsize=16)
    #plt.show()
    #print(f"Most likely Bell state for entangled A1, F1 qubits: {state_a1f1}\n")
    #print(f"Purity of the Bell state of entangled A1, F1 qubits: {purity_a1f1:.4f}\n")
    
    # Plotting and calulating final result to A2 and F2 qubits (using Bell measurement)
    #plot_histogram(probabilities_a2f2)
    #plt.title("After applying the Encoding circuit this happens to A2 and F2 qubits (proof by doing Bell measurement)", fontsize=16)
    #plt.show()
    #print(f"Most likely Bell state for entangled A2, F2 qubits: {state_a2f2}\n")
    #print(f"Purity of the Bell state of entangled A2, F2 qubits: {purity_a2f2:.4f}\n")

    # Plotting and calulating final result to B1 and E1 qubits (using Bell measurement)
    #plot_histogram(probabilities_b1e1)
    #plt.title("After applying the Encoding circuit this happens to B1 and E1 qubits (proof by doing Bell measurement)", fontsize=16)
    #plt.show()
    #print(f"Most likely Bell state for entangled B1, E1 qubits: {state_b1e1}\n")
    #print(f"Purity of the Bell state of entangled B1, E1 qubits: {purity_b1e1:.4f}\n")
    
    # Plotting and calulating final result to B2 and F2 qubits (using Bell measurement)
    #plot_histogram(probabilities_b2e2)
    #plt.title("After applying the Encoding circuit this happens to B2 and E2 qubits (proof by doing Bell measurement)", fontsize=16)
    #plt.show()
    #print(f"Most likely Bell state for entangled B2, E2 qubits: {state_b2e2}\n")
    #print(f"Purity of the Bell state of entangled B2, E2 qubits: {purity_b2e2:.4f}\n")