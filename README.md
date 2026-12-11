# Conversion_calc
A learning exercise for creating a conversion calculator with several functions and writing to files to save 


# Unit Converter

A command-line unit converter written in Python. I built it as a learning project while getting more comfortable with Python.

## What it does

Pick a category, enter a value, choose the units to convert from and to, and it gives you the result.

Supported categories:

- **Pressure:** Pa, kPa, MPa, psi, ksi
- **Force:** N, kN
- **Length:** mm, cm, m, km
- **Temperature:** Celsius, Fahrenheit

Unit names aren't case-sensitive, so `mpa` works for `MPa`.

## How to run

You need Python 3. No other packages are required.

```
python conversion.py
```

Type `q` at the category prompt to quit. If you've made any conversions, you can then save your history to `notes.txt` or view it in the terminal.

## How it works

- Each category is a dictionary of units with a factor relative to a base unit (for example, Pa for pressure). A conversion goes through that base: `value * from_factor / to_factor`.
- Temperature can't work that way because of the offsets (0 °C isn't 0 °F), so it has its own function.
- Bad input (an unknown category, unit or number) gets a message and the question is asked again, instead of the program crashing.
- Results are rounded to 4 significant figures.

## What I practiced

Dictionaries (including nested ones), functions, `while` loops for re-asking questions, `try`/`except`, f-string formatting and writing to a file.

## Possible additions

- Kelvin
- A check for values below absolute zero
- An `h` command to view history mid-session
