import ast
import traceback


# Explain different Python errors
def get_error_details(error):

    error_type = type(error).__name__

    explanations = {

        "ZeroDivisionError": {
            "reason": "You are trying to divide a number by zero. Division by zero is not allowed in Python.",
            "solution": "Check whether the denominator is zero before performing division."
        },

        "NameError": {
            "reason": "You are using a variable that has not been defined.",
            "solution": "Define the variable before using it. Check the spelling of the variable."
        },

        "TypeError": {
            "reason": "You are using an operation on an inappropriate data type.",
            "solution": "Check the data types and convert them if necessary."
        },

        "IndexError": {
            "reason": "You are trying to access an index that does not exist in the list.",
            "solution": "Check the list length and use a valid index."
        },

        "KeyError": {
            "reason": "The dictionary key you are accessing does not exist.",
            "solution": "Check whether the key exists before accessing it."
        },

        "ValueError": {
            "reason": "A function received a value of the correct type but an invalid value.",
            "solution": "Check the input value and provide a valid value."
        },

        "AttributeError": {
            "reason": "You are accessing an attribute or method that does not exist for this object.",
            "solution": "Check the object type and use a valid attribute or method."
        }
    }

    return explanations.get(error_type, {
        "reason": str(error),
        "solution": "Check the error message and review the code around the error."
    })


# Generate a basic correction for division by zero
class DivisionFixer(ast.NodeTransformer):

    def visit_BinOp(self, node):

        self.generic_visit(node)

        if isinstance(node.op, ast.Div):

            original = node

            condition = ast.Compare(
                left=ast.unparse(node.right),
                ops=[ast.NotEq()],
                comparators=[ast.Constant(value=0)]
            )

            # Build: left / right if right != 0 else None
            fixed = ast.IfExp(
                test=ast.Compare(
                    left=node.right,
                    ops=[ast.NotEq()],
                    comparators=[ast.Constant(value=0)]
                ),
                body=original,
                orelse=ast.Constant(value=None)
            )

            return ast.copy_location(fixed, node)

        return node


def get_corrected_code(code, error_type):

    if error_type == "ZeroDivisionError":

        try:
            tree = ast.parse(code)

            fixer = DivisionFixer()
            fixed_tree = fixer.visit(tree)

            ast.fix_missing_locations(fixed_tree)

            return ast.unparse(fixed_tree)

        except Exception:
            return "Automatic correction could not be generated."

    return "Automatic correction is not available for this error yet."


# Main debugging function
def run_all_checks(code):


    results = []

    # Step 1: Syntax Analysis
    try:
        compiled_code = compile(code, "<user_code>", "exec")

        results.append({
            "type": "Syntax",
            "status": "Success",
            "message": "No syntax error found."
        })

    except SyntaxError as e:

        results.append({
            "type": "SyntaxError",
            "status": "Error",
            "message": e.msg,
            "line": e.lineno,
            "reason": e.msg,
            "solution": "Check brackets, quotation marks and indentation.",
            "corrected_code": None
        })

        return results

    # Step 2: Runtime Analysis
    try:

        exec(compiled_code, {"__builtins__": __builtins__})

        results.append({
            "type": "Runtime",
            "status": "Success",
            "message": "No runtime error found."
        })

    except Exception as e:

        error_type = type(e).__name__

        # Find line number
        tb = e.__traceback__
        line_number = "Unknown"

        while tb:
            if tb.tb_frame.f_code.co_filename == "<user_code>":
                line_number = tb.tb_lineno
            tb = tb.tb_next

        # Get error explanation
        details = get_error_details(e)

        # Generate corrected code
        corrected = get_corrected_code(code, error_type)

        results.append({
            "type": error_type,
            "status": "Error",
            "message": str(e),
            "line": line_number,
            "reason": details["reason"],
            "solution": details["solution"],
            "corrected_code": corrected
        })

    return results