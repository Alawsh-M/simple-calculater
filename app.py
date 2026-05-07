from flask import Flask , render_template , redirect , url_for ,request

app = Flask(__name__,template_folder='template')




@app.route('/calculate-args')
def calculate():
        expression = request.args.get('expression')
        result = None
        if expression :
            result = eval(expression)
        return render_template('home.html',result=result)



if __name__ == '__main__' :
    app.run(debug=True,port=5000)