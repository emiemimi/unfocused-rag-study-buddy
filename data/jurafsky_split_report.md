# Jurafsky Chapter Split Report

## Detected Chapters

| # | Title | Start line | End line | Words | Characters |
|---:|---|---:|---:|---:|---:|
| 1 | Introduction | 318 | 325 | 37 | 208 |
| 2 | Words and Tokens | 326 | 1936 | 16749 | 98394 |
| 3 | N-gram Language Models | 1936 | 3086 | 11502 | 67074 |
| 4 | Logistic Regression and Text Classification | 3086 | 4938 | 16075 | 89290 |
| 5 | Embeddings | 4938 | 6176 | 11622 | 70652 |
| 6 | Neural Networks | 6176 | 7551 | 11340 | 62582 |
| 7 | Large Language Models | 7551 | 8884 | 12186 | 77053 |
| 8 | Transformers | 8884 | 10393 | 12033 | 70174 |
| 9 | Masked Language Models | 10393 | 11389 | 8836 | 53677 |
| 10 | Post-training: Instruction Tuning, Alignment, and Test-Time Compute | 11390 | 12266 | 7398 | 47102 |
| 11 | Information Retrieval and Retrieval-Augmented Generation | 12266 | 13255 | 8871 | 52421 |
| 12 | Machine Translation | 13255 | 14700 | 12386 | 83939 |
| 13 | RNNs and LSTMs | 14700 | 15946 | 10694 | 67143 |
| 14 | Phonetics and Speech Feature Extraction | 15946 | 17248 | 12878 | 76487 |
| 15 | Automatic Speech Recognition | 17249 | 18714 | 12057 | 72649 |
| 16 | Text-to-Speech | 18714 | 19645 | 9330 | 55016 |
| 17 | Sequence Labeling for Parts of Speech and Named Entities | 19681 | 21016 | 11728 | 70027 |
| 18 | Context-Free Grammars and Constituency Parsing | 21016 | 22152 | 9650 | 55423 |
| 19 | Dependency Parsing | 22152 | 23282 | 9696 | 59887 |
| 20 | Information Extraction: Relations, Events, and Time | 23282 | 24475 | 11366 | 71819 |
| 21 | Semantic Role Labeling | 24475 | 25374 | 8740 | 54971 |
| 22 | Lexicons for Sentiment, Affect, and Connotation | 25374 | 26935 | 10729 | 65114 |
| 23 | Coreference Resolution and Entity Linking | 26935 | 28305 | 14497 | 90806 |
| 24 | Discourse Coherence | 28305 | 29624 | 13334 | 82152 |
| 25 | Conversation and its Structure | 29624 | 29969 | 3423 | 20689 |

## Validation Notes

- Detected exactly 25 body chapter markers, numbered 1 through 25.
- Chapter 2 title validated as `Words and Tokens`.
- Chapter 3 title validated as `N-gram Language Models`.
- Chapter 25 title validated as `Conversation and its Structure`.
- Chapter 25 was clipped before the first `Bibliography` marker after the chapter start.
- Chapter 16 was clipped before the `V olume II` inter-volume introduction so that the volume intro is not assigned to a chapter.
- No `Subject Index` content is included in the JSON chapter text.
- Removed 51 NUL bytes/control artifacts before splitting.
- Removed page/header artifacts: 285 chapter running headers, 244 section running headers, 17 all-caps running headers, and 277 standalone page-number lines.
- Repaired common line wrapping by dehyphenating alphabetic line breaks and joining wrapped prose lines heuristically.

## Suspicious Issues

- Chapter 1 is unusually short (37 words). In `jurafsky.txt`, the source jumps from the chapter 1 title/epigraph directly to the chapter 2 heading, so the chapter 1 body appears absent from the extracted text.
- Several actual body chapter titles differ from the short table-of-contents labels, for example chapter 4 (`Logistic Regression and Text Classification`) and chapter 11 (`Information Retrieval and Retrieval-Augmented Generation`). The JSON uses the title shown in the body heading.
- The PDF extraction has many inline running headers and occasional words joined around margin terms; the split removes common header patterns but does not attempt full OCR-level prose reconstruction.
