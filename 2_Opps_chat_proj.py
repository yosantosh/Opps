class ChatHookup:
    def __init__(self):
        self.username=''
        self.password=''
        self.loggedin=False

        self.home()            # Why home is here : well when we create object this magic method __init__ automatically called so that why it will call home automatically

    def home(self):
        u_input = int(input("""
                            Yo I hope you are doing well,
                            1 : Press 1 to signup or register
                            2 : Press 2 to login
                            3 : Press 3 to post something
                            4 : Press 4 to find strange to chat
                            5 : Press any key to exit
                        
                             """))
        if u_input == 1:
            pass
        elif u_input == 2:
            pass
        elif u_input == 3:
            pass
        elif u_input == 4:
            pass
        else :
            exit()


chat_H = ChatHookup()