from seleniumbase import BaseCase
from Locators import School_login_locators
from Data import School_login_data
import pyautogui


class Testlogin(BaseCase):
    def test_login(self):
        self.open(School_login_data.School_data().url)
        self.type(School_login_locators.Login_School().Email_locator, School_login_data.School_data().Email)
        self.type(School_login_locators.Login_School().Password_locator, School_login_data.School_data().password)
        self.click(School_login_locators.Login_School().Login_locator)
        # self.click(School_login_locators.Login_School().Logout_locator)
        
    def test_studentInfo(self):
        self.test_login()
        self.click(School_login_locators.Login_School().StudentInfo_Menu_locator)
        self.click(School_login_locators.Login_School().StudentAdmission_locator)
        self.click(School_login_locators.Login_School().AdmissionForm_locator)
        self.type(School_login_locators.Login_School().StudentName_locator, School_login_data.School_data().Student_Name)
        self.click(School_login_locators.Login_School().StudentGender_locator)
        pyautogui.press("enter")
        self.type(School_login_locators.Login_School().StudentDOB_locator, School_login_data.School_data().Student_DOB)
        self.click(School_login_locators.Login_School().StudentSTD_locator)
        self.click(School_login_locators.Login_School().VI_STD_locator)
        self.click(School_login_locators.Login_School().StudentLang_locator)
        self.click(School_login_locators.Login_School().TamilLang_locator)
        self.type(School_login_locators.Login_School().Student_Email_locator, School_login_data.School_data().Student_Email)
        self.type(School_login_locators.Login_School().StudentMobNo_locator, School_login_data.School_data().Student_MobNo)
        
        
        
