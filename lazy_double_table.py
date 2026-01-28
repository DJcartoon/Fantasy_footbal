from __future__ import annotations

from data_structures.referential_array import ArrayR
from data_structures.abstract_hash_table import HashTable
from typing import TypeVar


V = TypeVar('V')


class LazyDoubleTable(HashTable[str, V]):
    """
    Lazy Double Table uses double hashing to resolve collisions, and implements lazy deletion.

    Feel free to check out the implementation of the LinearProbeTable class if you need to remind
    yourself how to implement the methods of this class.

    Type Arguments:
        - V: Value Type.
    """
    
    # No test case should exceed 1 million entries.
    TABLE_SIZES = (5, 13, 29, 53, 97, 193, 389, 769, 1543, 3079, 6151, 12289, 24593, 49157, 98317, 196613, 393241, 786433, 1572869)
    HASH_BASE = 31

    def __init__(self, sizes = None) -> None:
        """
        No complexity analysis is required for this function.
        Do not make any changes to this function.
        """
        if sizes is not None:
            self.TABLE_SIZES = sizes

        self.__size_index = 0
        self.__array: ArrayR[tuple[str, V]] = ArrayR(self.TABLE_SIZES[self.__size_index]) #o(1) assume
        self.__length = 0
    
    @property
    def table_size(self) -> int:
        return len(self.__array)

    def __len__(self) -> int:
        """
        Returns the number of elements in the hash table
        """
        return self.__length

    def keys(self) -> ArrayR[str]:
        """
        Returns all keys in the hash table.
        :complexity: O(N) where N is the number of items in the table.
        """
        res = ArrayR(self.__length)
        i = 0
        for x in range(self.table_size):
            if self.__array[x] is not None and self.__array[x][0] != "*":
                res[i] = self.__array[x][0]
                i += 1
        return res

    def values(self) -> ArrayR[V]:
        """
        Returns all values in the hash table.

        :complexity: O(N) where N is the number of items in the table.
        """
        res = ArrayR(self.__length)
        i = 0
        for x in range(self.table_size):
            if self.__array[x] is not None and self.__array[x][0] != "*":
                res[i] = self.__array[x][1]
                i += 1
        return res

    def __contains__(self, key: str) -> bool:
        """
        Checks to see if the given key is in the Hash Table

        :complexity: See __getitem__.
        """
        try:
            _ = self[key]
        except KeyError:
            return False
        else:
            return True

    def __getitem__(self, key: str) -> V:
        """
        Get the value at a certain key

        :complexity: See hashy probe.
        :raises KeyError: when the key doesn't exist.
        """
        position = self.__hashy_probe(key, False)
        return self.__array[position][1]
    
    def is_empty(self) -> bool:
        return self.__length == 0
    
    def __str__(self) -> str:
        """
        Returns all they key/value pairs in our hash table (no particular
        order).
        """
        result = ""
        for item in self.__array:
            if item is not None and item[0] != "*":
                (key, value) = item
                result += "(" + str(key) + "," + str(value) + ")\n"
        return result

    def hash(self, key: str) -> int:
        """
        Hash a key for insert/retrieve/update into the hashtable.
        :complexity: O(len(key))
        """
        value = 0
        a = 31415
        for char in key:
            value = (ord(char) + a * value) % self.table_size
            a = a * self.HASH_BASE % (self.table_size - 1)
        return value

    def hash2(self, key: str) -> int:
        """
        Used to determine the step size for our hash table.

        Complexity:
            Best Case Complexity:
            Worst Case Complexity:

            Part 1 (hash computation): O(n)
            - n is the length of the input key
            - Iterates once over all characters in key

        Part 2 (coprime step search): O(m * log m)
            - mod is the table size (self.table_size) let this be represented by m 
            - In the worst case, the loop increments step up to m times
            - Each iteration computes (step, mod), which takes O(log mod)

        Overall: O(n + m * log m)
        """


        value = 0
        a = 31
        mod = self.table_size

        for i in range(len(key)-1,-1,-1):
            value = (ord(key[i]) + a * value) % mod
            a = (a * self.HASH_BASE) % (mod - 1)

        step = 1 + (value % (mod - 1))  # make sure step is at least 1

        # Make sure step size and table size are coprime

        while self.biggest_comman_numbers(step, mod) != 1: # continue till they have any comman factors
            step = (step + 1) % mod 
            if step == 0:
                step = 1

        return step
    
    def biggest_comman_numbers(self,num1, num2):
            '''
            this function was made to find the biggest comman factor bwteen two numbers 
            it does this by diving num 1 by num2 until they cannot be divided. 
            best case complexity : o(1 )
            worst case complexity: o(log n)

            the best case is the num2 is 0 so num1 is returned 

            the worst case is when num2

            '''
            while num2 != 0:
                num1,num2 = num2,num1 % num2
                
                
            return num1
    
    def __hashy_probe(self, key: str, is_insert: bool) -> int:
        """
        Find the correct position for this key in the hash table using hashy probing.

        Raises:
            KeyError: When the key is not in the table, but is_insert is False.
            RuntimeError: When a table is full and cannot be inserted.

        Complexity:
            Best Case Complexity:
            Worst Case Complexity:
            Find the correct position for this key in the hash table using linear probing.
        :complexity best: O(hash(key)) first position is empty
        :complexity worst: O(hash(key) + N*comp(str)) when we've searched the entire table
                        where N is the tablesize
        :raises KeyError: When the key is not in the table, but is_insert is False.
        :raises FullError: When a table is full and cannot be inserted.
        """
        # Initial position
        position = self.hash(key)
        stepSize = self.hash2(key)

        for _ in range(self.table_size):
            if self.__array[position] is None:
                # Empty spot. Am I upserting or retrieving?
                if is_insert:
                    return position
                else:
                    raise KeyError(key)
            elif self.__array[position][0] == "*" and is_insert:
                return position
            elif self.__array[position][0] == key:
                return position
            else:
                # Taken by something else. Time to linear probe.
                position = (position + stepSize) % self.table_size

        if is_insert:
            raise RuntimeError("Table is full!")
        else:
            raise KeyError(key)


       

    def __setitem__(self, key: str, data: V) -> None:
        """
        Set a (key, value) pair in our hash table.

        Remember! This is where you will need to call __rehash if the table is full!
        
        Complexity:
            Best Case Complexity:
            Worst Case Complexity:
        """
        position = self.__hashy_probe(key, True)
        
        if self.__array[position] is None or self.__array[position][0] == "*": 
            self.__length += 1
        
        self.__array[position] = (key, data)

        if len(self) > self.table_size * (2/3):
            self.__rehash()

    def __delitem__(self, key: str) -> None:
        """
        Deletes a (key, value) pair in our hash table.

        Complexity:
            Best Case Complexity:
            Worst Case Complexity:
        """
        
        position = self.__hashy_probe(key, False)
        # Remove the element
        self.__array[position] = ("*", None)
        self.__length -= 1
        

    def __rehash(self) -> None:
        """
        Need to resize table and reinsert all values

        Complexity:
            Best Case Complexity:
            Worst Case Complexity:

        :complexity best: O(N*hash(K)) No probing.
        :complexity worst: O(N*hash(K) + N^2*comp(K)) Lots of probing.
        Where N is len(self)


        # check the deleted item 
        """
        old_array = self.__array
        self.__size_index += 1
        if self.__size_index == len(self.TABLE_SIZES):
            # Cannot be resized further.
            return
        self.__array = ArrayR(self.TABLE_SIZES[self.__size_index])
        self.__length = 0
        for item in old_array:
            if item is not None and item[0] != "*":
                key, value = item
                self[key] = value
