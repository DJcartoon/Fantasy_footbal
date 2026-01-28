from __future__ import annotations
from data_structures.array_set import ArraySet
from data_structures.referential_array import ArrayR
from data_structures.array_list import ArrayList
from enums import TeamGameResult
from game_simulator import GameSimulator, GameSimulationOutcome
from dataclasses import dataclass
from team import Team
from data_structures.array_sorted_list import ArraySortedList


@dataclass
class Game:
    """
    Simple container for a game between two teams.
    Both teams must be team objects, there cannot be a game without two teams.

    Note: Python will automatically generate the init for you.
    Use Game(home_team: Team, away_team: Team) to use this class.
    See: https://docs.python.org/3/library/dataclasses.html

    Do not make any changes to this class.
    """
    home_team: Team = None
    away_team: Team = None


class WeekOfGames:
    """
    Simple container for a week of games.

    A fixture must have at least one game.
    """

    def __init__(self, week: int, games: ArrayR[Game] | ArrayList[Game]) -> None:
        """
        Container for a week of games.

        Args:
            week (int): The week number.
            games (ArrayR[Game]): The games for this week.
        
        No complexity analysis is required for this function.
        Do not make any changes to this function.
        """
        self.games = games
        self.week: int = week

    def __iter__(self):
        """
        Complexity:
            Best Case Complexity: o(1)
            Worst Case Complexity:o(1)

            just returning self so it is o(1) fro best and worst case"""
        
        return self

    def __next__(self):
        """
        Complexity:
            Best Case Complexity:o(1)
            Worst Case Complexity:o(1)
            len(self.games) is o(1), the frist thing we do in this function is the comparision statement which is o(1)
            then if the week has not nott reach the end of the season we find the cyrrent game which is o(1)
            go to the next week and return the current game these are simple arthimethic functions therefore the best complecity 
            is o(1) which rasies the stopIteration and the worst is also o(1) where the current_game is returned.
        """
        if self.week > len(self.games):
            raise StopIteration
        else:
            current_game =self.games[self.week-1]
            self.week +=1
            return current_game


class Season:

    def __init__(self, teams: ArrayR[Team] | ArrayList[Team]) -> None:
        """
        Initializes the season with a schedule.

        Args:
            teams (ArrayR[Team]): The teams played in this season.

        Complexity:
            n is the number of teams in a season
            Best Case Complexity:O(N^2)
            Worst Case Complexity:O(N^2)
            both the worst and best case complexity is the same in this case,
            where assigning leaderboard as 0 is o(1)
            assigning teams is also o(1)
            while generating a schedual is o(n^2) where n is the number of teams in a season.
        """
        self.teams = teams
        self.leaderboard =  ArraySortedList()

        for i in range(len(self.teams)):
            self.teams[i].goals = 0 
            self.leaderboard.add(self.teams[i])

        self.schedule = self._generate_schedule()
   

    def _generate_schedule(self) -> ArrayList[ArrayList[Game]]:
        """
        Generates a schedule by generating all possible games between the teams.

        Return:
            ArrayList[ArrayList[Game]]: The schedule of the season.
                The outer array is the weeks in the season.
                The inner array is the games for that given week.

        Complexity:
            Best Case Complexity: O(N^2) where N is the number of teams in the season.
            Worst Case Complexity: O(N^2) where N is the number of teams in the season.
        
        Do not make any changes to this function.
        """
        num_teams: int = len(self.teams)
        weekly_games: ArrayList[ArrayList[Game]] = ArrayList()
        flipped_weeks: ArrayList[ArrayList[Game]] = ArrayList()
        games: ArrayList[Game] = ArrayList()

        # Generate all possible matchups (team1 vs team2, team2 vs team1, etc.)
        for i in range(num_teams):
            for j in range(i + 1, num_teams):
                games.append(Game(self.teams[i], self.teams[j]))

        # Allocate games into each week ensuring no team plays more than once in a week
        week: int = 0
        while games:
            current_week: ArrayList[Game] = ArrayList()
            flipped_week: ArrayList[Game] = ArrayList()
            used_teams: ArraySet = ArraySet(len(self.teams))

            week_game_no: int = 0
            for game in games:
                if game.home_team.name not in used_teams and game.away_team.name not in used_teams:
                    current_week.append(game)
                    used_teams.add(game.home_team.name)
                    used_teams.add(game.away_team.name)

                    flipped_week.append(Game(game.away_team, game.home_team))
                    games.remove(game)
                    week_game_no += 1

                    

            weekly_games.append(current_week)
            flipped_weeks.append(flipped_week)
            week += 1

        for flipped_week in flipped_weeks:
            weekly_games.append(flipped_week)
        
        return weekly_games

    def simulate_season(self) -> None:
        """
        Simulates the season.

        Complexity:
            Assume GameSimulator.simulate() is O(1)
            Remember to define your variables in your complexity.
            let number of weeks be w 
            let number of games in a week be g 
            where m is the number of players on a team
             for team one let the len(string) be s1 and len(string) for team 2 be s2
            n is the number of teams
            Best Case Complexity:o(w*s)
            Worst Case Complexity:o(m*n)+o(s1*s2+ n)-> cost of comparsion of strings can be ignored o(m*n)*o(w*s)

            Part  1:
            for week in season:
                for game_to_play in week:
            let number of weeks be w 
            let number of games in a week be g 
            overal over complexity for best case and worst case is o(w*s)
            

            part 2:
            just updating team reslut has an overal complexity of o(1)
            best case :o(1), team has no goals 
            worst case: o(n), team is at the end of the leader board so need to iterated through all the teams on the leadeboard, n is the number of teams 
            part 4:
                best:o(1)
                worst(m*n)
                - best case complexity is that the if statment dosen't run since the number of goals is 0, in that
                case the complexity will only be the cost of comparision o the int number of goals with 0, so it will
                be o(1)

                - worst case complexity: 
                    
                    -the worst case is if the player scored a goal last so the program will
                    iterate though the whole list of goal scorer o(m), where m is the number of players on a team 
                 
                    -will need to iterate through the players in the team to check if if the player scored a goal 
                    the overal complexity is o(n), where n is the number of players who scored a goal 

                    since this is an internal for loop the overal complexity of this part is o(m *n)


            part 3: 
            best case and worst case is o(1) just updating team results 
                part 4b: 
                best: o(1), the team has the lowest score so inserting at end 
                worst :o(s1*s2+ nt),nt is the number of teams. comparing team names highest same points and comparing the team names
                
                    - adding data to the leaderboard which is a array sorted list is 
                    best: o(comp) where comp is the cost of comparision of the points which is an integer so it will be 
                    o(1)

                    the worsts o(comp )is if a team has the same amounts of points so we need to compare the team names
                    which is two string. for team one let the len(string) be s1 and len(string) for team 2 be s2

                    so the cost of comparision is o(s1*s2)

                    futher for the best case the integer is added to middle therefore no shifting if inserting at the end of the leaderboard
                    - the worts case of resizing is not possible since the list alway has the same number of teams at the end as in init function.
                    - however placing the integer at the begining or middle the whole list needs to be sifted so it will be o(n), where n is the nom of teams
        """
        
        season = WeekOfGames(1,self.schedule)
        # PART 1: GETTING SESON
        for week in season:
            for game_to_play in week:
                game_outcome = GameSimulator.simulate(game_to_play.home_team,game_to_play.away_team)

                # PART 2:getting current index and deleting it from leaderboard
                if game_outcome.home_goals !=0:
                    current_rank_home = self.leaderboard.index(game_to_play.home_team)
                    self.leaderboard.delete_at_index(current_rank_home)

                if game_outcome.away_goals !=0:  
                    current_rank_away = self.leaderboard.index(game_to_play.away_team)
                    self.leaderboard.delete_at_index(current_rank_away)

                # PART 3: analyses outcome of game (update teams history)
                if game_outcome.home_goals > game_outcome.away_goals:
                    #home team wins
                    game_to_play.home_team.add_result(TeamGameResult.WIN)
                    game_to_play.away_team.add_result(TeamGameResult.LOSS)
                elif game_outcome.home_goals < game_outcome.away_goals:
                    #away team wins 
                    game_to_play.away_team.add_result(TeamGameResult.WIN)
                    game_to_play.home_team.add_result(TeamGameResult.LOSS)
                elif game_outcome.home_goals == game_outcome.away_goals:
                    # draw 
                    game_to_play.away_team.add_result(TeamGameResult.DRAW)
                    game_to_play.home_team.add_result(TeamGameResult.DRAW)
                else:
                    raise Exception("Team goals undefined")
                
                

                # PART 4: update player and leader board that scored 
                if game_outcome.home_goals !=0:
                    for player in game_to_play.home_team.get_players():
                        for goal_scorer in game_outcome.goal_scorers: # since a goal can be scored multiple times by the same person we need to iterate through the list of goal scorers
                            if  player.name == goal_scorer:
                                player.goals += 1
                    

                    # part 4b: leaderboard update
                    self.leaderboard.add(game_to_play.home_team)
                    
                if game_outcome.away_goals !=0:
                    for player in game_to_play.away_team.get_players():
                        for goal_scorer in game_outcome.goal_scorers:
                            if  player.name == goal_scorer:
                                player.goals += 1 

                    # part 4b: leaderboard update
                    self.leaderboard.add(game_to_play.away_team)           

    def delay_week_of_games(self, orig_week: int, new_week: int | None = None) -> None:
        """
        Delay a week of games from one week to another.

        Args:
            orig_week (int): The original week to move the games from.
            new_week (int or None): The new week to move the games to. If this is None, it moves the games to the end of the season.

        Complexity:
            Best Case Complexity:o(n)
            Worst Case Complexity:o(n)
            where n is the number of weeks 

            as for inserting if we insert at the end we still will need to shuffle to delet through the list so o(n) and 
            when adding to the start we need to shuffled right through the while list for inserting 

            this is beacause inserting shuffles the list to right 
            and deleting shuffled to the left 
            if new week is none we set the new week to be the length of the schedule. otherwise we move
        """
        
        
        if new_week == None: # when the week that current week is delayed to is not given : add the current week to the end of the season
            number_of_weeks = len(self.schedule)
            new_week = number_of_weeks

        week_to_move = self.schedule[orig_week-1] # week that is being delayed

        # inserting the delayed week into the week we are moving to
        self.schedule.insert(new_week,week_to_move) # o(n): since we need to shift right , best case: no shuffling added to end o(1)
        self.schedule.delete_at_index(orig_week-1)  # o(n):since we need to shift left, best case: no shuffling adding to end o(1)
        
        

    def __len__(self) -> int:
        """
        Returns the number of teams in the season.

        Complexity:
            Best Case Complexity:o(1)
            Worst Case Complexity:o(1)
            len is alway o(1)complexity in both best case and worst case since the self.teams is an arraylist
            as each new item is added to an array list the length is also simultansously counted while adding new items 
            making it a o(1) complexity since we don't need to count indivual items each time len is called. 
        """
        return len(self.teams)

    def __str__(self) -> str:
        """
        Optional but highly recommended.

        You may choose to implement this method to help you debug.
        However your code must not rely on this method for its functionality.

        Returns:
            str: The string representation of the season object.

        Complexity:
            Analysis not required.
        """
        return ""

    def __repr__(self) -> str:
        """Returns a string representation of the Season object.
        Useful for debugging or when the Season is held in another data structure."""
        return str(self)
