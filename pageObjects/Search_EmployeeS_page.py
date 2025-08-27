from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pageObjects.Add_Employee_Page import Add_Employee_Page
from pageObjects.Login_Page import Login_Page_Class
from pageObjects.Add_Employee_Page import Add_Employee_Page

class Search_Employee_Page(Login_Page_Class):

    Enter_name_xpath = "/html[1]/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[2]/form[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/input[1]"
    Employee_id_xpath = "/html[1]/body[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/div[2]/form[1]/div[1]/div[1]/div[2]/div[1]/div[2]/input[1]"
    click_Search_Button_Xpath = "//button[@type='submit']"
    found_Employee = "//div[contains(text(),'0322')]"
    click_pim_xpath = "//span[normalize-space()='PIM']"

    def Click_PIM(self):
        self.wait.until(expected_conditions.visibility_of_element_located((By.XPATH, self.click_pim_xpath)))
        self.driver.find_element(By.XPATH, self.click_pim_xpath).click()


    def Enter_S_Name(self,S_name):
        self.wait.until(expected_conditions.visibility_of_element_located((By.XPATH,self.Enter_name_xpath)))
        self.driver.find_element(By.XPATH,self.Enter_name_xpath).clear()
        self.driver.find_element(By.XPATH,self.Enter_name_xpath).send_keys(S_name)

    def Employee_id_S(self,S_id):
        self.wait.until(expected_conditions.visibility_of_element_located((By.XPATH, self.Employee_id_xpath)))
        self.driver.find_element(By.XPATH, self.Employee_id_xpath).clear()
        self.driver.find_element(By.XPATH, self.Employee_id_xpath).send_keys(S_id)


    def Search_Button(self):
        self.wait.until(expected_conditions.visibility_of_element_located((By.XPATH, self.click_Search_Button_Xpath)))
        self.driver.find_element(By.XPATH, self.click_Search_Button_Xpath).click()

    def Found_S_Employee(self):
        try:
            element = WebDriverWait(self.driver, 10, 0.2).until(
                expected_conditions.visibility_of_element_located((By.XPATH, self.found_Employee))
            )
            self.driver.execute_script("arguments[0].scrollIntoView();", element)
            return True  # Success
        except:
            return False  # Failed

    # def Found_S_Employee(self, found_Employee=None):
    #     try:
    #         self.driver.execute_script("arguments[0].scrollIntoView();", found_Employee)
    #         WebDriverWait(self.driver, 10,0.2).until(expected_conditions.visibility_of_element_located((By.XPATH, self.found_Employee)))
    #         return self.driver.find_element(By.XPATH, self.found_Employee) # Success
    #     except:
    #         return "Failed"
    #


