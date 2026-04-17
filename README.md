# Lab Test - getbest.py

**Name:** Ako Baloyi 
**Student Number:** 2573176  
**Course:** ELEN3020

## What this program does

The program `getbest.py` reads a CSV file with student marks and finds which student got the highest mark. It then prints out that student's number and their mark.

## How to run it

```
python getbest.py bestdat0.csv
```

## How to run the tests

```
python test_getbest.py
```

## Bugs I found

1. While testing the getCols() function, I found that the column indexing wasn't behaving as expected. The logic used a manual counter that was initialized to 1 but never incremented, resulting in every column being identified as the first one. To resolve this and I made the code more more in line with how Python code works and I rewrote the loop to use enumerate(). This ensures that each heading is automatically and accurately mapped to its rightful index.

2. While the findTop() function was successfully identifying the highest value, I realised the program wasn't actually keeping which student earned it. The best variable updated correctly but the best_idx remained at its default value of 0 throughout the loop. I corrected this by ensuring the index is updated in sync with the value, allowing the program to accurately point to the top-performing student.

## Collaborator changes (resolved)

After emailing the lecturers, they pushed a commit to the dev branch called "Catch me if you can" which introduced 3 errors into `test_getbest.py`:

1.Function Name Mismatch: A NameError was introduced by calling `getcols(f)` instead of the defined `getCols(f)`. Since Python is case-sensitive, I had to standardize the naming to ensure the function was recognized correctly.

2. Attribute Typo: I identified an AttributeError caused by a typo in the `io` module reference, where `StringIO` was written as `SttringIO`. I corrected the spelling to allow the test data to be streamed into the program properly.

3. Broken Point Syntax: The script's execution block—`if __name__ == "__main__":`—had been corrupted with extra characters (`:B-`), which created a SyntaxError and prevented the script from running at all. I restored the syntax to regain the script's functionality.

I pulled the changes, identified and fixed all three errors, then committed and pushed the fixes. After that I merged dev into main.

## Test data files

- `bestdat0.csv` - the original data from the repo
- `testdata/test1_normal.csv` - same as original, just to have a copy
- `testdata/test2_swapped_cols.csv` - columns in a different order to check getCols works
- `testdata/test3_single_student.csv` - only one student
- `testdata/test4_last_is_best.csv` - best student is at the end
- `testdata/test5_first_is_best.csv` - best student is first in the file
