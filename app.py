from flask import Flask, render_template

app = Flask(__name__)

app.jinja_env.auto_reload = True # ! DEV
app.config['TEMPLATES_AUTO_RELOAD'] = True # ! DEV

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/code')
def code():
    return render_template('code.html')

@app.route('/music')
def music():
    return render_template('music.html')

@app.route('/writing', methods=["GET", "POST"])
def writing():
    if request.method == "GET":  # type: ignore 
        return render_template('writing.html')
    else:
        story_name = request.form.get("story_name")  # type: ignore 
        pass # if not story_name in stories: 

        text = None # ! get appropriate text

        return render_template('story.html', text=text)
    
if __name__ == '__main__':
    app.run(debug=True)