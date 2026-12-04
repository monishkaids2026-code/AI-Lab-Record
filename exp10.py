import pandas as pd
from google.colab import files

# Upload the input CSV file
uploaded = files.upload()

# Use the uploaded filename if available, defaulting to the expected CSV name
filename = next(iter(uploaded)) if uploaded else "experiment_10_prompt_evaluation.csv"
df = pd.read_csv(filename)


def evaluate_prompt(prompt):
    if pd.isna(prompt):
        text = ""
    else:
        text = str(prompt).lower()

    features = {
        "Role": any(word in text for word in ["act as", "you are"]),
        "Context": any(
            word in text for word in ["student", "manager", "college", "project", "report"]
        ),
        "Clear task": any(
            word in text for word in ["explain", "draft", "review", "summarize", "compare"]
        ),
        "Constraints": any(
            word in text for word in ["words", "bullet", "under", "three", "five"]
        ),
        "Output format": any(
            word in text for word in ["table", "subject", "bullet points", "example"]
        ),
    }
    return sum(features.values()), features


print("----- PROMPT DESIGN AND EVALUATION -----")
for _, row in df.iterrows():
    weak_score, _ = evaluate_prompt(row["Weak_Prompt"])
    improved_score, features = evaluate_prompt(row["Improved_Prompt"])

    print(f"\nPrompt ID: {row['Prompt_ID']} | Task: {row['Task']}")
    print(f"Weak prompt score    : {weak_score}/5")
    print(f"Improved prompt score: {improved_score}/5")

    satisfied = [k for k, v in features.items() if v]
    print("Satisfied features   :", ", ".join(satisfied) if satisfied else "None")
    print("Evaluation           :", "Improved" if improved_score > weak_score else "Needs review")

df["Weak_Score"] = df["Weak_Prompt"].apply(lambda x: evaluate_prompt(x)[0])
df["Improved_Score"] = df["Improved_Prompt"].apply(lambda x: evaluate_prompt(x)[0])

print("\n----- OVERALL SUMMARY -----")
print("Average weak prompt score    :", round(df["Weak_Score"].mean(), 2))
print("Average improved prompt score:", round(df["Improved_Score"].mean(), 2))
print(
    "\nEvaluation completed. This is a rule-based prompt-quality checklist, not an LLM evaluation."
)
