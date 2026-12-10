class Solution:
    def merge(self, arr, l, m, r):
        n1 = m - l + 1
        n2 = r - m

        # Create temporary arrays
        L = arr[l:m + 1]
        R = arr[m + 1:r + 1]

        # Merge the two sorted halves
        i = 0
        j = 0
        k = l

        while i < n1 and j < n2:
            if L[i] <= R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1

        # Copy remaining elements of L[]
        while i < n1:
            arr[k] = L[i]
            i += 1
            k += 1

        # Copy remaining elements of R[]
        while j < n2:
            arr[k] = R[j]
            j += 1
            k += 1

    def mergeSort(self, arr, l, r):

        if l >= r:
            return

        mid = l + (r - l) // 2

        self.mergeSort(arr, l, mid)
        self.mergeSort(arr, mid + 1, r)

        self.merge(arr, l, mid, r)


if __name__ == "__main__":
    arr = [38, 27, 43, 3, 9, 82, 10]

    obj = Solution()
    obj.mergeSort(arr, 0, len(arr) - 1)

    print(arr)