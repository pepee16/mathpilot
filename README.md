# MathPilot Generators

Collection of Python scripts that generate printable PDF worksheets for math practice.

## 📁 Directory Structure

```
mathpilot/
├── generators/
│   ├── vertical_math_generator.py     # Column addition/subtraction (sčítání/odčítání pod sebou)
│   ├── [future_generator_2].py        # Coming soon
│   └── [future_generator_3].py        # Coming soon
├── .gitignore
└── README.md
```

## 🔧 Generators

### 1. Vertical Math Generator
**File:** `generators/vertical_math_generator.py`

Generates random addition/subtraction problems in vertical (column) format.

**Features:**
- Addition and subtraction mixed or separate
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
