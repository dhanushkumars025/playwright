#Locators for Login

class Login:
    url = "http://10.10.12.54:9000/login"
    Email_locator =  '//*[@id="Login-Email"]'
    Password_locator = '//*[@id="Login-password"]'
    Login_locator = '//*[@id="form"]/div[5]/button/span'
    Flag_locator = '//*[@id="single-spa-application:@home/home"]/div/div/div/div[2]/div[3]/img'
    Logout_locator = '/html/body/div/div/ul/li' 

    NoticeBoard_locator = '[id=\"single-spa-application\\:\\@home\\/home\"]'
    Mousehover_locator = '//*[@id="single-spa-application:@home/home"]/div/div/div/div[2]/div[1]/img'