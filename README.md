# Further Experiments on PIQA

## Overview

This repository contains experiments on the PIQA commonsense reasoning benchmark using a Slovenian Cerkno dialect version of the dataset. The focus is on analyzing the interaction between translation and classification in LLMs to identifying the role of spurious correlations in model performance.

Goals:
- Analyze how translation and task formulation affect reasoning and classification performance

Research question:
- the delta on classification will be smaller than on translation (proof of spurious correlations used in classification)


### Dataset

- PIQA dataset adapted to the Slovenian Cerkno dialect (initial dataset is `dataset/CLASSLA-PIQA-sl-cer-with-translations.tsv`)
- All experiments are conducted on this dialectal variant
- English is used as the target language for translation-based experiments

### Tasks

The experiments include the following tasks to be performed by an LLM in a zero-shot learning setup:
- Translation of each PIQA instance into English
- Binary classification task: choose the correct answer between option A and option B

- Comparison of different setups (inputted to the LLMs through prompts):
  - Classification only
  - 2-step task: Translation → Classification

Reference experiment - baseline for comparison with dialectal results:
- Identical experimental setup applied to a standard (non-dialectal) version of the dataset


### Evaluation

- Classification evaluation using standard accuracy-based metrics

- Translation evaluation using an LLM-as-a-judge: similarity scoring between gold translations and model predictions with the LLM-as-a-judge approach, using Likert-scale ratings (most likely 1–5)


### Follow-up Experiments

- Input formulation analysis:
  - Single-option setup (only one candidate provided), the model has to state whether the sentence makes sense or not

## Results

![](piqa-results-heatmap.png)
![](model_performance_comparison_sl-cer.png)
![](model_performance_comparison_sl-cer-translated-to-slovenian.png)

| Model                         | Test Dataset     | Setup           |   Accuracy |   Speed (s) |   COMET_system_score |   google/gemini-2.5-flash_score |   gpt-4o-2024-08-06_score |
|:------------------------------|:-----------------|:----------------|-----------:|------------:|---------------------:|--------------------------------:|--------------------------:|
| google/gemini-2.5-pro         | sl-cer           | transl_to_class |       0.95 |     1174.25 |                 0.68 |                            0.24 |                      0.26 |
| google/gemini-3-flash-preview | sl-cer           | transl_to_class |       0.93 |      165.49 |                 0.7  |                            0.45 |                      0.39 |
| gpt-5-2025-08-07              | sl-cer           | transl_to_class |       0.92 |     3074.74 |                 0.68 |                            0.25 |                      0.26 |
| google/gemini-2.5-flash       | sl-cer           | transl_to_class |       0.79 |       84.91 |                 0.62 |                            0.24 |                      0.19 |
| gpt-4o-2024-08-06             | sl-cer           | transl_to_class |       0.67 |      187.39 |                 0.63 |                            0.26 |                      0.17 |
| gpt-3.5-turbo-0125            | sl-cer           | transl_to_class |       0.5  |      110.52 |                 0.46 |                            0.05 |                      0.04 |
| google/gemini-2.5-pro         | sl (from sl-cer) | transl_to_class |       1    |     1489.49 |                 0.86 |                            0.54 |                      0.38 |
| gpt-5-2025-08-07              | sl (from sl-cer) | transl_to_class |       1    |     1158.14 |                 0.86 |                            0.49 |                      0.38 |
| google/gemini-3-flash-preview | sl (from sl-cer) | transl_to_class |       1    |      149.01 |                 0.86 |                            0.5  |                      0.44 |
| gpt-4o-2024-08-06             | sl (from sl-cer) | transl_to_class |       0.98 |      154.39 |                 0.86 |                            0.49 |                      0.47 |
| google/gemini-2.5-flash       | sl (from sl-cer) | transl_to_class |       0.98 |      200.42 |                 0.85 |                            0.52 |                      0.41 |
| gpt-3.5-turbo-0125            | sl (from sl-cer) | transl_to_class |       0.76 |      109.56 |                 0.83 |                            0.49 |                      0.38 |

## Implementation Details

Use the conda environment `emma_main`

We access the Gemini models through the [OpenRouter](https://openrouter.ai/) platform which provides a single API to access various closed-source models, including those from Google, Anthropic, Claude etc. We access the GPT models through the OpenAI API.

We evaluate the following models:
- [`google/gemini-2.5-flash`](https://openrouter.ai/google/gemini-2.5-flash)
- [`google/gemini-3-flash-preview`](https://openrouter.ai/google/gemini-3-flash-preview)
- [`google/gemini-2.5-pro`](https://openrouter.ai/google/gemini-2.5-pro)
- GPT-4o ("gpt-4o-2024-08-06"),
- GPT-3.5-Turbo ("gpt-3.5-turbo-0125"),
- GPT-5 ("gpt-5-2025-08-07")
