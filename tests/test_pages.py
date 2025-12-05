

from selene import browser, have

from models.user import User
from Pages.registration_page import RegistrationPage

def test_registration_form_high_level():
    user = User(
        concrete_name='Artem',
        concrete_surname='Shmakov',
        concrete_email='A.Shmakov@mail.ru',
        concrete_phone='1234567890',
        concrete_gender='Male',
        concrete_birth_day='28',
        concrete_birth_month='January',
        concrete_birth_year='2003',
        concrete_subject='Maths',
        concrete_hobby='Sports',
        picture_folder= 'test_files',
        picture_file= 'photo.jpg',
        concrete_address = 'Улица колотушкина 10',
        concrete_state = 'NCR',
        concrete_city = 'Delhi',


    )

    page = RegistrationPage()

    page.open_page()
    page.register_user(user)
    page.verify_registration_data(user)

#Заполняю поля
# def test_form_fill():
    #registration_page = RegistrationPage()

    # registration_page.open_page('https://demoqa.com/automation-practice-form')
    # registration_page.fill_first_name('Artem')
    # registration_page.fill_last_name('Shmakov')
    # registration_page.fill_email('A.Shmakov@mail.ru')
    # registration_page.fill_phone('1234567890')
    # registration_page.click_sex()
    # registration_page.type_fav_sibject('ma')
    # registration_page.scroll_to_submit()
    # registration_page.click_sports()
    # registration_page.local_adress('Улица колотушкина 10')
    # registration_page.fill_state('nc')
    # registration_page.fill_city('d')
    # registration_page.fill_date_of_birth()
    # registration_page.upload_photo('test_files', 'photo.jpg')
    # registration_page.click_submit_button()
    # registration_page.verify_registration_data(
    #     'Artem Shmakov',
    #     'A.Shmakov@mail.ru',
    #     'Male',
    #     '1234567890',
    #     '28 January,2003',
    #     'Maths',
    #     'Sports',
    #     'photo.jpg',
    #     'Улица колотушкина 10',
    #     'NCR Delhi')
    #

