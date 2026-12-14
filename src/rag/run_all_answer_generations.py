import subprocess
import sys

RUNS = []

# k sweep
for embed in ["medcpt", "hu"]:
    for k in [1, 3, 5]:
        RUNS.append(["--llm", "hu", "--embed", embed, "--top_k", str(k)])

RUNS += [
    # Standard RAG
    ["--llm", "hu", "--embed", "medcpt", "--top_k", "10"],
    ["--llm", "hu", "--embed", "hu", "--top_k", "10"],
    ["--llm", "qwen2.5", "--embed", "medcpt", "--top_k", "10"],
    ["--llm", "qwen2.5", "--embed", "hu", "--top_k", "10"],
    ["--llm", "llama3.1", "--embed", "medcpt", "--top_k", "10"],
    ["--llm", "llama3.1", "--embed", "hu", "--top_k", "10"],

    # tuple RAG
    ["--llm", "hu", "--embed", "medcpt", "--top_k", "10", "--tuples_k", "50"],
    ["--llm", "hu", "--embed", "hu", "--top_k", "10", "--tuples_k", "50"],
    ["--llm", "qwen2.5", "--embed", "medcpt", "--top_k", "10", "--tuples_k", "50"],
    ["--llm", "llama3.1", "--embed", "medcpt", "--top_k", "10", "--tuples_k", "50"],

    # gating
    ["--llm", "hu", "--embed", "medcpt", "--top_k", "10", "--tuples_k", "50", "--gate"],
    ["--llm", "hu", "--embed", "hu", "--top_k", "10", "--tuples_k", "50", "--gate"],
    ["--llm", "qwen2.5", "--embed", "medcpt", "--top_k", "10", "--tuples_k", "50", "--gate"],
    ["--llm", "llama3.1", "--embed", "medcpt", "--top_k", "10", "--tuples_k", "50", "--gate"],

    # tuples only (no chunks)
    ["--llm", "hu", "--embed", "medcpt", "--context", "tuples", "--tuples_k", "50"],
    ["--llm", "hu", "--embed", "hu", "--context", "tuples", "--tuples_k", "50"],
    ["--llm", "hu", "--embed", "medcpt", "--context", "tuples", "--tuples_k", "50", "--gate"],
    ["--llm", "hu", "--embed", "hu", "--context", "tuples", "--tuples_k", "50", "--gate"],

    # oracle runs
    ["--llm", "hu", "--embed", "oracle", "--top_k", "100"],
    ["--llm", "hu", "--embed", "oracle", "--top_k", "100", "--tuples_k", "310"],
    ["--llm", "hu", "--embed", "oracle", "--top_k", "100", "--tuples_k", "310", "--gate"],
    ["--llm", "qwen2.5", "--embed", "oracle", "--top_k", "100"],
    ["--llm", "qwen2.5", "--embed", "oracle", "--top_k", "100", "--tuples_k", "310"],
    ["--llm", "qwen2.5", "--embed", "oracle", "--top_k", "100", "--tuples_k", "310", "--gate"],
    ["--llm", "llama3.1", "--embed", "oracle", "--top_k", "100"],
    ["--llm", "llama3.1", "--embed", "oracle", "--top_k", "100", "--tuples_k", "310"],
    ["--llm", "llama3.1", "--embed", "oracle", "--top_k", "100", "--tuples_k", "310", "--gate"],

    # no retrieval: zero-shot CoT and direct
    ["--llm", "hu", "--context", "zeroshot_cot"],
    ["--llm", "hu", "--context", "zeroshot_direct"],
    ["--llm", "qwen2.5", "--context", "zeroshot_cot"],
    ["--llm", "qwen2.5", "--context", "zeroshot_direct"],
    ["--llm", "llama3.1", "--context", "zeroshot_cot"],
    ["--llm", "llama3.1", "--context", "zeroshot_direct"],

    # GPT-5.2: paid API
    ["--llm", "gpt5.2", "--context", "zeroshot_cot"],
    ["--llm", "gpt5.2", "--context", "zeroshot_direct"],
    ["--llm", "gpt5.2", "--embed", "medcpt", "--top_k", "10"],
    ["--llm", "gpt5.2", "--embed", "medcpt", "--top_k", "10", "--tuples_k", "50"],
    ["--llm", "gpt5.2", "--embed", "medcpt", "--top_k", "10", "--tuples_k", "50", "--gate"],
    ["--llm", "gpt5.2", "--embed", "oracle", "--top_k", "100"],
    ["--llm", "gpt5.2", "--embed", "oracle", "--top_k", "100", "--tuples_k", "310"],
    ["--llm", "gpt5.2", "--embed", "oracle", "--top_k", "100", "--tuples_k", "310", "--gate"],

    # matched context: Standard RAG with about as many tokens as Tuple-RAG
    ["--llm", "hu", "--embed", "medcpt", "--top_k", "16"],
]

# repeats 2-5 of the three main HU-LLM3 + MedCPT setups;
# files get _rep<N>, eval_rag_combined.py skips them, src/analysis/repeat_stats.py summarises them
for rep in range(2, 6):
    for extra in [[], ["--tuples_k", "50"], ["--tuples_k", "50", "--gate"]]:
        RUNS.append(["--llm", "hu", "--embed", "medcpt", "--top_k", "10"] + extra + ["--rep", str(rep)])

for run in RUNS:
    subprocess.run([sys.executable, "src/rag/generate_answers.py"] + run)