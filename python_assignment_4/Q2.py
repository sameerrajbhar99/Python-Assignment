# Q2.Create a class Book with the following attributes.
#title,author,list of reviews 
# and add methods to :
# add a new review, count review, display all reviews

class Book:
    def __init__(self,title,author):
        self.title = title
        self.author = author
        self.reviews = [] #list of review

    def add_new_review(self,review): #add new review
        self.reviews.append(review)

    def count_reviews(self): #count review
        return len(self.reviews)
    
    def display_all_reviews(self): #display all reviews
        print(self.reviews)
    
book1 = Book("A good man","sameer rajbhar")

book1.add_new_review("good")
book1.add_new_review("very practical tips")

print("total reviews:",book1.count_reviews())

book1.display_all_reviews()