from flask import Flask, render_template, request, jsonify
from modules.lexer import tokenize
from modules.parser import parse_code
from modules.tac_generator import generate_tac
from modules.optimizer import optimize_tac
from modules.code_generator import generate_x86

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/compile", methods=["POST"])
def compile_code():
    data = request.get_json()
    code = data.get("code", "")

    tokens = tokenize(code)
    parsed = parse_code(code)
    tac = generate_tac(parsed)
    optimized_tac, optimization_log = optimize_tac(tac)
    assembly = generate_x86(optimized_tac)

    return jsonify({
        "tokens": tokens,
        "parsed": parsed,
        "tac": tac,
        "optimized_tac": optimized_tac,
        "optimization_log": optimization_log,
        "assembly": assembly
    })

if __name__ == "__main__":
    app.run(debug=True)