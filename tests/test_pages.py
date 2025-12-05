

from selene import browser, have

from Pages.registration_page import RegistrationPage
#Заполняю поля
def test_form_fill():
    registration_page = RegistrationPage()

    registration_page.open_page('https://demoqa.com/automation-practice-form')
    registration_page.fill_first_name('Artem')
    registration_page.fill_last_name('Shmakov')
    registration_page.fill_email('A.Shmakov@mail.ru')
    registration_page.fill_phone('1234567890')
    registration_page.click_sex()
    registration_page.type_fav_sibject('ma')
    registration_page.scroll_to_submit()
    registration_page.click_sports()
    registration_page.local_adress('Улица колотушкина 10')
    registration_page.fill_state('nc')
    registration_page.fill_city('d')
    registration_page.fill_date_of_birth()
    registration_page.upload_photo('test_files', 'photo.jpg')
    registration_page.click_submit_button()
    registration_page.verify_registration_data(
        'Artem Shmakov',
        'A.Shmakov@mail.ru',
        'Male',
        '1234567890',
        '28 January,2003',
        'Maths',
        'Sports',
        'photo.jpg',
        'Улица колотушкина 10',
        'NCR Delhi')


/