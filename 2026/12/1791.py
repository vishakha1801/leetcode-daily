class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # the degree of a star would be equal to the len of edges array, although you do not need to traverse the entire thing
        freqMap = {}

        for edge in edges:
            freqMap[edge[0]] = freqMap.get(edge[0], 0) + 1
            freqMap[edge[1]] = freqMap.get(edge[1], 0) + 1


        for key, value in freqMap.items():
            if value == len(edges):
                return key
