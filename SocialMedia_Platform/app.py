from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "secret123"

users = {"swathi": "123"} # username: password
posts = [] # store: {id, user, content, likes, comments}

@app.route('/')
def home():
    if 'user' not in session:
        return redirect('/login')
    return render_template('index.html', posts=posts, user=session['user'])

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users and users[username] == password:
            session['user'] = username
            return redirect('/')
    return '''
    <h2>Login</h2>
    <form method="post">
        Username: <input name="username"><br><br>
        Password: <input name="password" type="password"><br><br>
        <button>Login</button>
    </form>
    <p>Use: username=swathi, password=123</p>
    '''

@app.route('/post', methods=['POST'])
def post():
    content = request.form['content']
    posts.append({"id": len(posts), "user": session['user'], "content": content, "likes": 0, "comments": []})
    return redirect('/')

@app.route('/like/<int:post_id>')
def like(post_id):
    posts[post_id]['likes'] += 1
    return redirect('/')

@app.route('/comment/<int:post_id>', methods=['POST'])
def comment(post_id):
    comment = request.form['comment']
    posts[post_id]['comments'].append(f"{session['user']}: {comment}")
    return redirect('/')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')

if __name__ == '__main__':
    app.run(debug=True)