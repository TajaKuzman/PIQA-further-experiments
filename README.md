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
