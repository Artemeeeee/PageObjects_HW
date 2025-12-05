from pathlib import Path

from platformdirs import user_runtime_dir
from selene import browser, by, command, have


class RegistrationPage:
    def __init__(self):
        self.day_of_birth = browser.element('.react-datepicker__day--028')
        self.first_name = browser.element('#firstName')
        self.last_name = browser.element('#lastName')
        self.email = browser.element('#userEmail')
        self.phone =  browser.element('#userNumber')
        self.fav_sibject = browser.element('#subjectsInput')
        self.scroll = browser.element('#submit')
        self.adress1 = browser.element('#currentAddress')
        self.state_button = browser.element('#state')
        self.state_field = browser.element('#react-select-3-input')
        self.city_button = browser.element('#city')
        self.city_field = browser.element('#react-select-4-input')
        self.submit_button = browser.element('#submit')

    def open_page(self):
        browser.open('https://demoqa.com/automation-practice-form')
        return self

    def register_user(self, user):

        self.first_name.type(user.concrete_name)
        self.last_name.type(user.concrete_surname)
        self.email.type(user.concrete_email)
        browser.all('.custom-control-label').element_by(have.exact_text(user.concrete_gender)).click()
        self.phone.type(user.concrete_phone)
        #дата рождения
        browser.element('#dateOfBirthInput').click()
        'год'
        browser.element('.react-datepicker__year-select').click()
        browser.all('.react-datepicker__year-select option').element_by(
            have.exact_text(user.concrete_birth_year)
        ).click()
        'месяц'
        browser.element('.react-datepicker__month-select').click()
        browser.all('.react-datepicker__month-select option').element_by(
            have.exact_text(user.concrete_birth_month)
        ).click()
        'день'
        browser.all('.react-datepicker__day').element_by(
            have.exact_text(str(int(user.concrete_birth_day)))
        ).click()
        self.scroll.perform(command.js.scroll_into_view)
        self.fav_sibject.type(user.concrete_subject).press_enter()
        browser.all('.custom-control-label').element_by(have.text(user.concrete_hobby)).click()
        browser.element('#uploadPicture').set_value(
            str(Path(__file__).parent.parent.joinpath(user.picture_folder, user.picture_file).resolve()))
        self.adress1.type(user.concrete_address)
        self.state_button.click()
        self.state_field.type(user.concrete_state).press_enter()
        self.city_button.click()
        self.city_field.type(user.concrete_city).press_enter()


        self.submit_button.click()
        return self

    def verify_registration_data(self, user):
        summ_table = browser.element('.table-responsive')

        summ_table.should(have.text(f'{user.concrete_name} {user.concrete_surname}'))
        summ_table.should(have.text(user.concrete_email))
        summ_table.should(have.text(user.concrete_gender))
        summ_table.should(have.text(user.concrete_phone))
        summ_table.should(have.text(f'{int(user.concrete_birth_day)} {user.concrete_birth_month},{user.concrete_birth_year}'))
        summ_table.should(have.text(user.concrete_subject))
        summ_table.should(have.text(user.concrete_hobby))
        summ_table.should(have.text(user.picture_file))
        summ_table.should(have.text(user.concrete_address))
        summ_table.should(have.text(f'{user.concrete_state} {user.concrete_city}'))


    #def verify_registration_data(self, name, email, sex, phone, date_of_birth, subject, hobby, photo, local_adress, global_adress):
        #browser.all('.modal-body tr td:last-child').should(have.texts(name, email, sex, phone, date_of_birth, subject, hobby, photo, local_adress, global_adress))







