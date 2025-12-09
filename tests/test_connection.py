from codes.connection_circuit import connection_circuit
from matplotlib import pyplot as plt
from qiskit import transpile
from qiskit_aer import AerSimulator

def test_connection() -> None:
    
    # Connection circuit
    qc = connection_circuit()

    # Plotting circuit
    fig = qc.draw("mpl", initial_state=True)
    ax = fig.gca()
    ax.set_title(r"Con$^{A}_{C\to D}$", fontsize=16)
    fig.savefig("connection_qiskit.png", dpi=300, bbox_inches="tight")
    plt.title(r"Con$^{A}_{C\to D}$", fontsize=16)
    plt.show()

    # Creating AER simulation locally
    aer_sim = AerSimulator(method='statevector')
    tqc = transpile(qc, aer_sim)
    result = aer_sim.run(tqc, shots=100).result()
    sv_init = result.data()["init"]
    sv_fin = result.data()["fin"]

    # Plotting initial statevector
    fig = sv_init.draw("city")
    fig.suptitle("Before applying the Connection circuit", fontsize=16)
    fig.savefig("connection_test_before_qiskit.png", dpi=300, bbox_inches="tight")
    plt.suptitle("Before applying the Connection circuit", fontsize=16)
    plt.show()

    # Plotting final statevector
    fig = sv_fin.draw("city")
    fig.suptitle("After applying the Connection circuit", fontsize=16)
    fig.savefig("connection_test_after_qiskit.png", dpi=300, bbox_inches="tight")
    plt.suptitle("After applying the Connection circuit", fontsize=16)
    plt.show()