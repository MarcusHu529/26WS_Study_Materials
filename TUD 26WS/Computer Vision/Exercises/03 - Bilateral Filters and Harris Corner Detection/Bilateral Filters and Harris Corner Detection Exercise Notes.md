## Recap on Bilateral Filtering
A bilateral filter considers both *spatial distance* and *color similarity*.
###### Example:
Imagine a pixel on the boundary between a black object and a white background.
- Nearby black pixels should contribute strongly.
- Nearby white pixels should contribute weakly.
- Distant pixels should generally contribute weakly regardless of their color.
This allows bilateral filtering to reduce noise while preserving edges.
###### Formula
For a pixel v, the filtered intensity is: $$I'(v)= \frac{ \displaystyle\sum_{v_i\in N(v)} w(v,v_i)I(v_i) }{ \displaystyle\sum_{v_i\in N(v)} w(v,v_i) }$$
The combined weight is:$$w(v,v_i)=w_s(v,v_i)\cdot w_c(v,v_i)$$

| Symbol   | Meaning                                     |
| -------- | ------------------------------------------- |
| v        | Current pixel being filtered                |
| $v_i$    | One neighboring pixel                       |
| $N(v)$   | Neighborhood around the current pixel       |
| $I(v_i)$ | Original intensity of the neighboring pixel |
| $w_s$    | Spatial weight                              |
| $w_c$    | Color/intensity weight                      |
| $I'(v)$  | New filtered intensity                      |
##### Spatial weight
$$w_s(t)= \frac{1}{\sigma_s\sqrt{2\pi}} e^{-\frac{t^2}{2\sigma_s^2}}$$
Here, t is the spatial difference between two pixels.
- Small $\sigma_s$: distant pixels receive very little weight.
- Large $\sigma_s$: distant pixels retain more influence.
##### Color weight
$$w_c(t)= \frac{1}{\sigma_c\sqrt{2\pi}} e^{-\frac{t^2}{2\sigma_c^2}}$$
Here, t is the absolute intensity difference between two pixels.
- Small $\sigma_c$: even moderate intensity differences are penalized.
- Large $\sigma_c$: pixels with different intensities can still influence each other.
##### Neighborhood $N(v)$
Imagine the current pixel is at coordinate: $v=(x,y)$
A neighboring pixel is: $v_i=(x_i,y_i)$
The standard solution uses Euclidean distance: 
 $d_s(v,v_i)= \sqrt{(x-x_i)^2+(y-y_i)^2}$
 The neighborhood is determined by a distance threshold r:
 $N(v)=\{v_i\mid d_s(v,v_i)<r\}$
 only pixels within distance r of the current pixel are considered.
 
|Component|Purpose|
|---|---|
|Neighborhood|Select nearby pixels|
|Spatial distance|Measure geometric proximity|
|Color difference|Measure intensity similarity|
|Spatial weight|Reduce influence of distant pixels|
|Color weight|Reduce influence of dissimilar pixels|
|Weighted average|Calculate the filtered intensity|
###### Important parameter effects:
- Increasing $\sigma_s$: allows more distant pixels to influence the result.
- Increasing $\sigma_c$: allows pixels with larger intensity differences to contribute more.
- Rational vs Gaussian color weight: changes how strongly large intensity differences are suppressed.
## Recap on Harris corner detection
### 1. Why do we need image derivatives?
Bilateral filtering focuses on reducing noise while preserving edges.
Harris corner detection has a different goal: *identify points where image intensity changes significantly in multiple directions.*
To distinguish these regions, we first calculate image derivatives.
##### 1. Image derivatives
For an image I(x,y):$$I_x=\frac{\partial I}{\partial x}, \qquad I_y=\frac{\partial I}{\partial y}$$Read these as:
- $I_x$: intensity change in the horizontal direction.
- $I_y$: intensity change in the vertical direction.
##### 2. Interpret the derivatives
Suppose a pixel has: $I_x=0, I_y=0$
There is almost no intensity change around that point.
Suppose instead: $I_x=100, I_y=0$
There is a strong horizontal intensity change, but little vertical change.
And: $I_x=100, I_y=100$
There are strong changes in both directions.
These values are illustrative; actual Sobel derivatives depend on the image and filter kernel.
### 2. Structure tensor
It summarizes intensity changes across a local neighborhood.
$$S= \begin{bmatrix} S_{xx} & S_{xy}\\ S_{xy} & S_{yy} \end{bmatrix}$$
The entries are calculated by averaging derivative products over the neighborhood:$$S= \frac{1}{|N|} \sum_{w_i\in N} \begin{bmatrix} I_x(w_i)^2 & I_x(w_i)I_y(w_i)\\ I_x(w_i)I_y(w_i) & I_y(w_i)^2 \end{bmatrix}$$

| Entry    | Meaning                                                |
| -------- | ------------------------------------------------------ |
| $S_{xx}$ | Average squared horizontal derivative                  |
| $S_{yy}$ | Average squared vertical derivative                    |
| $S_{xy}$ | Average product of horizontal and vertical derivatives |
| $S_{yx}$ | Same as $S_{xy}$                                       |
*Why do we square the derivatives?*
Because positive and negative changes should both contribute to the strength of the intensity variation. For example, $10^2=(-10)^2=100$.
*Why do we multiply $I_x I_y$?*
It captures how horizontal and vertical changes vary together.
### 3. Eigenvalues of the structure tensor
The structure tensor summarizes local intensity variation. Its *eigenvalues* tell us how strong that variation is along two principal directions.
- Flat regions: both eigenvalues are small.
- Edges: one eigenvalue is large, the other small.
- Corners: both eigenvalues are large.
##### Importance:
The eigenvalues are useful because they describe variation along the **two principal directions**, which are not necessarily the original x and y axes.
For example, an edge can be diagonal. Looking only at $S_{xx}$ and $S_{yy}$ may not fully describe its orientation. The off-diagonal term $S_{xy}$ captures this relationship.
For a $2\times2$ structure tensor,
$S=\begin{bmatrix}a&b\\b&d\end{bmatrix}$
The eigenvalues are:
$\lambda_{1,2}= \frac{a+d\pm\sqrt{(a-d)^2+4b^2}}{2}$
### 4. Harris corner response
$$R=\det(S)-\kappa\operatorname{trace}(S)^2$$
Where:
- $\det(S)=S_{xx}S_{yy}-S_{xy}^2$
- $\operatorname{trace}(S)=S_{xx}+S_{yy}$
- $\kappa$ is a small empirical constant

For a $2\times2$ structure tensor, the two eigenvalues are $\lambda_1$ and $\lambda_2$.
There are two important relationships:
*1. Determinant = product of eigenvalues*
$$\det(S)=\lambda_1\lambda_2$$
Why does this matter?
- If either eigenvalue is close to zero, the product is small.
- If both eigenvalues are large, the product is large.
Therefore, the determinant helps distinguish corners from edges.
*2. Trace = sum of eigenvalues*
$$\operatorname{trace}(S)=\lambda_1+\lambda_2$$
The trace measures the total intensity variation across both principal directions.
##### Connect this to Harris response
The Harris response combines these two quantities:
- Large determinant: potentially a corner.
- Large trace: strong overall variation.
- The subtraction term helps distinguish corners from edges.
- Negative R: typically an edge.
- Positive, large R: typically a corner.
- R near zero: typically a flat region or weak structure.

## Implementation notes for Exercise 3
### 1. Bilateral-filter implementation pattern
For each output pixel, keep the original centre pixel fixed while accumulating a weighted average over its neighborhood.

1. Create `cv::Point2i current(col, row)` - OpenCV points use `(x, y)`, so `x` is the column and `y` is the row.
2. Obtain `neighbors` using the supplied neighborhood function.
3. For every neighbor, compute the spatial distance, colour/intensity distance, spatial weight, colour weight, and their product.
4. Accumulate both the weighted intensity and the sum of weights.
5. Divide only when the sum of weights is non-zero; then convert safely to the output pixel type.

$$
w_i=w_s(d_s(v,v_i))\,w_c(d_c(I(v),I(v_i))), \qquad
I'(v)=\frac{\sum_i w_i I(v_i)}{\sum_i w_i}
$$

**Practical OpenCV habits**

- Use `uint8_t` / `uchar` for an 8-bit grayscale image (`CV_8U`).
- Use `float` (`CV_32F`) for weights, accumulated sums, filter responses, structure-tensor entries, and corner scores.
- Convert only at the display/output boundary. Clamp a calculated 8-bit output value to $[0,255]$ before casting.
- `cv::Mat::at<T>(row, col)` is type-sensitive: the template type must match the matrix type.
- Clear a reused `std::vector<cv::Point2i>` before finding the next pixel's neighborhood.

### 2. Gaussian filter versus iterative bilateral filtering
- A **Gaussian filter** weights only spatial distance. Repeating it reduces noise, but also increasingly blurs edges.
- A **bilateral filter** weights both distance and intensity similarity. Repeating it can reduce noise while preserving strong edges better because pixels across an edge receive a low colour weight.
- Repeated bilateral filtering can make uniform regions look piecewise constant or "cartoon-like"; it is also more computationally expensive because every pixel examines a neighborhood and computes two weights.

When comparing results, inspect both noise reduction **and** whether object boundaries remain sharp. Do not judge from brightness alone.

### 3. Harris implementation checklist
1. Calculate $I_x$ and $I_y$ with `cv::Sobel()`.
2. For each pixel, average the derivative-product matrix over its neighborhood to form $S$.
3. Calculate the minimum eigenvalue, or the Harris response $R$.
4. Normalize only after the complete response image has been calculated; normalization inside the pixel loop is both wrong and slow.
5. Apply non-maximum suppression (NMS) to keep only local peaks.

#### Non-maximum suppression
NMS does **not** calculate a new corner score. It removes a response if a neighbor has a larger response.

- Read comparisons from the original response image.
- Write suppressed pixels to a separate output image. Otherwise, an earlier suppression can affect a later comparison.
- With the condition `neighbor_value > current_value`, equal-valued neighboring maxima both remain. This is acceptable for this exercise.
- NMS alone does not threshold corner candidates. A threshold would be an additional test such as $R(v)>T$.

### 4. Matched-filter corner detection
Harris is general-purpose: it looks for large intensity variation in two directions. A **matched filter** instead encodes the expected local appearance of a particular corner and searches for the largest response.

For the exercise image, construct a $50\times50$ signed filter:

- Set the whole filter to $-1$ (`CV_16S` is needed because the filter has negative values).
- Set one $35\times35$ region to $+1$.
- Use four placements of this positive region to represent the four corner orientations.
- Apply it using `cv::filter2D(img, response, CV_32F, corner_filter)`.
- Use `cv::minMaxLoc(response, ..., &max_loc)` on the **unnormalized** response to find the strongest match. Normalization is only for display.

`cv::Range(start, end)` includes `start` and excludes `end`. In `corner_filter(range_x, range_y)`, the first range selects rows and the second selects columns.

The response location needs correcting because the filter is centred differently from its positive region:

$$
\text{offset}=\left\lfloor\frac{\text{filter size}}{2}\right\rfloor-\text{filter middle}
$$

For `filter_size = 50` and `filter_middle = 35`, the offset is $-10$. Apply the appropriate signs for each corner orientation before drawing with `cv::circle()` and connecting the four points with `cv::line()`.

### 5. Common mistakes to catch before submitting
- Forgetting to call the Harris or matched-filter function from `main()`.
- Loading only a grayscale image when the detections must be drawn on a colour image.
- Forgetting to verify that input images loaded successfully.
- Using an unsigned filter type for a filter containing $-1$ values.
- Finding `max_loc` in a normalized display image instead of the original floating-point response.
- Mixing up `(row, col)` matrix access with `(x, y)` point coordinates.
- Calling `imshow()` or `normalize()` inside a per-pixel loop.
- Describing NMS as thresholding when no threshold has been implemented.
- Using `std::chrono` for trackbar cooldowns without including `<chrono>`.

### Exam revision checklist
- [ ] Explain why a bilateral filter preserves edges better than a Gaussian filter.
- [ ] State how $\sigma_s$, $\sigma_c$, and neighborhood radius change the result.
- [ ] Build and interpret a structure tensor.
- [ ] Classify flat region, edge, and corner from the two eigenvalues.
- [ ] Explain the meaning of $R=\det(S)-\kappa\operatorname{trace}(S)^2$.
- [ ] Explain why NMS uses a separate output image.
- [ ] Contrast Harris detection with a matched-filter detector.
- [ ] Explain why a signed filter and coordinate correction are needed in the matched-filter task.
