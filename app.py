from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory storage for todos (using a list of dictionaries)
todos = []
todo_id_counter = 1

@app.route('/')
def index():
    return render_template('index.html', todos=todos)

@app.route('/add', methods=['POST'])
def add_todo():
    global todo_id_counter
    todo_text = request.form.get('todo_text')
    
    if todo_text and todo_text.strip():
        new_todo = {
            'id': todo_id_counter,
            'text': todo_text.strip(),
            'completed': False
        }
        todos.append(new_todo)
        todo_id_counter += 1
    
    return redirect(url_for('index'))

@app.route('/complete/<int:todo_id>')
def complete_todo(todo_id):
    for todo in todos:
        if todo['id'] == todo_id:
            todo['completed'] = not todo['completed']
            break
    return redirect(url_for('index'))

@app.route('/delete/<int:todo_id>')
def delete_todo(todo_id):
    global todos
    todos = [todo for todo in todos if todo['id'] != todo_id]
    return redirect(url_for('index'))

@app.route('/clear-completed')
def clear_completed():
    global todos
    todos = [todo for todo in todos if not todo['completed']]
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)