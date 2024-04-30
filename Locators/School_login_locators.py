
class Login_School:

    Email_locator = '//*[@id="single-spa-application:@login/login"]/login-root/login-login/div/div[3]/div/form/div[2]/div[2]/nz-form-item/nz-form-control/div/div/input'

    Password_locator = '//*[@id="single-spa-application:@login/login"]/login-root/login-login/div/div[3]/div/form/div[3]/nz-form-item/nz-form-control/div/div/nz-input-group/input'
    
    Login_locator = '//*[@id="single-spa-application:@login/login"]/login-root/login-login/div/div[3]/div/form/div[3]/div[3]/button'
    
    Headertitle_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-header/div/div[1]'

    Logout_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-sider/div/div/ul/li[7]/span/span[2]'
    
#Student Information Locators:

    StudentInfo_Menu_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-sider/div/div/ul/li[3]/span/span[2]'
    
    StudentAdmission_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-content/admin-students-information/div/ul/a'
    
    AdmissionForm_locator = '//*[@id="cdk-overlay-18"]/div/ul/li[1]/span'
    
    StudentName_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-content/admin-students-information/admin-admission-form/div/form/div[1]/div[2]/div/div[1]/nz-form-item/nz-form-control/div/div/input'
    
    StudentGender_locator = '//*[@id="gender"]/nz-select-top-control/nz-select-search/input'
    
    StudentDOB_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-content/admin-students-information/admin-admission-form/div/form/div[1]/div[2]/div/div[3]/nz-form-item/nz-form-control/div/div/nz-date-picker/div/input'
    
    StudentSTD_locator = '//*[@id="standard"]/nz-select-top-control/nz-select-search/input'
    
    VI_STD_locator = '//*[@id="cdk-overlay-20"]/nz-option-container/div/cdk-virtual-scroll-viewport/div[1]/nz-option-item[4]/div'
    
    StudentLang_locator = '//*[@id="language"]/nz-select-top-control/nz-select-search/input'
    
    TamilLang_locator = '//*[@id="language"]/nz-select-top-control/nz-select-search/input'
    
    Student_Email_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-content/admin-students-information/admin-admission-form/div/form/div[1]/div[2]/div/div[6]/nz-form-item/nz-form-control/div/div/input'
    
    StudentMobNo_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-content/admin-students-information/admin-admission-form/div/form/div[1]/div[2]/div/div[7]/nz-form-item/nz-form-control/div/div/input'
    
#Sibling Details    
    OtherSchool_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-content/admin-students-information/admin-admission-form/div/form/div[3]/div/div[1]/nz-form-item/nz-form-control/div/div/nz-radio-group/label[2]/span[1]/input'
    
    SibName_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-content/admin-students-information/admin-admission-form/div/form/div[3]/div/div[2]/nz-form-item/nz-form-control/div/div/input'
   
    SibSTD_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-content/admin-students-information/admin-admission-form/div/form/div[3]/div/div[3]/nz-form-item/nz-form-control/div/div/input'
    
#Parent Details
    
    StudentRelation_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-content/admin-students-information/admin-admission-form/div/form/div[5]/div/div[2]/div[2]/div/div[1]/nz-form-item/nz-form-control/div/div/nz-select/nz-select-top-control/nz-select-search/input'
    
    Father_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-content/admin-students-information/admin-admission-form/div/form/div[3]/div/div[3]/nz-form-item/nz-form-control/div/div/input'
    
    FatherName_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-content/admin-students-information/admin-admission-form/div/form/div[5]/div/div[2]/div[2]/div/div[2]/nz-form-item/nz-form-control/div/div/input'
    
    FatherOccupation_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-content/admin-students-information/admin-admission-form/div/form/div[5]/div/div[2]/div[2]/div/div[4]/nz-form-item/nz-form-control/div/div/input'
    
    AnnualIncome_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-content/admin-students-information/admin-admission-form/div/form/div[5]/div/div[2]/div[2]/div/div[5]/nz-form-item/nz-form-control/div/div/input'
    
#Contact Details

    MailID_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-content/admin-students-information/admin-admission-form/div/form/div[5]/div/div[4]/div[1]/nz-form-item/nz-form-control/div/div/input'
    
    ContactNo_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-content/admin-students-information/admin-admission-form/div/form/div[5]/div/div[4]/div[2]/nz-form-item/nz-form-control/div/div/input'
    
    AlterContactNo_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-content/admin-students-information/admin-admission-form/div/form/div[5]/div/div[4]/div[3]/nz-form-item/nz-form-control/div/div/input'
    
    Address1_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-content/admin-students-information/admin-admission-form/div/form/div[5]/div/div[4]/div[4]/nz-form-item/nz-form-control/div/div/input'
    
    Address2_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-content/admin-students-information/admin-admission-form/div/form/div[5]/div/div[4]/div[5]/nz-form-item/nz-form-control/div/div/input'
    
    Pincode_locator = '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-content/admin-students-information/admin-admission-form/div/form/div[5]/div/div[4]/div[6]/nz-form-item/nz-form-control/div/div/input'
    
    State_locator =  '//*[@id="single-spa-application:@admin/admin"]/admin-root/admin-admin/nz-layout/nz-layout/nz-content/admin-students-information/admin-admission-form/div/form/div[5]/div/div[4]/div[7]/nz-form-item/nz-form-control/div/div/nz-select/nz-select-top-control/nz-select-search/input' 
    