class Solution:
    def towerOfHanoi(self, n: int, fromm: int, to: int, aux: int) -> int:

        ## base case
        if n == 1:
            print(f"Move disk 1 fromm tower-{fromm} to tower-{to}")
            return 1


        count = self.towerOfHanoi(n-1, fromm, aux, to)

        print(f"Move disk {n} fromm tower-{fromm} to tower-{to}")
        count += 1

        count += self.towerOfHanoi(n-1, aux, to, fromm)

        return count


if __name__ == "__main__":
    solution = Solution()

    print(solution.towerOfHanoi(3, 1, 2, 3))
        
