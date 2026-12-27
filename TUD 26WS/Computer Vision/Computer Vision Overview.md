# Computer Vision 1

Winter Term 2026/2027 · TUD

## Course information

- **Lecturer:** Bjoern Andres
- **Teaching assistant:** David Stein
- **Language:** English (course and examination)
- **Format:** Lectures, exercise group sessions, self-study, and a final examination
- **Registration:** [OPAL](https://bildungsportal.sachsen.de/opal/auth/RepositoryEntry/56313610253/CourseNode/1695004202565594005). Additional registration rules may depend on the study program.

## Schedule

| Activity                  | Time                  | Location                                                                         |
| ------------------------- | --------------------- | -------------------------------------------------------------------------------- |
| Lecture                   | Monday, 11:10–12:40   | [FOE/244](https://navigator.tu-dresden.de/raum/123103.5450) from 2 November 2026 |
| Exercise group — option 1 | Tuesday, 13:00–14:30  | [SCH/A251](https://navigator.tu-dresden.de/raum/145803.0990)                     |
| Exercise group — option 2 | Thursday, 13:00–14:30 | [HSZ/0002/E](https://navigator.tu-dresden.de/raum/1361-1.0400)                   |

The exercise groups are alternatives. Lectures through 26 October 2026 were held in [HSZ/AUDI/H](https://navigator.tu-dresden.de/raum/136101.0400).

## How this course folder works

- **Lectures:** Numbered syllabus topics. Keep each topic's notes and lecture materials together. Numbers indicate syllabus order, not teaching weeks.
- **Exercises:** One numbered folder per exercise sheet, containing its PDF, supplied code, and any solutions you write.
- **Exam Preparation:** Revision summaries, practice questions, and exam information when available.
- **Resources:** Supplementary material used across several topics.

Existing note titles are preserved. Future topic folders are prepared but empty; an empty folder does not indicate study progress. Shared screenshots remain in the vault's Screenshots folder.

## Lectures and syllabus

### 00 — Introduction

- Local slides: [[CV Introduction.pdf]]
- [Introduction slides — online](https://mlcv.cs.tu-dresden.de/courses/26-winter/cv1/00-introduction-no-videos.pdf)

### 01 — Linear and Integer Optimization

- Linear and integer optimization for computer vision
- Notes: [[Linear Programming]]
- Local slides: [[linear-programming-1.pdf|Part 1]] · [[linear-programming-2.pdf|Part 2]]

### 02 — Operators on Digital Images

- Digital images
- Point operators
- Linear operators, including convolution
- Non-linear operators, including edge and corner detection
- Notes: [[Digital Images]] · [[Operators]]
- Local material: [[CV operators.pdf|Lecture slides]]

### 03 — Machine Learning for Computer Vision

- Notes: [[ML for CV Notes]] · [[Attention and Transformers — Computer Vision]]
- Local slides: [[CV Logistic regression.pdf|Logistic regression]] · [[CV Deep Learning.pdf|Deep learning for computer vision]] · [[CV Attention and transformers.pdf|Attention and transformers]]
- Attention and transformers for computer vision

### 04 — Classification of Digital Images

- Classification of digital images and image patches
- Supervised learning problems and inference problems
- Local slides: [[CV Classification of digital images.pdf]]
- Notes: [[Classification of Digital Images Notes]]

### 05 — Segmentation of Digital Images

- Image segmentation
- Semantic segmentation
- Local slides: [[CV Segmentation of digital images.pdf]]
- Notes: [[Segmentation of Digital Images Notes]]

### 06 — Object Recognition

- Single object recognition
- Multiple object recognition
- Local slides: [[object-recognition.pdf|Object recognition]] · [[single-object-recognition-algorithms.pdf|Single object recognition algorithms]]
- Notes: [[Object Recognition Notes]]

### 07 — Object Tracking

- Single object tracking
- Multiple object tracking
- Local slides: [[object-tracking.pdf|Object tracking]]

### 08 — Embedding of Digital Images

- Principal component analysis
- Auto-encoders
- Variational auto-encoders

## Exercises

| Exercise | Topic                                      | Sheet                                                            | Supplied code                                                         | Notes / Solutions                                                                        |
| -------- | ------------------------------------------ | ---------------------------------------------------------------- | --------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| 01       | Point operators and histogram equalization | [[Point Operators and Histogram Equalization - Exercise 01.pdf]] | [[Point Operators and Histogram Equalization - Exercise 01 Code.zip]] | [[Point Operators Exercise Notes]]                                                       |
| 02       | Convolution and image filters              | [[Convolution and Image Filters - Exercise 02.pdf]]              | [[CV_Ex_2_code.zip]]                                                  | [[CV_Ex_2_solution.pdf|Solution]] · [[CV 02 — C++ & OpenCV Programming Notes]]           |
| 03       | Bilateral filters and Harris corner detection | [[CV_Ex_3.pdf]]                                               | [[CV_Ex_3_code.zip]]                                                  | [[Bilateral Filters and Harris Corner Detection Exercise Notes]]                         |
| 04       | Logistic regression                        | [[CV_Ex_4.pdf]]                                                  | [[CV_Ex_4_code.zip]]                                                  | [[CV Logistic Regression Exercise]]                                                      |
| 05       | Deep learning                              | [[CV_Ex_5.pdf]]                                                  | —                                                                     | [[Deep Learning Exercise Solutions]]                                                     |
| 06       | Smooth pixel classification                | [[CV_Ex_6.pdf]]                                                  | —                                                                     | —                                                                                        |
| 07       | Image decomposition                        | [[CV_Ex_7.pdf]]                                                  | —                                                                     | —                                                                                        |
| 08       | Single object recognition                  | [[CV_Ex_8.pdf]]                                                  | —                                                                     | —                                                                                        |

Exercise 1 is dated 26–30 October 2026 and Exercise 2 is dated 2–6 November 2026. These are the ranges printed on the sheets, not confirmed submission cutoffs. Exercise 1 uses C++ and OpenCV; its archive includes a CMake project, starter code, and two input images.

## Self-study and open questions

Open questions are recorded at the top of [[Operators]]; [[Linear Programming]] contains explanations and worked examples. Keep questions with their relevant topic and mark them resolved as you study.

## Final examination

- Examination language: English
- Date, format, duration, permitted materials, and eligibility requirements: not specified in the supplied syllabus

## Source

Course information and topic order are based on the syllabus supplied by you on 1 November 2026. Local slide links above reflect the available files. Online links are retained as references; local and online versions have not been compared.

Local materials and links updated on 22 December 2026. File availability does not indicate study or submission completion. Existing administrative information is retained; online schedules and OPAL deadlines were not rechecked in this update. Progress is tracked in [[To-do list]].
