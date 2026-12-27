# blackbody-wien

Estimate the wavelength of peak blackbody emission with Wien’s displacement law.

## Python API

```python
from blackbody_wien import solve
peak_wavelength_m = solve(temperature_kelvin)
```

Temperature is in kelvin; the returned peak wavelength is in metres. The optional `b` argument overrides the displacement constant in m·K.

```python
from blackbody_wien import solve
peak_nm = solve(5800) * 1e9
print(round(peak_nm))  # approximately 500 nm
```

This is the ideal blackbody peak estimate and does not model a real material’s emissivity. Temperature and the constant must be positive.

## Tests

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```
