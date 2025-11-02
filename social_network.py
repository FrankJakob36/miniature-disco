class Person:
    def __init__(self,name):
        self.name=name
        self.friends = [] #List of connected people

    def add_friend(self, other_person):
        #Connect friend to other friend

        if other_person not in self.friends:
            self.friends.append(other_person)


#Individuals

Jimmy= Person("Jimmy")

John= Person("John")

print(Jimmy.name) #Jimmy
Jimmy.add_friend(John)
print(Jimmy.friends[0].name)
pass
'''
    A class representing a person in a social network.
    Attributes:
        name (str): The name of the person.
        friends (list): A list of friends (Person objects).
    Methods:
        add_friend(friend): Adds a friend to the person's friend list.
   '''
    
pass # Delete this line to implement the Person class


class SocialNetwork:
    def __init__(self):
        self.persons= {}

    def add_person(self, name):
        """Add a new person to the network"""
        if name not in self.persons:
            self.persons[name]=Person(name)

    def add_friendship(self, person1_name, person2_name):
        """ Add a friendship between two persons"""
        if person1_name in self.persons and person2_name in self.persons:
            person1 = self.persons[person1_name]
            person2 = self.persons[person2_name]

            person1.add_friend(person2)
            person2.add_friend(person1)
        elif person1_name not in self.persons:
            print(f"This person {person1_name} doesn't exist! Cannot Proceed.")
        elif person2_name not in self.persons:
            print(f"This person {person2_name} doesn't exist!Cannot Proceed")

    def print_network(self):
        for person in self.persons.values():
            
            friend_names=[]
            for friend in person.friends:
                friend_names.append(friend.name)

                friends_str= ", " .join(friend_names)

                print(f"{person.name} is friends with: {friends_str}")





# Test your code here

network = SocialNetwork()

# Add people
network.add_person("Alex")
network.add_person("Jordan") 
network.add_person("Morgan")
network.add_person("Taylor")
network.add_person("Casey")
network.add_person("Riley")

# Create friendships
network.add_friendship("Alex", "Jordan")
network.add_friendship("Alex", "Morgan")
network.add_friendship("Jordan", "Taylor")
network.add_friendship("Morgan", "Casey")
network.add_friendship("Taylor", "Riley")
network.add_friendship("Casey", "Riley")
network.add_friendship("Morgan", "Riley")
network.add_friendship("Alex", "Taylor")

# Test edge case (person doesn't exist)
network.add_friendship("Jordan", "Johnny") # "Friendship not created. Johnny doesn't exist!"

# Print the final network
network.print_network()



