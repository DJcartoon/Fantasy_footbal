from __future__ import annotations

from data_structures.hash_table_linear_probing import LinearProbeTable
from data_structures.referential_array import ArrayR


class HashyDateTable(LinearProbeTable[str]):
    """
    HashyDateTable assumed the keys are strings representing dates, and therefore tries to
    produce a balanced, uniform distribution of keys across the table.

    Conflicts are resolved using Linear Probing.
    
    All values will also be strings.
    """
    def __init__(self) -> None:
        """
        Initialise the Hash Table with with increments of 366 as the table size.
        This means, initially we will have 366 slots, once they are full, we will have 4 * 366 slots, and so on.

        No complexity is required for this function.
        Do not make any changes to this function.
        """
        LinearProbeTable.__init__(self, (366, 4 * 366, 16 * 366))

    def hash(self, key: str) -> int:
        """
        Hash a key for insert/retrieve/update into the hashtable.
        The key will always be exactly 10 characters long and can be any of these formats, but nothing else:
        - DD/MM/YYYY
        - DD-MM-YYYY
        - YYYY/MM/DD
        - YYYY-MM-DD

        The function assumes the dates will always be valid i.e. the input will never be something like 66/14/2020.
        
        Complexity:
        Best Case Complexity: o(1)
        Worst Case Complexity:o(1)
        The number of iterations in the loop depends on the value of month. 
        Since the number of months in a year is fixed (12), the loop will 
        at most run 11 iterations (if month = 12) and as few as 0 iterations (if month = 1).

        Because this upper bound (12) does not depend on input size and is constant, 
        the entire function runs in constant time, O(1).
        """
        # 1)get the date month and year from key 
        if key[2] == '/' or key[2] == '-':# for  DD/MM/YYYY or DD-MM-YYYY
            day = int(key[0:2])
            month = int(key[3:5])
            year = int(key[6:10])
        else:# for YYYY/MM/DD or YYYY-MM-DD
            year = int(key[0:4])
            month = int(key[5:7])
            day = int(key[8:10])

        # 2) no of days in the year 
        # storing  Days in each month 
        
        months_days = ArrayR(12)  
        # Manually set the values
        months_days[0] = 31
        months_days[1] = 29
        months_days[2] = 31
        months_days[3] = 30
        months_days[4] = 31
        months_days[5] = 30
        months_days[6] = 31
        months_days[7] = 31
        months_days[8] = 30
        months_days[9] = 31
        months_days[10] = 30
        months_days[11] = 31

        
        total_days = 0 
        for i in months_days[:month-1]: # caculating the number of days in the year ; o(1) as will alway run 12 times maximum and 1 time minmum
            total_days +=i
        days_in_year = total_days + day
        
       
        # 3) hashing/ step the value 
        
        
        return (days_in_year *31- 1) % self.table_size
            
        