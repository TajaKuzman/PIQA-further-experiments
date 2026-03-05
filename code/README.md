# Experiments with further LLM evaluations on the Global-PIQA datasets

Code:
1. First, run the experiments where the model needs to choose between the two pairs of a premise and a hypothesis (premise + hypothesis 1; same premise + hypothesis 2) - chosing a more probable option. See code in [`code/1-classification-experiments.ipynb`](code/1-classification-experiments.ipynb)
2. Then, the experiments are extended by instructing the model to first translate the two pairs in English and then decide between them. See code in [`code/2-classification+translation-experiments.ipynb`](code/2-classification+translation-experiments.ipynb)

The outputs of the models are saved into the [`submissions`](./submissions) directory.
To evaluate them, run the code `eval.py`: `python eval.py "submissions" > eval.log` Then save them to the `old-submissions` directory. 

The results of the evaluated models are saved to the [`results`](./results) directory.

Result analysis is done in code [`code/3-result_analysis.ipynb`](code/3-result_analysis.ipynb).
