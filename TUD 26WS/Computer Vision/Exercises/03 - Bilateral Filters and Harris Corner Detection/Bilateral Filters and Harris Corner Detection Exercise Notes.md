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
Here, t is the absolute intensity difference between two pixels.
- Small $\sigma_c$: distant pixels receive very little weight.
- Large $\sigma_c$: distant pixels retain more influence.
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
