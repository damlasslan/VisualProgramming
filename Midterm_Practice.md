# Midterm practice — not an exam

Explain or predict each snippet before running it. GUI fragments assume existing widgets and callbacks.

## 1. Variables

Predict the output or explain the effect.

```python

x = 4
y = 2
print(x * y + 1)

```

## 2. Conditions

Predict the output or explain the effect.

```python

value = 31
if value > 30:
    print("Alert")
else:
    print("Normal")

```

## 3. Loops

Predict the output or explain the effect.

```python

total = 0
for n in range(1, 4):
    total += n
print(total)

```

## 4. Lists

Predict the output or explain the effect.

```python

values = [20, 25, 30]
print(values[1])

```

## 5. Functions

Predict the output or explain the effect.

```python

def double(x):
    return x * 2
print(double(7))

```

## 6. Classes

Predict the output or explain the effect.

```python

class Sensor:
    def __init__(self, value):
        self.value = value
s = Sensor(23)
print(s.value)

```

## 7. Inheritance

Predict the output or explain the effect.

```python

class Sensor:
    def unit(self):
        return "unknown"
class Temperature(Sensor):
    def unit(self):
        return "C"
print(Temperature().unit())

```

## 8. Application

Write a function that returns the mean of a nonempty list. Test with [20, 30].

## 9. Application

Fix: age = input("Age: "); print(age + 1).