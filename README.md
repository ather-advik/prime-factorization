# prime-factorization

Return the prime factorization of a positive integer as prime/exponent pairs.

## Python API

```python
from prime_factorization import solve
factors = solve(n)
```

The result is a list of `(prime, exponent)` tuples in ascending prime order. For `n = 1`, the list is empty. The implementation uses trial division, so runtime grows with the size of the input.

```python
from prime_factorization import solve
print(solve(360))  # [(2, 3), (3, 2), (5, 1)]
```

`n` must be a positive integer.

## Tests

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```
