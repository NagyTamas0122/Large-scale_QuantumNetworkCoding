from codes.general_encoding import general_encoding
from codes.helper import list_qubit_registers, bell_measurement_stab, find_letter
from matplotlib import pyplot as plt
from qiskit.visualization import plot_histogram

def test_general_encoding(N: int, M: int) -> None:
    
    # General encoding circuit
    qc = general_encoding(N, M)
    
    # Listing quantum registers for debug purposes
    #list_qubit_registers(qc)

    # Plotting circuit
    fig = qc.draw("mpl", initial_state=True, fold=-1)
    ax = fig.gca()
    ax.set_title(f"Encoding (N={N}, M={M}) circuit without additional registers", fontsize=30)
    fig.savefig(f"encoding_{N}_{M}.png", dpi=300, bbox_inches="tight")
    plt.title(f"Encoding (N={N}, M={M}) circuit without additional registers", fontsize=16)
    plt.show()

    # Finding the first occurrence of main letters (quantum registers)
    a = find_letter('A', N, M)
    f = find_letter('F', N, M)
    b = find_letter('B', N, M)
    e = find_letter('E', N, M)
    idx = 1 # Index for plotting
    OP_NUM = (int)(M // 2) # Number of operations
    
    if OP_NUM == 1:
        # Running the general encoding circuit and doing Bell measurement (checking all versions of A and F qubits)
        probabilities_af, state_af, purity_af = bell_measurement_stab(qc, a, f)
        
        # Plotting and calulating final result to all versions of A and F qubits (using Bell measurement)
        fig = plot_histogram(probabilities_af)
        ax = fig.gca()
        ax.set_xlabel("Bell states", fontsize=16)
        ax.set_title(f"After applying the Encoding circuit this happens to A and F qubits (proof by doing Bell measurement)", fontsize=10)
        fig.savefig(f"encoding_{N}_{M}_bell_test_after_af_qiskit.png", dpi=300, bbox_inches="tight")
        plt.title(f"After applying the Encoding circuit this happens to A and F qubits (proof by doing Bell measurement)", fontsize=16)
        plt.show()
        print(f"Most likely Bell state for entangled A, F qubits: {state_af}\n")
        print(f"Purity of the Bell state of entangled A, F qubits: {purity_af:.4f}\n")

        # Running the general encoding circuit and doing Bell measurement (checking all versions of B and E qubits)
        probabilities_be, state_be, purity_be = bell_measurement_stab(qc, b, e)
        
        # Plotting and calulating final result to all versions of B and E qubits (using Bell measurement)
        fig = plot_histogram(probabilities_be)
        ax = fig.gca()
        ax.set_xlabel("Bell states", fontsize=16)
        ax.set_title(f"After applying the Encoding circuit this happens to B and E qubits (proof by doing Bell measurement)", fontsize=10)
        fig.savefig(f"encoding_{N}_{M}_bell_test_after_be_qiskit.png", dpi=300, bbox_inches="tight")
        plt.title(f"After applying the Encoding circuit this happens to B and E qubits (proof by doing Bell measurement)", fontsize=16)
        plt.show()
        print(f"Most likely Bell state for entangled B, E qubits: {state_be}\n")
        print(f"Purity of the Bell state of entangled B, E qubits: {purity_be:.4f}\n")
    else:
        for x in range(OP_NUM):
            # Running the general encoding circuit and doing Bell measurement (checking all versions of A and F qubits)
            probabilities_af, state_af, purity_af = bell_measurement_stab(qc, a, f)
        
            # Plotting and calulating final result to all versions of A and F qubits (using Bell measurement)
            fig = plot_histogram(probabilities_af)
            ax = fig.gca()
            ax.set_xlabel("Bell states", fontsize=16)
            ax.set_title(f"After applying the Encoding circuit this happens to A{idx} and F{idx} qubits (proof by doing Bell measurement)", fontsize=10)
            fig.savefig(f"encoding_{N}_{M}_bell_test_after_a{idx}f{idx}_qiskit.png", dpi=300, bbox_inches="tight")
            plt.title(f"After applying the Encoding circuit this happens to A{idx} and F{idx} qubits (proof by doing Bell measurement)", fontsize=16)
            plt.show()
            print(f"Most likely Bell state for entangled A{idx}, F{idx} qubits: {state_af}\n")
            print(f"Purity of the Bell state of entangled A{idx}, F{idx} qubits: {purity_af:.4f}\n")
        
            # Stepping
            a += 2
            f += 2
            idx += 1
    
        idx = 1 # Reset index for reuse
    
        for x in range((int)(M / 2)):
            # Running the general encoding circuit and doing Bell measurement (checking all versions of B and E qubits)
            probabilities_be, state_be, purity_be = bell_measurement_stab(qc, b, e)
        
            # Plotting and calulating final result to all versions of B and E qubits (using Bell measurement)
            fig = plot_histogram(probabilities_be)
            ax = fig.gca()
            ax.set_xlabel("Bell states", fontsize=16)
            ax.set_title(f"After applying the Encoding circuit this happens to B{idx} and E{idx} qubits (proof by doing Bell measurement)", fontsize=10)
            fig.savefig(f"encoding_{N}_{M}_bell_test_after_b{idx}e{idx}_qiskit.png", dpi=300, bbox_inches="tight")
            plt.title(f"After applying the Encoding circuit this happens to B{idx} and E{idx} qubits (proof by doing Bell measurement)", fontsize=16)
            plt.show()
            print(f"Most likely Bell state for entangled B{idx}, E{idx} qubits: {state_be}\n")
            print(f"Purity of the Bell state of entangled B{idx}, E{idx} qubits: {purity_be:.4f}\n")
        
            # Stepping
            b += 2
            e += 2
            idx += 1