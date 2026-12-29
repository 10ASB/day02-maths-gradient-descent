"""Supplementary Day 2 exercise: gradient descent on f(x,y)=x²+y²."""
import math


def descent(rate, steps=1000):
    if not isinstance(steps, int) or steps < 0:
        raise ValueError("steps must be a nonnegative integer")
    if not math.isfinite(rate) or rate < 0:
        raise ValueError("rate must be finite and nonnegative")
    x, y = 3.0, -4.0
    for step in range(steps):
        x, y = x - 2*rate*x, y - 2*rate*y
        if not math.isfinite(x*x + y*y):
            raise OverflowError(f"Loss overflow at step {step + 1} for learning rate {rate}")
    return x*x + y*y

if __name__ == '__main__':
    for rate in (0.001, 0.01, 0.5, 1.5):
        loss = descent(rate, 100)
        print(f'{rate}: final loss={loss:.6g}')
    assert 0 < descent(0.001, 100) < 25
    assert descent(0.01, 100) < descent(0.001, 100)
    assert descent(0.5, 100) == 0
    assert descent(1.5, 100) > 25

