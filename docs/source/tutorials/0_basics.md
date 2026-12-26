# Basics

In this section, we will cover the basic functionalities of the Combustion Toolbox (CT). To illustrate their use, we first outline the main steps involved in a typical calculation.

1. Load the thermodynamic database.
2. Define the chemical system, i.e., the set of species that may be present during the thermochemical transformation.
3. Specify the initial state of the mixture in terms of its composition and two independent state functions, e.g., temperature and pressure.
4. Select the appropriate solver and problem type.
5. Specify any additional parameters required for the calculation, such as the upstream velocity in a shock wave problem.
6. Solve the problem.
7. Plot and interpret the results.

We begin by describing how to import the CT packages and classes in MATLAB. We then cover the first three steps and discuss the choice of a caloric gas model. The remaining steps are illustrated in the subsequent tutorials.

```{toctree}
    :caption: Contents
    :maxdepth: 1
    :titlesonly:

basics/basics_1
basics/basics_2
basics/basics_3
basics/basics_4
basics/basics_5
```
