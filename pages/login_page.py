class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username = "input[name='username']"
        self.password = "input[name='password']"
        self.login_btn = "button[type='submit']"

    def navigate(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    def login(self, userid, pwd):
        self.page.fill(self.username, userid)
        self.page.fill(self.password, pwd)
        self.page.click(self.login_btn)
