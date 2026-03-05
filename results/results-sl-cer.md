## sl-cer

| Model                           | Test Dataset   | Setup              |   Accuracy |   Speed (s) |
|:--------------------------------|:---------------|:-------------------|-----------:|------------:|
| google/gemini-2.5-pro           | sl-cer         | transl_to_class    |       0.95 |   1174.25   |
| google/gemini-2.5-pro           | sl-cer         | reasoning(initial) |       0.95 |      0      |
| google/gemini-3-flash-preview   | sl-cer         | transl_to_class    |       0.93 |    165.495  |
| google/gemini-3-flash-preview   | sl-cer         | reasoning(initial) |       0.92 |      0      |
| gpt-5-2025-08-07                | sl-cer         | transl_to_class    |       0.92 |   3074.74   |
| google/gemini-2.5-pro           | sl-cer         | classification     |       0.88 |   1106.43   |
| gpt-5-2025-08-07                | sl-cer         | reasoning(initial) |       0.88 |      0      |
| google/gemini-3-flash-preview   | sl-cer         | classification     |       0.86 |    882.278  |
| gpt-5-2025-08-07                | sl-cer         | classification     |       0.83 |   1675.38   |
| google/gemini-2.5-flash-prompt2 | sl-cer         | transl_to_class    |       0.8  |     79.2333 |
| google/gemini-2.5-flash-prompt2 | sl-cer         | transl_to_class    |       0.8  |     79.2333 |
| google/gemini-2.5-flash         | sl-cer         | transl_to_class    |       0.79 |     84.9092 |
| gpt-4o-2024-08-06               | sl-cer         | reasoning(initial) |       0.78 |      0      |
| google/gemini-2.5-flash         | sl-cer         | reasoning(initial) |       0.77 |      0      |
| google/gemini-2.5-flash         | sl-cer         | classification     |       0.75 |     49.5573 |
| gpt-4o-2024-08-06               | sl-cer         | classification     |       0.68 |     81.1605 |
| gpt-4o-2024-08-06               | sl-cer         | transl_to_class    |       0.67 |    187.393  |
| gpt-3.5-turbo-0125              | sl-cer         | classification     |       0.55 |     70.1465 |
| gpt-3.5-turbo-0125              | sl-cer         | reasoning(initial) |       0.5  |      0      |
| gpt-3.5-turbo-0125              | sl-cer         | transl_to_class    |       0.5  |    110.52   |