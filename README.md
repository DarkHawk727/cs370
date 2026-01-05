# CS 370

A collection of implementations of concepts discussed in [CS 370: Numerical Computation](https://cs.uwaterloo.ca/current/courses/course_descriptions/cDescr/CS370). I tried to code as much of it in pure Python, but if I required extra functionality, I used `numpy`.

## Table of Contents

1. Floating Point Number Systems
   1. `floating_point.py`: A class to represent floating point of different bases and varying precisions.
2. Interpolation
   1. `b_spline.py`: Computes the B-spline of data points.
   2. `bezier_curve.py`: Computes the Bezier curve of data points.
   3. `cubic_spline.py`: Computes the Cubic spline of data points.
   4. `lagrange_polynomial.py`: Computes the Lagrange polynomial of data points.
   5. `vandermonde_polynomial.py`: Computes the Vandermonde polynomial of data.
3. Planar Parametric Curves
4. Differential Equations
   1. `convert_to_first_order.py`: Converts higher-order ODE to first-order.
   2. `forward_euler.py`: Solves an IVP using the Forward Euler method.
   3. `modified_euler.py`: Solves an IVP using the Modified Euler method.
   4. `runge_kutta.py`: Solves an IVP using the Midpoint Runge-Kutta, RK4, and RK45 methods.
   5. `trapezoidal.py`: Solves an IVP using the Trapezoidal method with fixed-point iteration.
5. Discrete Fourier Transform
6. Numerical Linear Algebra
7. Google Page Rank
   1. `page_rank.py`
