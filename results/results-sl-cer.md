## sl-cer

| Model                           | Test Dataset   | Setup              |   Accuracy |   Speed (s) |
|:--------------------------------|:---------------|:-------------------|-----------:|------------:|
| google/gemini-2.5-pro           | sl-cer         | reasoning(initial) |       0.95 |      0      |
| google/gemini-3-flash-preview   | sl-cer         | reasoning(initial) |       0.92 |      0      |
| google/gemini-2.5-pro           | sl-cer         | classification     |       0.88 |   1106.43   |
| google/gemini-3-flash-preview   | sl-cer         | classification     |       0.86 |    882.278  |
| google/gemini-2.5-flash-prompt2 | sl-cer         | transl_to_class    |       0.8  |     79.2333 |
| google/gemini-2.5-flash-prompt2 | sl-cer         | transl_to_class    |       0.8  |     79.2333 |
| google/gemini-2.5-flash         | sl-cer         | transl_to_class    |       0.79 |     84.9092 |
| google/gemini-2.5-flash         | sl-cer         | reasoning(initial) |       0.77 |      0      |
| google/gemini-2.5-flash         | sl-cer         | classification     |       0.75 |     49.5573 |