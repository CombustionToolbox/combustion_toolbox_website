# Importing packages and classes

In Combustion Toolbox (CT), related classes and functions are grouped into MATLAB packages. For instance, to load the [thermodynamic database](basics_2.md), we may write

```matlab
DB = combustiontoolbox.databases.NasaDatabase();
```

where `combustiontoolbox.databases` denotes the package, {mat:class}`~src.+combustiontoolbox.+databases.@NasaDatabase.NasaDatabase` the class and `DB` the resulting object.

The MATLAB `import` statement allows us to omit the package names in subsequent calls. To illustrate its use, let us initialize a mixture.

```matlab
import combustiontoolbox.databases.NasaDatabase
import combustiontoolbox.core.*

DB = NasaDatabase();
chemicalSystem = ChemicalSystem(DB);
mix = Mixture(chemicalSystem);
```

The first statement imports a single class, `NasaDatabase`, whereas the second imports all the classes and functions defined in the [`core` subpackage](../../documentation/api/core/index.md), as indicated by the asterisk (`*`).

In the present example, we use two classes from `core`. The first, {mat:class}`~src.+combustiontoolbox.+core.@ChemicalSystem.ChemicalSystem`, takes `DB` as input and returns the [chemical system](basics_3.md) `chemicalSystem`. This object is in turn passed to {mat:class}`~src.+combustiontoolbox.+core.@Mixture.Mixture` to initialize `mix`.

It remains to specify the [initial state of the mixture](basics_4.md). For methane and air, for example, we may prescribe the amount of air supplied per mole of methane, together with the initial temperature and pressure.

The asterisk applies only to the specified package. Thus, the plotting functions of CT, such as `plotComposition`, are imported separately.

```matlab
import combustiontoolbox.utils.display.*
```

## Summary

The first two `import` statements are common to the examples below. The third, when present, imports the subpackage containing the solver for the problem under consideration.

`````{tab-set}

````{tab-item} Database and core classes

```matlab
import combustiontoolbox.databases.NasaDatabase
import combustiontoolbox.core.*
```

````

````{tab-item} Equilibrium solver

For chemical equilibrium calculations, we use the {mat:class}`~src.+combustiontoolbox.+equilibrium.@EquilibriumSolver.EquilibriumSolver` class of the CT-EQUIL module.

```matlab
import combustiontoolbox.databases.NasaDatabase
import combustiontoolbox.core.*
import combustiontoolbox.equilibrium.*
```

````

````{tab-item} Shock and detonation solvers

The CT-SD module includes the {mat:class}`~src.+combustiontoolbox.+shockdetonation.@ShockSolver.ShockSolver` and {mat:class}`~src.+combustiontoolbox.+shockdetonation.@DetonationSolver.DetonationSolver` classes for shock and detonation waves, respectively.

```matlab
import combustiontoolbox.databases.NasaDatabase
import combustiontoolbox.core.*
import combustiontoolbox.shockdetonation.*
```

````

````{tab-item} Rocket solver

For rocket performance calculations, we use the {mat:class}`~src.+combustiontoolbox.+rocket.@RocketSolver.RocketSolver` class of the CT-ROCKET module.

```matlab
import combustiontoolbox.databases.NasaDatabase
import combustiontoolbox.core.*
import combustiontoolbox.rocket.*
```

````

````{tab-item} Shock–turbulence solver

For the linear analysis of shock–turbulence interactions, we use the {mat:class}`~src.+combustiontoolbox.+shockturbulence.@ShockTurbulenceSolver.ShockTurbulenceSolver` class of the CT-LIA module.

```matlab
import combustiontoolbox.databases.NasaDatabase
import combustiontoolbox.core.*
import combustiontoolbox.shockturbulence.*
```

````

`````
