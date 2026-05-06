from flask import Flask, render_template, request

app = Flask(__name__)

resume_data = {}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/resume', methods=['GET', 'POST'])
def resume():
    if request.method == 'POST':
        resume_data['name'] = request.form.get('name')
        resume_data['email'] = request.form.get('email')
        resume_data['phone'] = request.form.get('phone')
        resume_data['address'] = request.form.get('address')
        resume_data['summary'] = request.form.get('summary')
        resume_data['education'] = request.form.get('education')
        resume_data['experience'] = request.form.get('experience')
        resume_data['skills'] = request.form.get('skills')
        return render_template('resume.html', data=resume_data)
    return render_template('form.html')

@app.route('/view')
def view_resume():
    if not resume_data:
        return render_template('index.html', message="No resume found. Please create one first.")
    return render_template('resume.html', data=resume_data)

if __name__ == '__main__':
    app.run(debug=True, port=5000)