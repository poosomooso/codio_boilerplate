# must be run from root directory
import uuid 

### params

title = "Table Reservations"
fname = "table"
func_name = "table"
func_header = f"def {func_name}(a, b, c):"
id = str(uuid.uuid4())
testid = f"test-{id[0:8]}00"
guidePageFname = f"{fname}-guide"
hasInput = False

import os, json

assessment_path = os.path.join(".guides", "assessments")
content_path = os.path.join(".guides", "content")

def init():
    paths = [
        "code",
        assessment_path,
        content_path,
        os.path.join(".guides", "secure"),
        os.path.join(".guides", "secure", "key")
    ]
    for p in paths:
        try:
            os.mkdir(p)
        except:
            pass
    with open(os.path.join(".guides", "secure", "key", "__init__.py"), "w") as f:
        pass
    with open(os.path.join("code", "__init__.py"), "w") as f:
        pass

    

def exercise():
    """
    * set exercise params (json)
    * boilerplate helper
    * create key
    * create starter file
    * set layout
    * add buttons
    """
    terminal_code = """,
				{
					"type": "terminal",
					"panelNumber": 1,
					"content": ""
				}"""
    exercise_details = f"""{{
	"type": "test",
	"taskId": "{testid}",
	"source": {{
		"name": "{title}",
		"showName": true,
		"instructions": "",
		"command": "python3 .guides/secure/{fname}_helper.py",
		"timeoutSeconds": 40,
		"metadata": {{
			"tags": [
				{{
					"name": "Assessment Type",
					"value": "Advanced Code Test"
				}}
			],
			"files": [
				"code/{fname}.py"
			],
			"opened": [
				{{
					"type": "file",
					"panelNumber": 0,
					"content": "code/{fname}.py"
				}}{terminal_code if hasInput else ""}
			]
		}},
		"bloomsObjectiveLevel": "",
		"learningObjectives": "",
		"guidance": "",
		"showGuidanceAfterResponseOption": {{
			"type": "Never"
		}},
		"maxAttemptsCount": 3,
		"points": 20,
		"arePartialPointsAllowed": false,
		"useMaximumScore": false
	}}
}}
"""
    with open(os.path.join(".guides", "assessments", f"{testid}.json"), "w") as f:
        f.write(exercise_details)

    helper_code = f"""import os
import subprocess
import sys
from difflib import unified_diff
import unittest
import re

path = "code"
file = "{fname}.py"
student_code = os.path.join(path, file)

with open(student_code) as f:
    exec(f.read())

key_code = os.path.join(".guides", "secure", "key", "{fname}_key.py")

def call_program(file, input_txt):
  try:
      student_output = subprocess.check_output(["python3", file], input=input_txt, timeout=120).strip().decode("utf-8")
      return student_output
  except subprocess.CalledProcessError as e:
    return e.output.strip().decode("utf-8")

class TestExercise(unittest.TestCase):

    def test_1(self):
        {func_name}()
        self.assertEqual('foo'.upper(), 'FOO')

    def test_2(self):
        self.assertTrue('FOO'.isupper())
        self.assertFalse('Foo'.isupper())

    def test_3(self):
        s = 'hello world'
        self.assertEqual(s.split(), ['hello', 'world'])
        # check that s.split fails when the separator is not a string
        with self.assertRaises(TypeError):
            s.split(2)

def no_break_continue(file):
  with open(file, "r") as code_to_check:
    for line in code_to_check.readlines():
      line = line.strip()
      if line == "break":
        return False
      if line == "continue":
        return False
  return True

def has_ifelse(file):
  hasif = False
  haselse = False
  with open(file, "r") as code_to_check:
    for line in code_to_check.readlines():
      line = line.strip()
      if line.startswith("if"):
        hasif = True
      if line.startswith("else"):
        haselse = True
  return hasif and haselse

 
failed = False


if not has_ifelse(student_code):
  print("<h2>Test did not pass</h2>")
  print("Program should use if and else statements")
  failed = True

if not no_break_continue(student_code):
  print("<h2>Test did not pass</h2>")
  print("Program should not use `break` or `continue` statements")
  failed = True

if not failed:
  # for some reason, entire program exits after tests
  result = unittest.main()
  if not result.wasSuccessful():
    failed = True
    print("<h2>Test did not pass</h2>")
    print(result)
  sys.exit(0)
else:
  sys.exit(1)
"""
    with open(os.path.join(".guides", "secure", f"{fname}_helper.py"), "w") as f:
        f.write(helper_code)

    with open(os.path.join("code", f"{fname}.py"), "w") as f:
        f.write(func_header)
    with open(os.path.join(".guides", "secure", "key", f"{fname}_key.py"), "w") as f:
        f.write(func_header)

    with open(os.path.join(".guides", "content", guidePageFname + ".json"), "w") as f:
        if hasInput:
            data = f"""{{
  "id": "{id}",
  "title": "{title}",
  "files": [
    {{
      "path": "#tabs",
      "action": "close"
    }},
    {{
      "path": "code/{fname}.py",
      "panel": 0,
      "action": "open"
    }},
    {{
      "path": "#terminal: ",
      "panel": 1,
      "action": "open"
    }}
  ],
  "layout": "3-cell",
  "path": [],
  "type": "page",
  "contentType": "markdown",
  "teacherOnly": false,
  "closeTerminalSession": true,
  "learningObjectives": ""
}}"""
        else:
            data = f"""{{
  "id": "{id}",
  "title": "{title}",
  "files": [
    {{
      "path": "#tabs",
      "action": "close"
    }},
    {{
      "path": "code/{fname}.py",
      "panel": 0,
      "action": "open"
    }}
  ],
  "layout": "2-panels",
  "path": [],
  "type": "page",
  "contentType": "markdown",
  "teacherOnly": false,
  "closeTerminalSession": true,
  "learningObjectives": ""
}}"""
        f.write(data)

    with open(os.path.join(".guides", "content", guidePageFname + ".md"), "w") as f:
        f.write(f"""Use the button below to test your code before submitting it.

{{Test Code{"| terminal" if hasInput else ""}}}(python3 code/{fname}.py)

{{Check It!|assessment}}({testid})""")

init()
exercise()

with open(os.path.join(content_path, "index.json"), "r+") as f:
        data = json.load(f)
        data["order"].append(guidePageFname)
        f.seek(0)
        json.dump(data, f, indent=2)
