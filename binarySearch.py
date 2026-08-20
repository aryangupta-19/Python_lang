def bs(st, end, arr, tar):
    if st > end:
        return False
    mid = st + (end - st) // 2 # to avoid decimal numbers 

    if arr[mid] == tar:
        return True
    elif(arr[mid] > tar):
        return bs(st, mid-1, arr, tar)
    else :
        return bs(mid+1, end, arr, tar)

arr = [1, 21, 56, 78, 99 , 100]
search = int (input("Enter Element you want to Search: "))
searched = bs(0, len(arr)-1, arr, search)
if not searched:
    print("Element Doesnot exist in arr")
else:
    print("Yes Element exists.")

