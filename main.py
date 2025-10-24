from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit import transpile

# 1量子ビット、1古典ビットの回路
qc = QuantumCircuit(1, 1)
qc.h(0)       # アダマールゲートで重ね合わせ状態を作成
qc.measure(0, 0)
qc.draw('mpl')

simulator = AerSimulator()

# シミュレーター用に最適化
compiled_circuit = transpile(qc, simulator)

# 実行
job = simulator.run(compiled_circuit, shots=1000)
result = job.result()

# 結果を取得
counts = result.get_counts()
print(counts)
