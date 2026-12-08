# MCPP Python Assignment

**Course:** Modern Computing and Python Programming (26ESCC106)  
**Assignment:** Python Programs with Git & GitHub

## Student Details
- **Name:** [Enter your name]
- **USN:** [Enter your USN]
- **Section:** [Enter your section]

## Files in this project
- `calculator.py` — menu-driven calculator with add, subtract, multiply and divide functions.
- `patterns.py` — multiplication tables from 1 to 10 using nested loops.
- `mymath.py` — reusable `factorial()`, `is_prime()` and `reverse_number()` functions.
- `main.py` — imports `mymath` and calls its functions using a menu.

## Requirements
- Python 3 installed
- VS Code (recommended)
- Git installed

## Run the programs in VS Code terminal
Open this folder in VS Code, then run each command separately:

```bash
python calculator.py
python patterns.py
python main.py
```

On some Windows computers, use `py` instead of `python`.

## Git and GitHub setup
The project already has three local Git commits. To connect it to your own empty public GitHub repository named `MCPP-Python-Assignment`, copy its HTTPS URL and run:

```bash
git remote add origin YOUR_REPOSITORY_HTTPS_URL
git push -u origin main
```

Replace `YOUR_REPOSITORY_HTTPS_URL` with the URL of your repository. Do not type the angle brackets. Sign in to GitHub when Git asks you to authenticate.

After pushing, refresh the GitHub repository page and check that all four `.py` files and `README.md` are visible. The assignment instructions require at least four separate commits for Method 2, so make one more meaningful commit after filling in your student details in this README:

```bash
git add README.md
git commit -m "Add student details and project documentation"
git push origin main
```

## Note
Fill in your Name, USN and Section before submission. Keep your GitHub repository **Public**, and submit its link through Google Classroom as instructed by your college.
