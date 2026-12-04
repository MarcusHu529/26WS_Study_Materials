## 1. Multivariate data
*Multivariate data* means a dataset contains multiple attributes (variables) describing each observation.
The assignment uses a car dataset containing approximately 390 car models and 13 attributes.
*Examples:*

|Attribute|Meaning|Data type|
|---|---|---|
|Name|Car model|Categorical / identifier|
|Type|Sedan, SUV, etc.|Categorical|
|AWD|All-wheel drive indicator|Binary|
|RWD|Rear-wheel drive indicator|Binary|
|Retail Price|Retail price|Numerical|
|Dealer Cost|Dealer cost|Numerical|
|Engine Size|Engine displacement|Numerical|
|Horsepower|Engine power|Numerical|
|Cyl|Number of cylinders|Numerical|
|City Miles Per Gallon|Fuel efficiency|Numerical|
*Core problem*: How can we visualize multiple attributes simultaneously without presenting a large table of numbers?
A scatterplot solves part of this problem by using different visual variables to represent different attributes.
## 2. Visual variables and visual encoding
Visual encoding means representing data attributes through visual properties.
The assignment's scatterplot uses four visual variables:

| Visual variable | Data attribute | Purpose                  |
| --------------- | -------------- | ------------------------ |
| X-position      | Retail Price   | Horizontal position      |
| Y-position      | Horsepower     | Vertical position        |
| Size            | Dealer Cost    | Represents magnitude     |
| Color           | Type           | Distinguishes categories |
Each circle represents one car.
For example, a car with:
- Retail Price = 30,000
- Horsepower = 200
- Dealer Cost = 25,000
- Type = Sedan
is represented by a point positioned according to its price and horsepower, with its size determined by dealer cost and color determined by its type.
### Why use different visual variables?
Different visual variables communicate different kinds of information:
- **Position:** Effective for comparing numerical values.
- **Size:** Represents quantitative magnitude.
- **Color:** Distinguishes categories.
The main idea is to encode multiple attributes simultaneously without displaying the entire dataset as a table.
## 3. Scatterplots
### Main Principle
A scatterplot represents the relationship between two numerical attributes.
- The x-axis represents one attribute.
- The y-axis represents another attribute.
- Each point represents one observation.
For example:
- X-axis: Retail Price
- Y-axis: Horsepower
- Each point: One car.
### What can we discover?
Scatterplots help identify:

|Pattern|Interpretation|
|---|---|
|Positive correlation|As one attribute increases, the other tends to increase|
|Negative correlation|As one attribute increases, the other tends to decrease|
|No clear correlation|No obvious relationship|
|Clusters|Groups of observations with similar characteristics|
|Outliers|Observations that differ substantially from the general pattern|
## 4. Scatterplot matrix
### Main Principle
A scatterplot matrix is a collection of scatterplots organized into a two-dimensional grid.
Each individual scatterplot compares two attributes:
- One attribute on the x-axis.
- Another attribute on the y-axis.
The matrix allows us to examine relationships between multiple pairs of attributes simultaneously.
  ![[Pasted image 20261205000424.png|379]]
  For example, consider three car attributes:
1. Retail Price
2. Horsepower
3. Engine Size
The matrix compares:
- Retail Price vs. Horsepower
- Retail Price vs. Engine Size
- Horsepower vs. Engine Size
Each point represents one car.
### Matrix Organization 
Rows and columns represent attributes.
Each off-diagonal cell contains a scatterplot comparing the corresponding pair.

|              | Retail Price    | Horsepower   | Engine Size     |
| ------------ | --------------- | ------------ | --------------- |
| Retail Price | Diagonal        | Price vs HP  | Price vs Engine |
| Horsepower   | HP vs Price     | Diagonal     | HP vs Engine    |
| Engine Size  | Engine vs Price | Engine vs HP | Diagonal        |
##### Symmetry
A scatterplot matrix is symmetric.
For example:
- Retail Price vs. Horsepower
- Horsepower vs. Retail Price
Both show the same relationship, but the x- and y-axes are exchanged.
##### Diagonal cells
The diagonal commonly displays the distribution of each individual attribute, for example through histograms.
The off-diagonal cells show pairwise relationships.
### Number of scatterplots
This is an important mathematical concept.
For \(n\) attributes, the number of unique pairwise scatterplots is:
$$\boxed{\frac{n(n-1)}{2}}$$
##### Derivation
The first attribute can be paired with n-1 other attributes.
The second can be paired with n-2 remaining attributes.
Continue until the last attribute:
$$(n-1)+(n-2)+\cdots+1$$
Using the arithmetic series formula:
$$S=\frac{n(n-1)}{2}$$
#### Important distinction: Unique plots vs. total cells
| Quantity              | Formula            | Meaning                       |
| --------------------- | ------------------ | ----------------------------- |
| Unique pairwise plots | $\frac{n(n-1)}{2}$ | Each pair counted once        |
| Off-diagonal cells    | $n(n-1)$           | Includes mirrored comparisons |
| Total matrix cells    | $n^2$              | Includes diagonal cells       |
**Recognition cue:** If a question asks for the number of unique scatterplots, use $n(n-1)/2$, not $n^2$
## 5. Advantages and disadvantages of scatterplot matrics
### Advantages
1. *Multiple* *comparisons*: Allows us to compare many pairs of attributes simultaneously.
2. *Correlation detection*: Helps identify positive and negative relationships.
3. *Pattern detection*: Helps reveal clusters and outliers.
4. *Overview*: Provides a broad overview of relationships within a dataset.
### Disadvantages
1. *Quadratic growth*: The number of plots increases quadratically with the number of attributes.
2. *Limited space*: Individual plots become smaller as the number of attributes increases.
3. *Visual complexity*: A large matrix becomes difficult to interpret.
4. *Redundancy*: The upper and lower triangles contain mirrored comparisons.

**Why does it become difficult with many attributes?**
The number of unique comparisons is:
$$\frac{n(n-1)}{2}$$

This grows approximately proportionally to $n^2$.
As the number of attributes increases, the visualization requires more space and becomes harder to interpret.
## 6. Essential knowledge summary
| Concept              | What to remember                                           |
| -------------------- | ---------------------------------------------------------- |
| Multivariate data    | Multiple attributes describe each observation              |
| Visual encoding      | Maps attributes to visual properties                       |
| Position             | Represents numerical values                                |
| Size                 | Represents quantitative magnitude                          |
| Color                | Distinguishes categories                                   |
| Scatterplot          | Shows the relationship between two numerical attributes    |
| Positive correlation | Both attributes tend to increase together                  |
| Negative correlation | One tends to increase as the other decreases               |
| Cluster              | Group of similar observations                              |
| Outlier              | Observation that differs from the general pattern          |
| Scatterplot matrix   | Grid of pairwise scatterplots                              |
| Symmetry             | A–B and B–A show the same relationship with exchanged axes |
| Unique scatterplots  | $n(n-1)/2$                                                 |
| Total matrix cells   | $n^2$                                                      |
