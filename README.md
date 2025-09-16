# Using this tool
This tool is set up to be pretty simple and easily replicated.
1. Clone repo  
    `git clone <repo>`
2. Ensure you have a more recent version of Poetry, >= 1.8.3.  
    `poetry --version`
    If you don't, you can fix that like this (I used 1.8.3 personally).  
    `pip install poetry==1.8.3`
3. Poetry install the required libraries.  
    `poetry install`
4. Sort packages  
    Logically this would exist as a util of some sort and be used in a larger set of code, so running this specific function 
    by itself is a little peculiar. My default would be a sandbox.ipynb that I usually have for testing/building logic in a
    piecemeal way, but I figure in this instance we'd be better off doing tests via command line.  
    `python -c "from utils import sort; print(sort(1, 1, 1, 1))"`
5. Run pytests
    Pytest can be run to check the function as well, and there are a fair number of tests written already.  
    `poetry run python -m pytest`


### Notes to the reader:
I'm not a fan of this function's name as it might initially cause confusion for later devs. Something like `sort_package()`
    makes more sense to me but I've left the name as-is for the sake of any pre-built logic testing you've implimented. Also,
    like I mentioned above I would locate this in a utils file/folder unless it's a method encapsulated within a `Package` Class, which seemed beyond the scope of this assignment. Your wording requested a specific function and building a Class to work within that function is over-engineering.

I've also used poetry because it's the last package manager I worked with, it's simple enough and gets my point across
    but I'm rather agnostic.