# Machine Learning 1

Winter Term 2026/2027 · TUD

## Course information

- **Lecturer:** Bjoern Andres
- **Teaching assistants:** Emil Powierski, Lucas Fabian Naumann
- **Language:** English (course and examination)
- **Format:** Lectures, exercise group sessions, self-study, and a final examination
- **Registration:** [OPAL](https://bildungsportal.sachsen.de/opal/auth/RepositoryEntry/56370987016/CourseNode/1695695300139997010). Additional registration rules may depend on the study program.

## Schedule

| Activity | Time | Location |
| --- | --- | --- |
| Lecture | Friday, 09:20–10:50 | [TRE/PHYS/E, Zellescher Weg 16](https://navigator.tu-dresden.de/raum/217102.0530) |
| Exercise group — option 1 | Tuesday, 16:40–18:10 | [POT/0081/H](https://navigator.tu-dresden.de/raum/325501.0090) |
| Exercise group — option 2 | Thursday, 14:50–16:40 | [BAR/SCHÖ/E](https://navigator.tu-dresden.de/raum/141901.0020) |

Exercise sessions start from 20 October 2026. The two exercise groups are alternatives. Times are recorded as supplied in the syllabus.

## How this course folder works

- **Lectures:** Numbered syllabus topics. Keep each topic's notes and lecture materials together. Numbers indicate syllabus order, not teaching weeks; the learning category appears in each relevant folder name.
- **Exercises:** One folder per exercise sheet, containing its PDF, supplied code, and any solutions you write. Use descriptive topics and the original sheet number. The binary decision tree sheet identifies itself as Exercise 3 and is stored in Binary Decision Trees. Exercise 4 is stored in Deciding with linear functions Logistic regression.
- **Exam Preparation:** Revision summaries, practice questions, and exam information when available.
- **Resources:** Supplementary material used across several topics.

Future topic folders are prepared but empty; an empty folder does not indicate study progress. Mathematical foundations are grouped separately, as in the syllabus, and can be studied whenever needed.

## Lectures and syllabus

### 00 — Introduction

- Local slides: [[00-introduction.pdf|Introduction]]
- [Online slides](https://mlcv.cs.tu-dresden.de/courses/26-winter/ml1/00-introduction.pdf)

### Supervised learning

#### 01 — Introduction

- Local slides: [[Supervised Learning Introduction.pdf|Introduction]]
- [Online slides](https://mlcv.cs.tu-dresden.de/courses/26-winter/ml1/01-supervised-learning-introduction.pdf)

#### 02 — Binary Decision Trees

- Hardness
- Local search algorithm
- Notes: [[Binary Decision Trees]]
- Local slides: [[ML Binary Decision Trees.pdf|Binary decision trees]]
- [Online slides](https://mlcv.cs.tu-dresden.de/courses/26-winter/ml1/02-supervised-learning-bdts.pdf)
- Related exercise: [[Exercise 3.pdf]]

#### 03 — Linear Functions

- Logistic regression
- Convexity
- Gradient descent algorithm
- Support vector machines
- Exercise notes: [[ML Exercise 4|Logistic regression exercise notes]]
- Local slides: [[ML Linear Functions.pdf|Linear functions]]
- [Online slides](https://mlcv.cs.tu-dresden.de/courses/26-winter/ml1/03-supervised-learning-linear.pdf)

#### 04 — Deep Learning

- Learning of composite functions
- Artificial neural networks
- Non-convexity
- Forward propagation algorithm and backward propagation algorithm
- Local slides: [[ML Deep Learning.pdf]]
- [Online slides](https://mlcv.cs.tu-dresden.de/courses/26-winter/ml1/04-deep-learning-1.pdf)

#### 05 — Attention and Transformers

- Local slides: [[ML Attention and transformers.pdf|Attention and transformers]]
- Notes: [[Attention and Transformers — Machine Learning]]
- Exercise notes: [[TUD 26WS/Machine Learning/Exercises/06 - Understanding GPT-2/# ML Exercise 6 — Understanding GPT-2|Understanding GPT-2 exercise notes]]

### Unsupervised learning and transductive learning

#### 06 — Introduction

- Local slides: [[ML Unsupervised learning.pdf|Unsupervised learning — introduction]]
- Notes: [[Unsupervised Learning Notes]]

#### 07 — Partitioning

- Partitioning of sets
- Clique partition problem
- Hardness
- Local search algorithms
- LP relaxation, cutting planes
- Partial optimality
- Local slides: [[ML Partitioning.pdf|Partitioning]]
- Notes: [[Partitioning Notes]]

#### 08 — Clustering

- Clustering of graphs
- Multicut problem
- Hardness
- Local search algorithms
- LP relaxation, cutting planes
- Partial optimality
- Local slides: [[slides-clustering.pdf|Clustering]]
- Notes: [[Clustering Notes]]

#### 09 — Ordering

- Linear ordering problem
- Hardness
- Local search algorithms
- LP relaxation, cutting planes
- Partial optimality

#### 10 — Classifying

- Non-binary classification problem

### 11 — Supervised Structured Learning

- Introduction
- Graphical models
- Message passing algorithms
- Local search algorithms
- LP relaxation, cutting planes
- Partial optimality

### 12 — Optimization and Partial Optimality

- Linear and integer optimization for machine learning
- Partial optimality for machine learning
- Local slides: [[lp-01.pdf|Linear optimization — Part 1]] · [[lp-02.pdf|Linear optimization — Part 2]]
- Related notes from Computer Vision: [[Linear Programming]]

## Exercises

| Exercise | Topic | Sheet | Printed due range | Solutions / Notes |
| --- | --- | --- | --- | --- |
| 03 | Binary decision trees | [[Exercise 3.pdf]] | 2–7 November 2026 | [[03-solution.pdf|Solution]] · [[TUD 26WS/Machine Learning/Exercises/03 - Binary Decision Trees/Notes|Exercise 3 notes]] |
| 04 | Logistic regression: derivation, convexity, gradient, and gradient descent | [[Exercise 4.pdf|Logistic regression — Exercise 4]] | 9–14 November 2026 | [[ML Exercise 4]] |
| 05 | Deep learning | [[05.pdf|Exercise 5]] | — | [[ML Exercise 5]] |
| 06 | Understanding GPT-2 | [[06.pdf|Exercise 6]] | — | [[TUD 26WS/Machine Learning/Exercises/06 - Understanding GPT-2/# ML Exercise 6 — Understanding GPT-2]] |
| 07 | Tiny Shakespeare | [[07.pdf|Exercise 7]] | — | — |
| 08 | Partitioning | [[08.pdf|Exercise 8]] | — | — |
| 09 | Partial optimality in the set partition problem | [[09_1.pdf|Exercise 9]] | — | — |

The ranges above are printed as “due” on the sheets. An exact submission cutoff or group-specific deadline is not established here; check OPAL and your exercise group instructions.

Exercise 4 includes a flower-segmentation coding task using logistic regression and gradient descent. Study it alongside [[ML Linear Functions.pdf|Linear functions]] and [[ML Exercise 4|the exercise notes]].

The files [[lp-01.pdf|Linear optimization — Part 1]] and [[lp-02.pdf|Linear optimization — Part 2]] are lecture slides stored in Exercises/01&02 - Linear and Integer Optimization and linked from topic 12 above. Duplicate copies previously stored in Lectures/12 - Optimization and Partial Optimality were intentionally removed.

## Self-study

Use the topic folders for explanations, worked examples, and open questions. Existing notes: [[Binary Decision Trees]], [[Attention and Transformers — Machine Learning]], [[Unsupervised Learning Notes]], [[Partitioning Notes]], [[Clustering Notes]], [[TUD 26WS/Machine Learning/Exercises/03 - Binary Decision Trees/Notes|Exercise 3 notes]], [[ML Exercise 4|Logistic regression exercise notes]], [[ML Exercise 5|Deep learning exercise notes]], [[TUD 26WS/Machine Learning/Exercises/06 - Understanding GPT-2/# ML Exercise 6 — Understanding GPT-2|Understanding GPT-2 exercise notes]], and the shared [[Linear Programming]] note.

## Final examination

- Examination language: English
- Date, format, duration, permitted materials, and eligibility requirements: not specified in the supplied syllabus

## Source

Course information and topic order are based on the syllabus supplied by you on 1 November 2026. Online slide links are references; no additional files have been downloaded or compared with local slide versions.

Local materials and links updated on 22 December 2026. File availability does not indicate study or submission completion. Existing administrative information is retained; online schedules and OPAL deadlines were not rechecked in this update. Progress is tracked in [[To-do list]].
