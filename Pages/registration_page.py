from pathlib import Path

from selene import browser, by, command, have


class RegistrationPage:
    def __init__(self):
        self.day_of_birth = browser.element('.react-datepicker__day--028')
        self.month_of_bitth = browser.element('.react-datepicker__month-select')
        self.first_name = browser.element('#firstName')
        self.last_name = browser.element('#lastName')
        self.email = browser.element('#userEmail')
        self.sex = browser.element(by.text('Male'))
        self.phone =  browser.element('#userNumber')
        self.fav_sibject = browser.element('#subjectsInput')
        self.scroll = browser.element('#submit')
        self.sports = browser.element('label[for="hobbies-checkbox-1"]')
        self.adress1 = browser.element('#currentAddress')
        self.state_button = browser.element('#state')
        self.state_field = browser.element('#react-select-3-input')
        self.city_button = browser.element('#city')
        self.city_field = browser.element('#react-select-4-input')
        self.date_of_birth = browser.element('#dateOfBirthInput')
        self.year_of_birth = browser.element('.react-datepicker__year-select')
        self.submit_button = browser.element('#submit')



    def fill_first_name(self, name):
        self.first_name.type(name)
        return self

    def fill_last_name(self, surname):
        self.last_name.type(surname)
        return self

    def fill_email(self, email):
        self.email.type(email)
        return self

    def click_sex(self):
        self.sex.click()
        return self

    def fill_phone(self, phone):
        self.phone.type(phone)
        return self

    def type_fav_sibject(self, subject):
        self.fav_sibject.type(subject).press_enter()
        return self

    def scroll_to_submit(self):
        self.scroll.perform(command.js.scroll_into_view)

    def click_sports(self):
        self.sports.click()
        return self

    def local_adress(self, adress1):
        self.adress1.type(adress1)
        return self

    def fill_state(self, state):
        self.state_button.click()
        self.state_field.type(state).press_enter()
        return self

    def fill_city(self, city):
        self.city_button.click()
        self.city_field.type(city).press_enter()
        return self
    
    def fill_date_of_birth(self):
        self.date_of_birth.click()
        self.year_of_birth.click().element(by.text('2003')).click()
        self.month_of_bitth.click().element(by.text('January')).click()
        self.day_of_birth.click()

    def upload_photo(self, folder, filename):
        browser.element('#uploadPicture').set_value(str(Path(__file__).parent.parent.joinpath(folder, filename).resolve()))
        return self

    def click_submit_button(self):
        self.submit_button.click()
        return self

    def open_page(self, link):
        browser.open(link)
        return self

    def verify_registration_data(self, name, email, sex, phone, date_of_birth, subject, hobby, photo, local_adress, global_adress):
        browser.all('.modal-body tr td:last-child').should(have.texts(name, email, sex, phone, date_of_birth, subject, hobby, photo, local_adress, global_adress))







