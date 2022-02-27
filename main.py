from flask import Flask, render_template, request, url_for, redirect

import data_manager

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def index():
    return render_template('index.html')


@app.route('/mentors')
def mentors_list():
    mentor_name = request.args.get('mentor-last-name')
    city_name = request.args.get('city-name')
    if mentor_name:
        mentor_details = data_manager.get_mentors_by_last_name(mentor_name)
    elif city_name:
        mentor_details = data_manager.get_mentors_by_city(city_name)
    else:
        mentor_details = data_manager.get_mentors()
    return render_template('mentors.html', mentors=mentor_details, cities=mentor_details)


@app.route("/applicants-phone")
def get_applicants_phone():
    email_ending = request.args.get('email_ending')
    first_name = request.args.get('first_name')
    last_name = request.args.get('last_name')
    if first_name or last_name:
        info = data_manager.get_applicant_data_by_name(first_name, last_name)
    if email_ending:
        info = data_manager.get_applicant_data_by_mail(email_ending)
    return render_template('index.html', applicants=info)


@app.route('/application/', methods=['GET', 'POST'])
def list_all_applicants():
    if request.method == "GET":
        applicants_detail = data_manager.get_applicants()
        return render_template("applicants.html", applicants=applicants_detail)
    else:
        application_code = request.form["code"]
        phone_number = request.form.get("phone_number")
        data_manager.update_phone_number(phone_number, application_code)
        return redirect("/")


@app.route("/application/<application_code>", methods=["GET", "POST"])
def update_application(application_code):
    information = data_manager.get_applicants()
    if request.method == "POST":
        phone_number = request.form.get("phone_number")
        data_manager.update_phone_number(phone_number, application_code)
        return redirect("/")
    return render_template("applicant_update.html", applicants=information, code=application_code)


@app.route('/applicants/add_applicants', methods=["GET", "POST"])
def add_applicants():
    if request.method == "POST":
        first_name = request.form.get("fn")
        last_name = request.form.get("ln")
        phone_number = request.form.get("pn")
        email = request.form.get("em")
        application_code = request.form.get("ac")
        data_manager.adding_new_applicant(
            first_name, last_name, phone_number, email, application_code)
        return redirect('/application')
    return render_template('add_aplicants.html')


if __name__ == '__main__':
    app.run(debug=True)
