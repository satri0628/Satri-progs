class UserExistingError(Exception):
    pass


class UserPasswordStrengthError(Exception):
    pass


class User:
    user_name = set()

    def __init__(self, username, password, email, number):
        self.u_userName = username
        self.u_password = password
        self.u_email = email
        self.u_number = number

        self.addUser()
        self.passwordValidate()

        print("✅ Account created successfully!")

    def addUser(self):
        if self.u_userName in User.user_name:
            raise UserExistingError("❌ User already exists.. try different username")
        else:
            User.user_name.add(self.u_userName)

    def passwordValidate(self):
        uc = lc = num = sc = 0

        for i in self.u_password:
            if i.isupper():
                uc += 1
            elif i.islower():
                lc += 1
            elif i.isdigit():
                num += 1
            else:
                sc += 1

        if len(self.u_password) < 8 or uc == 0 or lc == 0 or num == 0 or sc == 0:
            raise UserPasswordStrengthError("❌ Password must contain 8+ chars, uppercase, lowercase, number & special char")


def main():
    try:
        userName = input("Enter Your Username: ")
        password = input("Enter your Password: ")
        email = input("Enter your Email: ")
        number = input("Enter your Mobile Number: ")

        u = User(userName, password, email, number)

    except UserPasswordStrengthError as e:
        print(e)

    except UserExistingError as e:
        print(e)

    except Exception as e:
        print("❌ Something went wrong..", e)


if __name__ == "__main__":
    main()
