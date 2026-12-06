# WHAT IS VIRTUAL ENVIRONMENT?
# A Virtual Environment in Python is an isolated environment where you can install Python packages for a specific project without affecting other Python projects or your system-wide Python installation.



# to create virtual environment

# 1.  python3 -m venv myenv 
# 2.  to activate myenv - source myenv/bin/activate
# 3.  python3
# 4.  pip install pandas
# 5.  to exit- exit()
# 6.  to deactivate myenv , write deactivate


# pip freeze is a Python command that displays all installed Python packages along with their exact versions in the current Python environment.
# pip freeze

# WHAT IS REQUIREMENT.TXT?
# you can save all installed package versions into a file.
# pip freeze > requirements.txt
# This creates a file named requirements.txt.
# Suppose you upload your project to GitHub and another developer downloads it.

# They don't need to install every package manually.

# They can simply run:
# pip install -r requirements.txt

# Python will install the listed packages with their specified versions.