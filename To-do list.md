Add tasks with `- [ ] Task`. 
### Computer Vision 
- [x] Operators on digital images
- [x] Linear programming Slides
- [x] Machine learning for computer science
	- [x] Logistic regression
	- [x] Deep Learning
	- [x] Attention and transformers 
- [x] Classification of digital images
- [x] Segmentation of digital images
- [x] Object Recognition
- [x] Algorithm for Single Object Recognition
- [ ] Object Tracking
- [x] Exercise 1
- [x] Exercise 2
- [x] Exercise 3
- [x] Exercise 4
- [x] Exercise 5
- [x] Exercise 6
- [ ] Exercise 7
- [ ] Exercise 8
- [ ] 20h Project
### Machine Learning
- [x] Supervised learning
	- [x] Introduction
	- [x] Binary decision trees
	- [x] Linear functions
	- [x] Composite functions (deep learning)
	- [x] Attention and transformers
- [x] Unsupervised learning and transductive learning
	- [x] Introduction
	- [x] Partitioning (of sets)
	- [x] Clustering
- [x] Exercise 3
- [x] Exercise 4
- [x] Exercise 5
- [x] Exercise 6
- [ ] Exercise 7
- [ ] Exercise 8
- [ ] Exercise 9
- [ ] 20h Project
### Advanced Problem Solving and Search
- [x] Review traditional search
- [x] Local Search
- [x] Tabu Search
- [x] EA
- [ ] ASP
- [ ] CSP
- [x] Tutorial 1
- [x] Tutorial 2
- [x] Tutorial 3 Tabu Search
- [x] Tutorial 4 EA
- [ ] Tutorial 5 ASP I
- [ ] Tutorial 6 ASP II
- [ ] Tutorial 7 ASP III
- [ ] Tutorial 8 CSP
### Distributed Systems
- [x] Foundations
- [x] Distributed System Architectures
- [x] Communication
- [x] Distributed Transactions
- [x] Resource Discovery
- [x] Seminar Practice Quiz - Foundations
- [ ] Seminar Practice Quiz - Distributed System Architectures (Not available currently)
- [ ] Seminar Practice Quiz - Communication

### Data Visualization
- [x] Perception
- [x] Visual variables
- [ ] Multivariate Data Visualization
- [ ] Visualizing Relations
- [ ] Presentation and Interaction
- [ ] Introduction to Scientific Visualization
- [x] Exercise 1 Dear Data
- [x] Exercise 2 Multivariate
- [ ] Exercise 3 Networks
- [ ] Exercise 4 Visualizing Elevation Data
### German
- [ ] 10 mins Everyday
### Review
- [ ] CV Exercise 3 Harris and match filter code
- [ ] CV Exercise 4
- [ ] DS Seminar 1
- [ ] ASPS: Tutorial 3 Tabu Search
- [ ] CV Exercise 6
### Study Plan (30 Dec – 8 Jan)

| Day         | Task 1                                       | Task 2                                    |
| ----------- | -------------------------------------------- | ----------------------------------------- |
| Wed, 30 Dec | CV: Exercise 7                               |                                           |
| Thu, 31 Dec | ML: Exercise 7                               | CV: Exercise 8                            |
| Fri, 1 Jan  | ML: Exercise 8                               | ML: Exercise 9                            |
| Sat, 2 Jan  | CV: Object Tracking                          | APSS: ASP                                 |
| Sun, 3 Jan  | APSS: Tutorial 5 ASP I                       | APSS: Tutorial 6 ASP II                   |
| Mon, 4 Jan  | APSS: Tutorial 7 ASP III                     | APSS: CSP                                 |
| Tue, 5 Jan  | APSS: Tutorial 8 CSP                         | DS: Seminar Practice Quiz - Communication |
| Wed, 6 Jan  | DV: Visualizing Relations                    | DV: Exercise 3 Networks                   |
| Thu, 7 Jan  | DV: Introduction to Scientific Visualization | DV: Exercise 4 Visualizing Elevation Data |
| Fri, 8 Jan  | DV: Multivariate Data Visualization          | DV: Presentation and Interaction          |

### LEGO MOC Model — Week 1 (RFC-001)

| Day   | Task                                                                                                                                                                      | Branch / PR                                 | Gate / Done Criteria                                | Status |
| ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------- | --------------------------------------------------- | ------ |
| Day 1 | Draft & approve `RFC-001` (30-part catalog, 12 colors, voxel + stud/antistud masks, atomic doors/windows, compact DSL, min-corner to LDraw LDU/Y-down & rotation spec)    | `docs/rfcs/RFC-001-core-geometry-dsl.md`    | RFC explicitly Approved before coding               | Done   |
| Day 1 | Init repo scaffold, `pyproject.toml`, `ruff` + `pytest` CI, PR/RFC templates & isolated review prompt                                                                     | `PR #0` `chore/repo-ci-scaffold` (~150 LoC) | CI green + isolated Review (P0/P1 = 0)              | Done   |
| Day 2 | Implement `lego/catalog.py` + unit tests (30 basic parts, 12 colors, LDraw IDs, voxel & stud masks, atomic door/window expansion)                                         | `PR #1` `feat/part-catalog` (~250 LoC)      | CI green + isolated Review (P0/P1 = 0)              | ☐      |
| Day 3 | Implement `lego/dsl.py` + unit tests (`<part> <color> <rot> <y> <x> <z>` parse/serialize, min-corner check, `y → x → z` sort, negative tests)                             | `PR #2` `feat/compact-dsl` (~200 LoC)       | CI green + isolated Review (P0/P1 = 0)              | ☐      |
| Day 4 | Implement `lego/validator.py` + unit tests (`O(1)` voxel collision, stud bonding blocking `tile`/`slope` stacking, cantilever limit, ground connectivity + failure cases) | `PR #3` `feat/online-validator` (~300 LoC)  | CI green + isolated Review (P0/P1 = 0)              | ☐      |
| Day 5 | Implement `lego/export_ldr.py` + unit tests (min-corner to LDU/Y-down, rotation verification, atomic door/window expansion, `0 STEP`, BrickLink `.xml` + CSV BOM)         | `PR #4` `feat/ldr-export` (~250 LoC)        | CI green + isolated Review (P0/P1 = 0)              | ☐      |
| Day 5 | Hand-write 3 sample micro-building DSLs (door, window, `tile`, `slope`, rotations), export `.ldr`/BOM, and inspect in BrickLink Studio                                    | Included in `PR #4` / Week 1 sign-off       | Zero clipping, zero floating bricks, 100% BOM match | ☐      |
