# Final practice — not an exam

Explain or predict each snippet before running it. GUI fragments assume existing widgets and callbacks.

## 1. Events

Predict the output or explain the effect.

```python

root.bind("<KeyPress>", handle_key)

```

## 2. Timer

Predict the output or explain the effect.

```python

root.after(1000, sample)

```

## 3. Canvas

Predict the output or explain the effect.

```python

canvas.move(item, 10, 0)

```

## 4. CSV

Predict the output or explain the effect.

```python

import csv
with open("data.csv", "w", newline="") as f:
    csv.writer(f).writerow(["S1", 24])

```

## 5. SQLite

Predict the output or explain the effect.

```python

cursor.execute("SELECT value FROM readings WHERE value > ?", (30,))

```

## 6. Pandas

Predict the output or explain the effect.

```python

import pandas as pd
df = pd.DataFrame({"value": [20, 30]})
print(df["value"].mean())

```

## 7. Streamlit

Predict the output or explain the effect.

```python

import streamlit as st
x = st.slider("Temperature", 0, 50, 25)
st.write(x)

```

## 8. AI

Predict the output or explain the effect.

```python

labels = [1, -1, 1]
print(labels.count(-1))

```

## 9. Application

Write a Pandas filter for readings above 30. Test with [20, 35].

## 10. Application

Fix the callback: tk.Button(root, command=sample()).