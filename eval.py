import os
import pandas as pd
import json
from sklearn.metrics import f1_score
from sklearn.metrics import accuracy_score
import argparse
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

if __name__ == '__main__':
	parser = argparse.ArgumentParser()
	parser.add_argument("submission", help="Absolute path to the folder with submission files in JSON format")
	args = parser.parse_args()

submission_folder = args.submission

def testing_accuracy(true, pred):
    """
    This function takes the list of true labels and list of predictions and evaluates the model based on comparing them.
    It calculates accuracy.
    
    Args:
    - y_true: list of true labels
    - y_pred: list of predicted labels

    The function returns a dictionary with accuracy.
    """
    y_true = true
    y_pred = pred

    # Calculate the scores
    accuracy = accuracy_score(y_true, y_pred)
    
    return {"Accuracy": accuracy}

#Calculate the scores
def testing(true, pred, labels):
    """
    This function takes the list of true labels and list of predictions and evaluates the model based on comparing them.
    It calculates micro and macro F1 scores.
    
    Args:
    - y_true: list of true labels
    - y_pred: list of predicted labels

    The function returns a dictionary with micro and macro F1.
    """
    y_true = true
    y_pred = pred
    LABELS = labels

    # Calculate the scores
    macro = f1_score(y_true, y_pred, labels=LABELS, average="macro")
    micro = f1_score(y_true, y_pred, labels=LABELS,  average="micro")
    accuracy = accuracy_score(y_true, y_pred)
    #print(f"Macro f1: {macro:0.3}, Micro f1: {micro:0.3}")
    
    return {"Accuracy": accuracy, "Micro F1": micro, "Macro F1": macro}

def add_predictions_to_dataset(lang, results):
    """The function takes the dataset name and dataset dictionary and returns test dataset with predictions.
    Args:
    - lang: should be 'en', 'mk', 'sl-cer', 'hr-ckm'
    """
    # Load the dataset
    if lang == "sl (from sl-cer)":
        test_df = pd.read_csv(f"datasets/CLASSLA-PIQA-sl-cer-with-translations.tsv", sep="\t")
    else:
        test_df = pd.read_csv(f"datasets/CLASSLA-PIQA-{lang}-with-translations.tsv", sep="\t")

    # Extract predictions
    y_pred = results["predictions"][0]["predictions"]
    test_df["y_pred"] = y_pred

    return test_df

# Open the jsonl file with all results
with open("results/results.json", "r") as result_file:
    results_list = json.load(result_file)

# Get paths to all the submission files
submission_files = os.listdir(submission_folder)

# Evaluate all submissions in the submissions directory
for submission_file in submission_files:
    # Use only files that start with "submission"
    if "submission-" in submission_file:
        # Open the submission to be evaluated
        with open("{}/{}".format(submission_folder,submission_file), "r") as sub_file:
            results = json.load(sub_file)

            # Get information on the dataset and the model
            model = results["system"]

            dataset_name = results["predictions"][0]["test"]
            try:
                speed = results["inference_time"]
            except:
                speed = 0
            setup = submission_file.split("-")[-1].split(".")[0]
            test_df = add_predictions_to_dataset(dataset_name, results)

            # Calculate overall results
            y_true = test_df["label"].to_list()
            y_pred = test_df["y_pred"].to_list()

            current_scores = testing_accuracy(y_true, y_pred)

            # Calculate results for each language
            language_results_dict = {}

            language_results_dict[dataset_name] = {"Accuracy": float(current_scores["Accuracy"])}

            current_res_dict = {"Model": model, "Test Dataset": dataset_name, "Setup": setup, "Accuracy": current_scores["Accuracy"], "Speed (s)": speed,"Language-Specific Scores": language_results_dict}

            # Add the results to all results
            results_list.append(current_res_dict)

            with open("results/results.json", "w") as new_result_file:
                json.dump(results_list, new_result_file, indent = 2)

    else:
        print("Error: the following file `{}` is either not a submission file or is incorrectly named - see the `README.md` on how to prepare submission files.")

print("All evaluations completed. The results are added to the `results/results.json` file.")


# Create a dataframe from all results

result_df = pd.DataFrame(results_list)

# For each dataset, create a table with results

def results_table(result_df, dataset):
    dataset_df = result_df[result_df["Test Dataset"] == dataset]

    # Sort values based on highest scores
    dataset_df = dataset_df.sort_values(by="Accuracy", ascending=False)

    # Round scores to 3 decimal places
    dataset_df["Accuracy"] = dataset_df["Accuracy"].round(3)
    dataset_df.drop(columns=["Language-Specific Scores"], inplace=True)

    print(dataset_df.to_markdown(index=False))

    return dataset_df


for lang in ['sl-cer']:#['piqa-en', 'piqa-mk', 'piqa-bg', 'piqa-sl', 'piqa-sr_cyrl', 'piqa-hr', 'piqa-sr_latn', 'piqa-bs', 'piqa-sl-cer', 'piqa-hr-ckm']:
    print("New benchmark scores:\n")

    current_df = results_table(result_df, lang)
    
    print("\n------------------------------------------\n")

    # Save the table in markdown
    with open("results/results-{}.md".format(lang), "w") as result_file:
        result_file.write("## {}\n\n".format(lang))
        result_file.write(current_df.to_markdown(index=False))



# Analyze language-specific results

results= json.load(open("results/results.json", "r"))

tests = ['en', 'mk', 'bg', 'sl', 'sr_cyrl', 'hr', 'sr_latn', 'bs', 'sl-cer', 'hr-ckm', 'sl (from sl-cer)']

lang_map = {
    "English": "en",
    "Croatian": "hr",
    "Serbian (latin)": "sr_latn",
    "Serbian (cyrillic)": "sr_cyrl",
    "Slovenian": "sl",
    "Bosnian": "bs",
    "Bulgarian": "bg",
    "Chakavian Dialect": "hr-ckm",
    "Macedonian": "mk",
    "Cerkno Dialect": "sl-cer",
    "Slovenian (from sl-cer)": "sl (from sl-cer)"
}

results_piqa = []


rename_dict = {
    "gpt-4o-2024-08-06": "GPT-4o",
    "gpt-3.5-turbo-0125": "GPT-3.5-Turbo",
    "gpt-4o-mini-2024-07-18": "GPT-4o-mini",
    "gemma3:27b": "Gemma 3",
    "gemma2:27b": "Gemma 2",
    "llama3.3:latest": "LLaMA 3.3",
    "deepseek-r1:14b": "DeepSeek-R1-Distill",
    "dummy-most_frequent": "Dummy (Frequent)",
    "X-GENRE classifier": "Fine-Tuned XLM-R",
    "SVC": "Support Vector Machine",
    "COMPLEMENTNB": "Naive Bayes Classifier",
    "XLM-R-ParlaSent": "Fine-Tuned BERT-Like Model",
    "gpt-5-mini-2025-08-07": "GPT-5-mini",
    "gpt-5": "GPT-5",
    "gpt-5-2025-08-07": "GPT-5",
    "gpt-5-nano-2025-08-07": "GPT-5-Nano",
    "llama4:scout": "LLaMA 4 Scout",
    "qwen3:32b": "Qwen 3",
    'google/gemini-2.5-flash-lite': "Gemini 2.5 Flash Lite",
    'google/gemini-2.5-flash': "Gemini 2.5 Flash",
    'google/gemini-2.5-pro': "Gemini 2.5 Pro",
    "google/gemini-3-flash-preview": "Gemini 3 Flash Preview",
    'mistralai/mistral-medium-3.1': "Mistral Medium 3.1",
    'mistralai/mistral-small-3.2-24b-instruct': "Mistral Small 3.2",
    'cohere/command-a': "Command A",
    "anthropic/claude-haiku-4.5": "Claude Haiku 4.5",
	"GaMS-27B-quantized": "GaMS-27B-Instruct (quantized)",
	"GaMS-27B": "GaMS-27B-Instruct",
    # Add more if needed
}

for x in results:
    cur_result = {}
    model = x["Model"]
    setup = x["Setup"]
    if "prompt" in model:
         split = model.split("-prompt")
         model_name = split[0]
         prompt_name = split[1]
         cur_result["Model"] = rename_dict[model_name]+"-"+ prompt_name + "-" + setup
    else:
        cur_result["Model"] = rename_dict[model]+"-"+setup
    for lang in ["English", "Croatian", "Serbian (latin)", "Serbian (cyrillic)", "Slovenian", "Bosnian", "Bulgarian", "Macedonian", "Chakavian Dialect", "Cerkno Dialect", "Slovenian (from sl-cer)"]:
        lang_code = lang_map[lang]
        if lang_code in x['Language-Specific Scores']:
            cur_result[f"{lang} (accuracy)"] = x['Language-Specific Scores'][lang_code]["Accuracy"]
    results_piqa.append(cur_result)

temp_results_df = pd.DataFrame(results_piqa)

merged_results = []

temp_results = temp_results_df.to_dict(orient="records")

for model in list(temp_results_df.Model.unique()):
	model_dict = {}
	model_dict["Model"] = model
	for x in temp_results:
		if x["Model"] == model:
			for lang in ["English", "Croatian", "Serbian (latin)", "Serbian (cyrillic)", "Slovenian", "Bosnian", "Bulgarian", "Macedonian", "Chakavian Dialect", "Cerkno Dialect", "Slovenian (from sl-cer)"]:
				try:
					if x[f"{lang} (accuracy)"] >= 0:
						model_dict[f"{lang}"] = x[f"{lang} (accuracy)"]
				except:
						continue
	merged_results.append(model_dict)

results_df_lang = pd.DataFrame(merged_results)

results_df_lang.to_json("results/results_lang.json", orient="records", lines=True)

