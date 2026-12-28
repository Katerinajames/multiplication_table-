
---

# multiplication_table.py

A Python program that prints the multiplication table of a number between 1 and 10.

### How It Works

The program asks for an integer between 1 and 10 and prints its multiplication table from 1 to 10, using a `for` loop with `range(1, 11)`. It keeps asking for a new number until the user enters `0` to exit. If the user enters a number outside 1 to 10, it asks again with `Try again !! !!`.

### Features

- Loop with `while n != 0`
- Sentinel value `0` to exit
- Input validation for numbers outside 1 to 10
- Nested loop: `for` inside `while`
- Formatted output with f-strings

### How to Run

```bash
python multiplication_table.py
```

### Example

```
MULTIPLICATION TABLE
Enter an integer between 1 and 10 or 0 for exit :
3
1 x 3 = 3
2 x 3 = 6
3 x 3 = 9
4 x 3 = 12
5 x 3 = 15
6 x 3 = 18
7 x 3 = 21
8 x 3 = 24
9 x 3 = 27
10 x 3 = 30
Enter an integer between 1 and 10 or 0 for exit :
0
Exit
```
