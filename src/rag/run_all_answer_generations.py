import subprocess
import sys

RUNS = []

for embed in ["medcpt", "hu"]:
    for k in [1, 3, 5, 10]:
        RUNS.append(["--llm", "hu", "--embed", embed, "--top_k", str(k)])
    for gate in [[], ["--gate"]]:
        RUNS.append(["--llm", "hu", "--embed", embed, "--top_k", "10", "--tuples_k", "50"] + gate)
        RUNS.append(["--llm", "hu", "--embed", embed, "--context", "tuples", "--tuples_k", "50"] + gate)

RUNS += [
    ["--llm", "hu", "--embed", "medcpt", "--top_k", "16"],
    ["--llm", "hu", "--embed", "oracle", "--top_k", "100"],
    ["--llm", "hu", "--embed", "oracle", "--top_k", "100", "--tuples_k", "300"],
    ["--llm", "hu", "--embed", "oracle", "--top_k", "100", "--tuples_k", "300", "--gate"],
    ["--llm", "qwen2.5", "--embed", "medcpt", "--top_k", "10"],
    ["--llm", "qwen2.5", "--embed", "hu", "--top_k", "10"],
    ["--llm", "qwen2.5", "--embed", "medcpt", "--top_k", "10", "--tuples_k", "50"],
    ["--llm", "qwen2.5", "--embed", "medcpt", "--top_k", "10", "--tuples_k", "50", "--gate"],
    ["--llm", "llama3.1", "--embed", "medcpt", "--top_k", "10"],
    ["--llm", "llama3.1", "--embed", "hu", "--top_k", "10"],
]

for run in RUNS:
    subprocess.run([sys.executable, "src/rag/generate_answers.py"] + run)