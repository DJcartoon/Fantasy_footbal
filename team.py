from __future__ import annotations

from data_structures.referential_array import ArrayR
from enums import TeamGameResult, PlayerPosition
from player import Player
from typing import Collection, TypeVar
from data_structures.hash_table_linear_probing import LinearProbeTable
from data_structures.linked_list import LinkedList
from hashy_date_table import HashyDateTable
from data_structures.linked_queue import LinkedQueue

T = TypeVar("T")


class Team:
    def __init__(self, team_name: str, initial_players: ArrayR[Player], history_length: int) -> None:
        """
        Constructor for the Team class

        Args:
            team_name (str): The name of the team
            initial_players (ArrayR[Player]): The players the team starts with initially
            history_length (int): The number of `GameResult`s to store in the history

        Returns:
            None

        Complexity:
            Best Case Complexity:o(len(player positions) + len(players in intial player))
            Worst Case Complexity:o(len(player positions) + len(players in intial player))

            PART 1 
            - overal complexity of o(1)
            as just assigning variables pass through when creating class object to class variables, or 
            assigning data strutures 

            PART 2 
            - iterate through players postions overal complexity is o(len(player positions))

            PART 3 
            - iterate through the number of players in intial players o(len(players in intial player))

            therefore overal complexity is o(len(player positions) + len(players in intial player)), for both worst and best case
        """
        #PART 1
        self.name = team_name
        self.history = LinkedQueue()
        self.history_length = history_length

        self.players = LinearProbeTable()
        self.points = 0

        self.daily_post = HashyDateTable()


        #PART 2
        # each player position has acess to a linklist of players, the players positions themselves are in a stack
        for position in PlayerPosition: # creating each position into a linked list
            self.players[position.value]= LinkedList()

        #PART 3
        for player in initial_players:
            self.players[player.position.value].append(player)

        
        
       
        
        
            

    def add_player(self, player: Player) -> None:
        """
        Adds a player to the team.

        Args:
            player (Player): The player to add

        Returns:
            None

        Complexity:
            Best Case Complexity:O(len(key)) let len(key) = k, o(k)
            Worst Case Complexity:O(len(key) + N)) where n is the number of positions, o(k +N)
            n is the no of characters in the position name  , simfliy o(k+ N*m)

            - acesss the player position - stored in a linear hasing table (__getitem__ method)
            :complexity best: O(len(key)) first position is empty
            :complexity worst: O(len(key) + N*comp(str)), where N is
             the length of table so all the positions * the comparsion of the strings of the position names

            - complexity of appending to a linked list which is the the players stored at the position they play is o(1)
            - "player.position.value" is o(1) as just acessing the class varible of position in players class
            overall

            :complexity best: O(len(key)) first position is empty
            :complexity worst: O(len(key) + N*comp(str)), where N is number of postions  and comp is the string comparisions of the position names, we ignore this tho 
            making the simplified o(len(key) +N)
        """
        self.players[player.position.value].append(player)

    def remove_player(self, player: Player) -> None:
        """
        Removes a player from the team.

        Args:
            player (Player): The player to remove

        Returns:
            None

        Complexity:
            Best Case Complexity:o(k+N+p), k - length of the position name, N the number of postion, p the number of players
            Worst Case Complexity:o(k+N+p)
            - acess players list - complexity of o(k +N), N is the number of positions, k = len(key)
            - finding index is o(p), where p is the number of players in the list 
            - delete at index is o(1)
            so overal complexity is o(k+N+p)


        """
        
        index = self.players[player.position.value].index(player) # finding the index in linklist of player to remove
        self.players[player.position.value].delete_at_index(index)

    def get_players(self, position: PlayerPosition | None = None) -> Collection[Player]:
        """
        Returns the players of the team that play in the specified position.
        If position is None, it should return ALL players in the team.
        You may assume the position will always be valid.
        Args:
            position (PlayerPosition or None): The position of the players to return

        Returns:
            Collection[Player]: The players that play in the specified position
            held in a valid data structure provided to you within
            the data_structures folder.
            
            This includes the ArrayR, which was previously prohibited.

        Complexity:
            Best Case Complexity:o(p), just need to find and return the player if player is not none 
            Worst Case Complexity: o(l*p), if position none we need to return all the players 
            self.player is a linear probe table,
            p - number of  postions , l -> the number of players

        """
        
        if position != None:
            return self.players[position.value] # if no player position given retrun all players 
       
        all_players = LinkedList()
        for position in PlayerPosition:
            for player in self.players[position.value]:# iterate through the players to add them to all player to print
                all_players.append(player)

        return all_players
                
        
    def add_result(self, result: TeamGameResult) -> None:
        """
        Add the `result` to this `Team`'s history
        teamgameresult - class
        result is the element 
        Args:
            result (GameResult): The result to add
            
        Complexity:
            Best Case Complexity: o(1), for appending to the linklist the history data 
            Worst Case Complexity: o(1), if we need to sever a value its still o(1), since serving a value from a linked queue is o(1)
        """
        self.history.append(result)
        if len(self.history) > self.history_length :
            self.history.serve()
        
        self.points += result.value

    def get_history(self) -> Collection[TeamGameResult] | None:
        """
        Returns the `GameResult` history of the team.
        If the team has played less than this team's `history_length`,
        return all the result of all the games played so far.

        For example:
        If a team has only played 4 games and they have:
        Won the first, lost the second and third, and drawn the last,
        the result should be a container with 4 objects in this order:
        [GameResult.WIN, GameResult.LOSS, GameResult.LOSS, GameResult.DRAW]

        If this method is called before the team has played any games,
        return None the reason for this is explained in the specification.

        Returns:
            Collection[GameResult]: The most recent `GameResult`s for this team
            or
            None if the team has not played any games.

        Complexity:
            Best Case Complexity:o(1)
            Worst Case Complexity:o(n)
            n - number of weeks 
            -finding the len of history is o(1), so none is return 
            -otherwise self.history is return which is also o(n) which is the number of weeks  returns the outcomes for the the updated past week 
        """
        if len(self.history) == 0:
            return None
        
        return self.history
    
    def make_post(self, post_date: str, post_content: str) -> None:
        """
        Publish a team blog `post` for a particular `post_date`.
       
        A `Team` can have one published post per day. Any duplicate
        posts should overwrite the original post for that day.
        
        Args:
            `post_date` (`str`) - The date of the post
            `post_content` (`str`) - The content of the post
        
        Returns:
            None

        Complexity:
            Best Case Complexity:O(1)
            Worst Case Complexity:O(1)
            considering that a team can only post once a day and each date is its separte key 
            they cannot be a collision so the best and worst complexity is o(1) as according to the hash date table it takes a complexity of o(1) to hash these values 
        """
        self.daily_post[post_date] = post_content
        

    def __len__(self) -> int:
        """
        Returns the number of players in the team.

        Complexity:
        p - number of  postions , l -> the number of players

            Best Case Complexity:o(p), just need to find and return the player if player is not none 
            Worst Case Complexity:o(l*p), if position none we need to return all the players 
        """
        return len(self.get_players())

    def __str__(self) -> str:
        """
        Optional but highly recommended.

        You may choose to implement this method to help you debug.
        However your code must not rely on this method for its functionality.

        Returns:
            str: The string representation of the team object.

        Complexity analysis not required.
        """
        return f"{self.name}"

    def __repr__(self) -> str:
        """Returns a string representation of the Team object.
        Useful for debugging or when the Team is held in another data structure.
        """
        return str(self)

    def __lt__(self, other):
        """
        using a magic function to override the less than function when sorting the teams in leaderboard
        best complexity : o(1)
        worst complexity : o(1)
        since only if the points are the same  we compare the names otherwise,we compare the points  to order  
        """
        # compare points of both teams
        if self.points != other.points:
            return self.points > other.points
        
        # considering exceptions 
        if (self.name == other.name):
            raise Exception("the name team is being compared")

        # if points are same compare names 
        return self.name < other.name