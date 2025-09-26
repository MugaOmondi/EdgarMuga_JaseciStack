# run_jac.py
from jaclang.compiler import JacProgram

# Load a Jac file
program = JacProgram("hello.jac")

# Run a walker (greet)
program.run("greet")
