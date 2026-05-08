# MathPilot Generators

Collection of Python scripts that generate printable PDF worksheets for math practice.

## 📁 Directory Structure

```
mathpilot/
├── generators/
│   ├── math_generator.py                    # Two-digit addition/subtraction with carrying/borrowing
│   ├── vertical_math_generator.py           # Column addition/subtraction (flexible digit length)
│   └── [future_generator].py                # Coming soon
├── .gitignore
└── README.md
```

## 🔧 Generators

### 1. Math Generator (Two-Digit with Carrying/Borrowing)
**File:** `generators/math_generator.py`

Generates addition/subtraction problems with **two-digit numbers** that all require carrying or borrowing.

**Features:**
- Two-digit numbers only (10–99)
- Only problems with carrying (addition) or borrowing (subtraction)
- Results always 0–99
- Mixed addition and subtraction
- Configurable number of examples (default: 30)
- Configurable columns per page (default: 3)
- Dynamically fills A4 page with optimal spacing

**Usage:**

```bash
cd generators
python math_generator.py                    # Interactive mode
python math_generator.py 30                 # 30 examples
python math_generator.py 25 -c 2            # 25 examples, 2 columns
python math_generator.py 50 -c 2 -o test    # 50 examples, 2 columns, output: test.pdf
```

**Options:**
- `count` — Number of problems (default: 30)
- `-c, --sloupce` — Columns per page (default: 3)
- `-o, --output` — Output filename without `.pdf` (default: `priklady`)

---

### 2. Vertical Math Generator (Flexible Length)
**File:** `generators/vertical_math_generator.py`

Generates random addition/subtraction problems in vertical (column) format with **flexible digit length**.

**Features:**
- Configurable digit length (2–5 digits)
- Configurable number of examples (default: 30)
- Configurable columns per page (default: 3)
- Dynamically fills A4 page with optimal spacing
- Clean, distraction-free layout

**Usage:**

```bash
cd generators
python vertical_math_generator.py                    # Interactive mode
python vertical_math_generator.py 30                 # 30 examples (3-digit numbers)
python vertical_math_generator.py 25 -l 2            # 25 examples, 2-digit numbers
python vertical_math_generator.py 50 -l 4 -c 2 -o hw # 50 examples, 4-digit, 2 columns
```

**Options:**
- `count` — Number of problems (default: 30)
- `-l, --delka` — Digit length: 2, 3, 4, or 5 (default: 3)
- `-c, --sloupce` — Columns per page (default: 3)
- `-o, --output` — Output filename without `.pdf` (default: `priklady`)

**Requirements:**
```bash
pip install reportlab
```

## 📝 Adding a New Generator

1. Create a new `.py` file in `generators/`:
   ```bash
   touch generators/new_generator.py
   ```

2. Use `vertical_math_generator.py` as a template:
   - Parse arguments with `argparse`
   - Generate problems (list of data)
   - Render to PDF using `reportlab`
   - Follow the same style and structure

3. Test it:
   ```bash
   python generators/new_generator.py --help
   ```

4. Commit to git:
   ```bash
   git add generators/new_generator.py
   git commit -m "Add new_generator: [description]"
   ```

## 📦 Requirements

- Python 3.8+
- `reportlab` — PDF generation
- Git (for version control)

Install dependencies:
```bash
pip install reportlab
```

## 🎓 Use Cases

- Generate unlimited practice worksheets
- Customize difficulty (digit length, columns)
- Print and distribute to students
- Track changes in git for reproducibility

## 📄 License

MIT
