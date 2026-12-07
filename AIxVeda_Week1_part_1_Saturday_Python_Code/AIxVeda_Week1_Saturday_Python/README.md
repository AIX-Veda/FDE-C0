# AIxVeda · Week 1 Saturday · Python Foundations: code pack

All the code for the "Python Foundations for AI Engineers" deck. File names start with the **slide number** they belong to, so you can open the matching file while presenting.

## 1. Set up (once)

Requires **Python 3.11+**.

**With uv (recommended)**
```bash
cd AIxVeda_Week1_Saturday_Python
uv venv
uv pip install -r requirements.txt
cp .env.example .env
```
Run any file with `uv run python <file>`.

**With pip**
```bash
cd AIxVeda_Week1_Saturday_Python
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # Windows: copy .env.example .env
```

Run everything at once to check your setup:
```bash
python run_all_demos.py
```

## 2. What's inside

```
AIxVeda_Week1_Saturday_Python/
├── data/
│   ├── faqs.json          10 FAQs (2 mention "refund")
│   ├── broken.json        invalid JSON on purpose (slides 29, 37)
│   └── tickets.csv        sample tickets for the CSV demo
├── faqs_data.py           the FAQs as a Python list (Build 1)
├── slide_demos/           one runnable file per code slide
├── builds/                the 4 in-class builds: starter.py + solution.py
├── practice/              homework: 5 exercises + solutions
├── run_all_demos.py       runs every demo and reports results
├── .env.example           copy to .env
├── requirements.txt / pyproject.toml
```

## 3. Slide → file map

| Slide | Topic | File |
|---|---|---|
| 6 | Data types at a glance | `slide_demos/s06_data_types.py` |
| 7 | Variables, operators, f-strings | `slide_demos/s07_variables.py` |
| 8 | Control flow | `slide_demos/s08_control_flow.py` |
| 10 | The four collections | `slide_demos/s10_collections.py` |
| 11 | Indexing, slicing, sorting | `slide_demos/s11_indexing.py` |
| 12 | Comprehensions | `slide_demos/s12_comprehensions.py` |
| 13 | Nested data = JSON | `slide_demos/s13_nested_data.py` |
| **14** | **🛠 Build 1: search FAQs** | `builds/build1_faq_search/` |
| 16 | What is a function? | `slide_demos/s16_functions.py` |
| 17 | Arguments | `slide_demos/s17_arguments.py` |
| 18 | Type hints | `slide_demos/s18_type_hints.py` |
| 19 | Scope and lambda | `slide_demos/s19_scope_lambda.py` |
| 20 | Decorators | `slide_demos/s20_decorators.py` |
| 22 | Working with strings | `slide_demos/s22_strings.py` |
| 23 | Regex basics | `slide_demos/s23_regex.py` |
| 24 | Files and data formats | `slide_demos/s24_files.py` |
| **25** | **🛠 Build 2: loader + scanner** | `builds/build2_loader/` |
| 28 | Reading a traceback (**crashes on purpose**) | `slide_demos/s28_traceback.py` |
| 29 | try / except / finally | `slide_demos/s29_try_except.py` |
| 32 | Classes and objects | `slide_demos/s32_classes.py` |
| 33 | Dataclasses | `slide_demos/s33_dataclasses.py` |
| 35 | Pydantic in action | `slide_demos/s35_pydantic.py` |
| 36 | dict vs dataclass vs Pydantic | `slide_demos/s36_models_compare.py` |
| **37** | **🛠 Build 3: models + safe loader** | `builds/build3_models/` |
| 39–41 | Project structure, venv, .env | `builds/build4_project/solution/support_bot/` · `slide_demos/s41_env_vars.py` |
| 43–45 | Sync vs async, async basics | `slide_demos/s45_async.py` |
| **46** | **🛠 Build 4: real project** | `builds/build4_project/` |
| 48 | Before Sunday | `practice/exercises.py` |

## 4. Running things

Run demos and builds **from this folder** (paths are worked out from each file, so running from elsewhere also works):

```bash
python slide_demos/s12_comprehensions.py
python builds/build1_faq_search/solution.py
python practice/exercises.py               # prints FAIL until students fill it in
```

Build 4 is a package, so run it as a module from its own folder:
```bash
cd builds/build4_project/solution/support_bot
cp .env.example .env
python -m app.main
```

## 5. Teaching notes
- Give students `starter.py`; keep `solution.py` for anyone who falls behind.
- `s28_traceback.py` is meant to crash. Read the traceback bottom-up with the class.
- The async demos sleep for a few seconds. The timings (≈6.0s vs ≈2.0s) are the point.
- `builds/build4_project/solution/support_bot/` is the folder we start from on Sunday.
