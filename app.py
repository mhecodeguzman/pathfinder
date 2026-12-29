from flask import Flask, render_template, request, redirect, url_for, flash, session

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Simulated user database
users = {}

# Define courses with grades and overviews
courses = {
    'Bachelor of Science in Aerospace Engineering': {
        'grade': 85,
        'overview': "Focuses on the design, development, and testing of aircraft, spacecraft, and related systems."
    },
    'Bachelor of Science in Architecture': {
        'grade': 80,
        'overview': "Teaches planning, designing, and overseeing the construction of buildings and structures."
    },
    'Bachelor of Science in Automobile Engineering': {
        'grade': 78,
        'overview': "Centers on the development and manufacturing of vehicles, including their design and functionality."
    },
    'Bachelor of Science in Biomedical Engineering': {
        'grade': 82,
        'overview': "Combines engineering principles with medical sciences to create devices, software, and equipment used in healthcare."
    },
    'Bachelor of Science in Ceramics Engineering': {
        'grade': 80,
        'overview': "Involves the study of creating and processing ceramic materials for various applications."
    },
    'Bachelor of Science in Chemical Engineering': {
        'grade': 78,
        'overview': "Focuses on the design and operation of chemical plants and processes for producing chemicals."
    },
    'Bachelor of Science in Civil Engineering': {
        'grade': 85,
        'overview': "Involves the planning, design, construction, and maintenance of infrastructure like roads and bridges."
    },
    'Bachelor of Science in Computer Engineering': {
        'grade': 85,
        'overview': "Combines computer science and electrical engineering to develop computer systems and hardware."
    },
    'Bachelor of Science in Computer Science': {
        'grade': 80,
        'overview': "Focuses on the study of computer systems, programming, and software development."
    },
    'Bachelor of Science in Electrical Engineering': {
        'grade': 80,
        'overview': "Covers the study and application of electricity, electronics, and electromagnetism."
    },
    'Bachelor of Science in Electronic Engineering': {
        'grade': 78,
        'overview': "Focuses on the design and development of electronic circuits and devices."
    },
    'Bachelor of Fine Arts and Design': {
        'grade': 80,
        'overview': "Encourages creative expression in visual arts and design disciplines."
    },
    'Bachelor of Science in Food Engineering': {
        'grade': 80,
        'overview': "Combines engineering principles with food science to improve food processing and quality."
    },
    'Bachelor of Science in Geodetic Engineering': {
        'grade': 80,
        'overview': "Involves the measurement and representation of the Earth's surface."
    },
    'Bachelor of Science in Geological Engineering': {
        'grade': 82,
        'overview': "Focuses on the application of geological sciences in engineering projects."
    },
    'Bachelor of Science in Industrial Engineering': {
        'grade': 78,
        'overview': "Combines engineering principles with business and management practices to improve processes."
    },
    'Bachelor of Science in Industrial Technology': {
        'grade': 80,
        'overview': "Focuses on the application of technology in industrial settings."
    },
    'Bachelor of Science in Information Technology': {
        'grade': 80,
        'overview': "Involves the study of computer systems and networks, focusing on software and data management."
    },
    'Bachelor of Science in Interior Design': {
        'grade': 75,
        'overview': "Involves the design and enhancement of interior spaces for functionality and aesthetics."
    },
    'Bachelor of Science in Instrumentation and Control Engineering': {
        'grade': 85,
        'overview': "Focuses on the measurement and control of physical quantities."
    },
    'Bachelor of Arts in Mechanical Engineering': {
        'grade': 75,
        'overview': "Involves the design, analysis, and manufacturing of mechanical systems."
    },
    'Bachelor of Science in Mechatronics Engineering': {
        'grade': 78,
        'overview': "Combines mechanical engineering, electronics, and computer science."
    },
    'Bachelor of Science in Metallurgical Engineering': {
        'grade': 81,
        'overview': "Focuses on the study of metals and materials and their properties."
    },
    'Bachelor of Science in Naval Architecture and Marine Engineering': {
        'grade': 83,
        'overview': "Involves the design and construction of ships and marine structures."
    },
    'Bachelor of Science in Petroleum Engineering': {
        'grade': 85,
        'overview': "Focuses on the exploration and production of oil and gas."
    },
    'Bachelor of Science in Sanitary Engineering': {
        'grade': 78,
        'overview': "Involves the study of environmental health and the design of sanitation systems."
    },
    'Bachelor of Science in Transportation Engineering': {
        'grade': 80,
        'overview': "Focuses on the planning, design, and operation of transportation systems."
    },
}


# User signup route
@app.route('/', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        # Save user information
        if email not in users:
            users[email] = {'username': username, 'password': password}
            flash("Account created successfully! You can now log in.", "success")
            return redirect(url_for('login'))
        else:
            flash("Email already exists. Please log in.", "danger")
            return redirect(url_for('login'))

    return render_template('signup.html')


# User login route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        if email in users and users[email]['password'] == password:
            session['email'] = email
            session['username'] = users[email]['username']
            return redirect(url_for('home'))
        else:
            flash('Invalid email or password.', 'danger')

    return render_template('login.html')


# Home page route
@app.route('/home')
def home():
    username = session.get('username')
    if not username:
        flash('You are not logged in!', 'warning')
        return redirect(url_for('login'))
    return render_template('home.html', username=username)


# Announcements page route
@app.route('/announcements')
def announcements():
    return render_template('announcements.html')


# Administration page route
@app.route('/administration')
def administration():
    base = "https://mhecodeguzmanblogforinformations.wordpress.com/wp-content/uploads/2024/12/"
    creators = {
        "ALTAMIRANO, CRISENCIANO JR. M.": {
            "role": "GROUP 5 - MEMBER",
            "photo": base + "altamirano_cris_1141682202409463849.jpg?w=1024"},
        "DE GUZMAN, MHECO R.": {
            "role": "GROUP 5 - MEMBER",
            "photo": base + "deguzman_picture2853938280204997513.jpg?w=945"},
        "EBREO, CRISTELLE ANNE N.": {
            "role": "GROUP 5 - MEMBER",
            "photo": base + "357246326_1263976764322291_2296332128923269098_n2815546153709372298.jpg?w=1024"},
        "ELEAZAR, AKISHA GWENETH V.": {
            "role": "GROUP 5 - MEMBER",
            "photo": base + "eleazar2cakisha1by19169800680631558045.jpg"},
        "EVANGELISTA, ERLYNNE H.": {
            "role": "GROUP 5 - MEMBER",
            "photo": base + "evangelista_erlynne1127234489523525311.png"},
        "JOLO, ROMAVELE ANNE M.": {
            "role": "GROUP 5 - MEMBER",
            "photo": base + "screenshot_2024-12-04-01-30-02-881_com305868530841922413.png?w=1024"},
    }
    return render_template('administration.html', creators=creators)


# FAQ page route
@app.route('/faq')
def faq():
    return render_template('faq.html')


# Contact us page route
@app.route('/contact_us')
def contact_us():
    return render_template('contact_us.html')


# Password change route
@app.route('/change_password', methods=['GET', 'POST'])
def change_password():
    message = None
    if request.method == 'POST':
        email = session.get('email')
        current_password = request.form['current_password']
        new_password = request.form['new_password']
        confirm_password = request.form['confirm_password']

        if email in users:
            if users[email]['password'] == current_password:
                if new_password == confirm_password:
                    users[email]['password'] = new_password
                    message = "Password successfully updated!"
                else:
                    message = "New password and confirmation do not match."
            else:
                message = "Current password is incorrect."
        else:
            message = "User not found."

    return render_template('change_password.html', message=message)


# Logout route
@app.route('/logout')
def logout():
    session.clear()
    return render_template('logout.html')


# Course information route
@app.route('/course_info')
def course_info():
    return render_template('course_info.html', courses=courses)


# Course selection route
@app.route('/select_courses', methods=['GET', 'POST'])
def select_courses():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        gender = request.form['gender']
        lrn = request.form['lrn']

        try:
            average_grade = float(request.form['average_grade'])
        except ValueError:
            return render_template('select_courses.html',
                                   error="Please enter a valid average grade.")

        return render_template('qualified_courses.html', courses=courses, name=name,
                               average_grade=average_grade)

    return render_template('select_courses.html')


# Course evaluation route
@app.route('/evaluate_courses', methods=['POST'])
def evaluate_courses():
    selected_courses = request.form.getlist('selected_courses')

    try:
        average_grade = float(request.form['average_grade'])
    except (ValueError, KeyError):
        return redirect(url_for('select_courses'))

    qualification_status = {course: courses[course]['grade'] <= average_grade
                            for course in selected_courses if course in courses}

    return render_template('evaluation_result.html',
                           selected_courses=[c for c in selected_courses if c in courses],
                           qualification_status=qualification_status)


# About page route
@app.route('/about')
def about():
    return render_template('about.html')


if __name__ == '__main__':
    app.run(debug=True)
