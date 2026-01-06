#Mini Project - OOP Chat system 
# Let's create a Chat System using OOPS concepts. We have to create classes:
# User, Message, ChatRoom
# And we have to implement function:
# sending messages 
# viewing chat history 
# user joining and leaving the chatroom

# User Class
class User:
    def __init__(self, name):
        self.name = name


# Message Class
class Message:
    def __init__(self, sender, content):
        self.sender = sender
        self.content = content

#ChatRoom class
class ChatRoom:
    def __init__(self):
        self.users = []          # list of users
        self.chat_history = []   # list of messages

    # user joining the chatroom
    def add_user(self, user):
        self.users.append(user)

    # user leaving the chatroom
    def remove_user(self, user):
        self.users.remove(user)

    # sending message
    def send_message(self, message):
        self.chat_history.append(message)

    # viewing chat history
    def view_history(self):
        for msg in self.chat_history:
            print(msg.sender.name + ": " + msg.content)


chat = ChatRoom()

u1 = User("Aadarsh")
u2 = User("Shanu")

chat.add_user(u1)
chat.add_user(u2)

m1 = Message(u1, "Hello!")
m2 = Message(u2, "Hi!")

chat.send_message(m1)
chat.send_message(m2)

chat.view_history()


chat.remove_user(u1)
chat.remove_user(u2)
