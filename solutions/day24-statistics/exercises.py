import numpy as np
import statistics
import time


def one():
    print("1 · why statistics/NumPy at all")
    ages = [22, 30, 25, 31, 26]
    print(f"  statistics (stdlib): mean {statistics.mean(ages)}, median {statistics.median(ages)}  -> fine for a list, no arrays, no matrix algebra")
    arr = np.array(ages)
    print(f"  numpy:               mean {arr.mean()}, median {np.median(arr)}  plus vectorized math + n-d arrays")
    big_list = np.random.rand(1_000_000).tolist()
    big = np.array(big_list)
    t0 = time.perf_counter()
    big.sum()
    t1 = time.perf_counter()
    total = 0.0
    for x in big_list:
        total += x
    t2 = time.perf_counter()
    print(f"  summing 1,000,000 values: numpy in {(t1 - t0) * 1000:.2f} ms vs a plain loop in {(t2 - t1) * 1000:.2f} ms")
    print()


def two():
    print("2 · creating arrays")
    ints = np.array([1, 2, 3, 4])
    floats = np.array([1.5, 2.5, 3.5])
    bools = np.array([True, False, True])
    from_tuple = np.array((10, 20, 30))
    grid = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    print(f"  np.array([1,2,3,4])  -> {ints}   dtype {ints.dtype}")
    print(f"  np.array([1.5,...])  -> {floats}   dtype {floats.dtype}")
    print(f"  np.array([True,...]) -> {bools} dtype {bools.dtype}")
    print(f"  np.array((10,20,30)) (from a tuple) -> {from_tuple}")
    print(f"  nested lists -> 2D array shaped {grid.shape}:\n{grid}")
    print(f"  np.zeros((2,2)).tolist() -> {np.zeros((2, 2)).tolist()}")
    print()


def three():
    print("3 · inspecting an array")
    grid = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
    print(f"  array:\n{grid}")
    print(f"  .shape  = {grid.shape}   -> the three questions: rows/cols")
    print(f"  .size   = {grid.size}")
    print(f"  .dtype  = {grid.dtype}")
    print(f"  grid.astype(float).dtype = {grid.astype(float).dtype}")
    print(f"  grid.astype(int) cuts a float: np.array([1.9, 2.7]).astype(int) -> {np.array([1.9, 2.7]).astype(int)}")
    print()


def four():
    print("4 · vectorized math: the point of NumPy")
    a = np.array([10, 20, 30, 40])
    b = np.array([1, 2, 3, 4])
    ops = [
        ("a + b", a + b), ("a - b", a - b), ("a * b", a * b), ("a / b", a / b),
        ("a % b", a % b), ("a // b", a // b), ("a ** b", a ** b),
    ]
    for name, result in ops:
        print(f"  {name:<7} -> {result}")
    b += 1
    print(f"  after b += 1 (in place): {b}")
    doubled = [x * 2 for x in [10, 20, 30, 40]]
    print(f"  same elementwise result without arrays: {doubled}  (but now you write a[n] * 2 once, not a loop)")
    print()


def five():
    print("5 · 2D indexing and slicing")
    grid = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
    print(f"  grid:\n{grid}")
    print(f"  grid[1, 2]        -> {grid[1, 2]}            (row 1, col 2; a nested list would need grid[1][2])")
    print(f"  grid[0]           -> {grid[0]}          (whole row 0)")
    print(f"  grid[:, 1]        -> {grid[:, 1]}          (whole column 1)")
    print(f"  grid[0:2, 1:3]    ->\n{grid[0:2, 1:3]}")
    print(f"  grid[::-1]        -> rows reversed:\n{grid[::-1]}")
    print(f"  grid[:, ::-1]     -> columns reversed:\n{grid[:, ::-1]}")
    print(f"  grid[::-1, ::-1]  -> both:\n{grid[::-1, ::-1]}")
    print()


def six():
    print("6 · array construction helpers")
    print(f"  np.zeros((2,3))   ->\n{np.zeros((2, 3))}")
    ones = np.ones(6)
    print(f"  np.ones(6).reshape(2,3) ->\n{ones.reshape(2, 3)}")
    print(f"  .reshape back to 1D via ravel -> {ones.reshape(2, 3).ravel()}")
    print(f"  np.arange(1, 10, 2)  -> {np.arange(1, 10, 2)}   (NumPy's range())")
    print(f"  np.linspace(0, 1, 5) -> {np.linspace(0, 1, 5)}   (5 evenly spaced, endpoints included)")
    print(f"  np.logspace(0, 3, 4) -> {np.logspace(0, 3, 4)}   (1 to 1000 on a log scale)")
    dirty = np.array([1.0, 2.0, np.nan, 4.0])
    print(f"  np.nan is a float:   -> {np.array([1.0, np.nan]).dtype == np.float64}")
    print(f"  np.isnan([{dirty[0]}, nan]) -> {np.isnan(dirty)}")
    print(f"  np.mean(dirty) = {np.mean(dirty)} but np.nanmean(dirty) = {np.nanmean(dirty)}  (nan poisons plain mean)")
    print()


def seven():
    print("7 · statistics functions (the payoff)")
    data = np.array([7, 4, 9, 4, 8, 10, 2])
    print(f"  data = {data}")
    print(f"  min  = {data.min()},  max = {data.max()},  mean = {data.mean():.2f}")
    print(f"  median = {np.median(data)},  std = {data.std():.3f}")
    marks = np.array([[70, 80, 90], [60, 95, 75], [85, 70, 65]])
    print(f"  marks:\n{marks}")
    print(f"  np.mean(marks)        = {np.mean(marks):.2f}   (everything)")
    print(f"  np.mean(marks, 0)     = {np.mean(marks, 0).round(2)}   (axis 0: down the columns)")
    print(f"  np.mean(marks, 1)     = {np.mean(marks, 1).round(2)}   (axis 1: across the rows)")
    print(f"  np.min(marks, 1)      = {np.min(marks, 1)}   per student")
    print(f"  np.max(marks, 0)      = {np.max(marks, 0)}   per subject")
    print()


def eight():
    print("8 · random numbers")
    np.random.seed(42)
    print(f"  np.random.seed(42) pinned, so this run is reproducible")
    print(f"  np.random.rand()        -> {np.random.rand():.4f}")
    print(f"  np.random.rand(2, 3)    ->\n{np.random.rand(2, 3).round(3)}")
    print(f"  np.random.randn(3)      -> {np.random.randn(3).round(3)}   (normal dist, mean ~0)")
    print(f"  np.random.randint(1, 7, size=(2, 5)) ->\n{np.random.randint(1, 7, size=(2, 5))}   (dice rolls)")
    print(f"  np.random.normal(80, 5, 5) -> {np.random.normal(80, 5, 5).round(1)}   (scores, mean 80 std 5)")
    print(f"  np.repeat([1, 2, 3], 3) -> {np.repeat([1, 2, 3], 3)}     (each item repeated)")
    print(f"  np.tile([1, 2, 3], 3)   -> {np.tile([1, 2, 3], 3)}     (whole sequence tiled)")
    ages = np.random.randint(18, 40, size=1000)
    print(f"  one-liner stats on 1000 random ages: mean {ages.mean():.1f}, min {ages.min()}, max {ages.max()}")
    print()


if __name__ == "__main__":
    one()
    two()
    three()
    four()
    five()
    six()
    seven()
    eight()
