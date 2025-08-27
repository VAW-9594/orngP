import pytest

from pageObjects.Login_Page import Login_Page_Class
from pageObjects.Search_EmployeeS_page import Search_Employee_Page
from utlities.readconfig import ReadConfig




@pytest.mark.usefixtures("driver_setup")
class Test_OrangeHRM_Search_Employee_007:
    driver = None
    Search_url = ReadConfig.get_search_url()
    username = ReadConfig.get_username()
    password = ReadConfig.get_password()


    def test_OrangeHRM_Search_Employee_007(self):
        self.se = Search_Employee_Page(self.driver)
        self.se.enter_username(self.username)
        self.se.enter_password(self.password)
        self.se.click_login_button()

        self.se.Click_PIM()
        self.se.Enter_S_Name("joy")
        self.se.Employee_id_S("0322")
        self.se.Search_Button()

        if self.se.Found_S_Employee():
            self.driver.save_screenshot(".\\Screenshots\\test_OrangeHRM_Search_Employee_007.png")
            assert True
        else:
            self.driver.save_screenshot(".\\Screenshots\\test_OrangeHRM_Search_Employee_007.png")
            assert False

        # print(self.se.Found_S_Employee())
        # if self.se.Found_S_Employee() == "Successfully Saved":
        #     self.driver.save_screenshot(".\\Screenshots\\test_OrangeHRM_Search_Employee_007.png")
        #     assert True
        # else:
        #     self.driver.save_screenshot(".\\Screenshots\\test_OrangeHRM_Search_Employee_007.png")
        #     assert False



