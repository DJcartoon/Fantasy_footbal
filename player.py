from __future__ import annotations
from enums import PlayerPosition
from data_structures import  LinearProbeTable


# Do not change the import statement below
# If you need more modules and classes from datetime, do not use
# separate import statements. Use them from datetime like this:
# datetime.datetime, or datetime.date, etc.
import datetime 


class Player:

    def __init__(self, name: str, position: PlayerPosition, age: int) -> None:
        """
        Constructor for the Player class

        Args:
            name (str): The name of the player
            position (PlayerPosition): The position of the player
            age (int): The age of the player

        Complexity:
            Best Case Complexity:o(1)
            Worst Case Complexity:o(1)
            assuming that when we are getting the current year the complexity is o(1) the 
            rest of this function sets the functions to the class variables finding the year borne 
            is also o(1) since its a simple algebric expersion. Only calling the self.reset function 
            has a complexity of o(keys in statistics). So the max and min complexity will the the same in the 
            function which is the o(keys in statistics) assuming at this when the player is intiallisied they 
            have no stats they complexity for both min and max will be o(1) since the len(keys in statistics)
             will be 0. if the statistics are added later in the game it should affect this complexity as the 
             __inti__ function incialise the object. giving a complexity of o(1) for both min and max.
        """
        self.name = name
        # finding player year born
        year = datetime.datetime.now().year
        
        self.age = year - age
        self.position = position

        self.goals = 0

        # setup stats 
        self.statistics =  LinearProbeTable()

        self.reset_stats # o(keys in statistics)
        

    def reset_stats(self) -> None:
        """
        Reset the stats of the player.
        
        This doesn't delete the existing stats, but resets them to 0.
        I.e. all stats that were previously set should still be available, with a value of 0.

        Complexity:
            where N is the length of the whole table, number statistics, the number of statics
            keys in statistics - s , len(key) -k
            Best Case Complexity: o(len(keys in statistics))*(o(len(key)))- o(k*s)
            worst Case Complexity:o(o(len(keys in statistics))*(o(len(key)+ N*comp(str))))- o(k*(s +N)) ignore the cost of comp (comparision)
            


            the for loop 
            Best Case Complexity:               o(len(keys in statistics))
            Worst Case Complexity:               o(len(keys in statistics))
            let n be the number of keys in statistics, therefore the max and minum complexity will 
            have to run through the whole for loop each time for reset so the complexity is o(n) where
            o(len(keys in statistics)) if there are no keys then the minimum will be o(0) the function will 
            not run as there are no keys for the loop to iterate over.  

            "self.statistics[key]" uses the get and set function in the linear probe table datastructure, 
            both of these function have the complexity of the linear probeing function. The linear probe function complexity is 
                :complexity best: O(hash(key)) first position is empty
                :complexity worst: O(hash(key) + N*comp(str)) when we've searched the entire table
                        where N is the tablesize
                hash(key) has a complexity of  o(len(key)). 

                Therefore the overall complexity is 
                 best: o(len(keys in statistics))*(o(len(key)))
                 worst o(o(len(keys in statistics))*(o(len(key)+ N*comp(str))))- where N is the length of the whole table
            assuming o(comp(str)) is o
            
        """

        for key in self.statistics.keys():
            self.statistics[key] = 0
        
    def __setitem__(self, statistic: str, value: int) -> None:
        """
        Set the given value for the given statistic for the player.

        Args:
            statistic (string): The key of the stat
            value (int): The value of the stat

        Complexity:
            where N is the length of the whole table, number statistics, the number of statics
            keys in statistics - s , len(key) -k
            Best Case Complexity: O(len(key)) -> o(k) where k is the length of key 
            worst Case Complexity: O(len(key) + N*comp(str)) ->ignore cost of comparsion comp -> o(k+N)
    
            the function uses the magic function _getitem_ and _setitem_ which 
            have the same complexity of the linear probing function 
            therefore they have the complexity of the linear probeing function.
             
               The linear probe function complexity is 
                :complexity best: O(hash(key))
                :complexity worst: O(hash(key) + N*comp(str)) where N is the lenght of the whole table, which is the 
                number of statistics
                the worst case complexity takes the fact that we need to compare each value in the whole table until we reach the end

                where hash(key) has the complexity of len(key)
                therefore the overall complexity is 
                :complexity best: O(len(key))
                :complexity worst: O(len(key) + N*comp(str))
        """
        self.statistics[statistic] = value

    def __getitem__(self, statistic: str) -> int:
        """
        Get the value of the player's stat based on the passed key.

        Args:
            statistic (str): The key of the stat

        Returns:
            int: The value of the stat

        Complexity:
        where N is the length of the whole table, number statistics, the number of statics
            keys in statistics - s , len(key) -k
            Best Case Complexity: O(len(key)) - o(k)
            Worst Case Complexity: O(len(key) + N*comp(str))- o(k +N)


            this function uses the magic function of setitem from the linear probing table which has the complexity of 
            :complexity best: O(hash(key))
            :complexity worst: O(hash(key) + N*comp(str))
            where n is the length of the table. Therefore the overal complexity for best and worst case is the same 
            where hash(key) has the complexity of len(key )

        """
        return self.statistics[statistic] 

    def get_age(self) -> int:
        """
        Get the age of the player

        Returns:
            int: The age of the player

        Complexity:
            Best Case Complexity:o(1)
            Worst Case Complexity:o(1)
            Assuming that the datetime  function has a complexity of o(1) as we 
            just set the datatime function to the variable year to find the age of the 
            player which we return via doing " year - self.age" which is also o(1) making 
            this function overal o(1).

        """
        year = datetime.datetime.now().year
        
        return year - self.age

    def __str__(self) -> str:
        """
        Optional but highly recommended.

        You may choose to implement this method to help you debug.
        However your code must not rely on this method for its functionality.

        Returns:
            str: The string representation of the player object.

        Complexity Analysis not required.
        """
        return f"{self.name}"

    def __repr__(self) -> str:
        """ String representation of the Player object.
        Useful for debugging or when the Player is held in another data structure.
        """
        return str(self)
