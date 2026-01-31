from flask import Flask, render_template,request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def add():
    result = None
    if request.method == "POST":
        num1 = int(request.form["num1"])
        num2 = int(request.form["num2"])
        operation = request.form.get("operation")

        if operation == 'add':
            result=num1 +num2
        if operation == 'subtraction':
            result=num1 -num2
        if operation == 'multiplication':
            result=num1 *num2
        if operation == 'division':
            result=num1 /num2
        
    return render_template("index.html",result=result)

if __name__ == "__main__":
    app.run(debug=True)
